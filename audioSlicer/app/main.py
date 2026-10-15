from __future__ import annotations

import asyncio
import json
import math
import os
import re
import secrets
import shutil
import time
import uuid
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Annotated, Any

from fastapi import Depends, FastAPI, File, Form, Header, HTTPException, UploadFile
from fastapi.responses import FileResponse


SERVICE_NAME = "collabteams-audio-slicer"
WORK_DIR = Path(os.getenv("AUDIO_SLICER_WORK_DIR", "/work")).resolve()
MAX_UPLOAD_BYTES = int(os.getenv("AUDIO_SLICER_MAX_UPLOAD_BYTES", str(512 * 1024 * 1024)))
MAX_CHUNK_BYTES = int(os.getenv("AUDIO_SLICER_MAX_CHUNK_BYTES", str(8 * 1024 * 1024)))
TARGET_CHUNK_BYTES = int(os.getenv("AUDIO_SLICER_TARGET_CHUNK_BYTES", str(int(7.25 * 1024 * 1024))))
DEFAULT_OVERLAP_SECONDS = float(os.getenv("AUDIO_SLICER_OVERLAP_SECONDS", "1"))
MAX_CHUNKS = int(os.getenv("AUDIO_SLICER_MAX_CHUNKS", "100"))
JOB_TTL_SECONDS = int(os.getenv("AUDIO_SLICER_JOB_TTL_SECONDS", "3600"))
FFMPEG_TIMEOUT_SECONDS = int(os.getenv("AUDIO_SLICER_FFMPEG_TIMEOUT_SECONDS", "600"))
FFPROBE_TIMEOUT_SECONDS = int(os.getenv("AUDIO_SLICER_FFPROBE_TIMEOUT_SECONDS", "120"))
MAX_CONCURRENT_JOBS = int(os.getenv("AUDIO_SLICER_MAX_CONCURRENT_JOBS", "2"))
API_KEY = os.getenv("AUDIO_SLICER_API_KEY", "").strip()
ENCODED_BYTES_PER_SECOND = 6_000  # 48 kbit/s
VIDEO_MAX_UPLOAD_BYTES = int(os.getenv("VIDEO_PROCESSOR_MAX_UPLOAD_BYTES", str(50 * 1024 * 1024)))
VIDEO_MAX_DURATION_SECONDS = float(os.getenv("VIDEO_PROCESSOR_MAX_DURATION_SECONDS", "3600"))
VIDEO_MAX_WIDTH = int(os.getenv("VIDEO_PROCESSOR_MAX_WIDTH", "3840"))
VIDEO_MAX_HEIGHT = int(os.getenv("VIDEO_PROCESSOR_MAX_HEIGHT", "2160"))
VIDEO_FRAME_INTERVAL_SECONDS = float(os.getenv("VIDEO_PROCESSOR_FRAME_INTERVAL_SECONDS", "60"))
VIDEO_MAX_FRAMES = int(os.getenv("VIDEO_PROCESSOR_MAX_FRAMES", "12"))
VIDEO_FRAME_MAX_WIDTH = int(os.getenv("VIDEO_PROCESSOR_FRAME_MAX_WIDTH", "1280"))
VIDEO_FRAME_MAX_HEIGHT = int(os.getenv("VIDEO_PROCESSOR_FRAME_MAX_HEIGHT", "720"))
VIDEO_MAX_FRAME_BYTES = int(os.getenv("VIDEO_PROCESSOR_MAX_FRAME_BYTES", str(1024 * 1024)))
VIDEO_MAX_CONCURRENT_JOBS = int(os.getenv("VIDEO_PROCESSOR_MAX_CONCURRENT_JOBS", "1"))
VIDEO_FFMPEG_TIMEOUT_SECONDS = int(os.getenv("VIDEO_PROCESSOR_FFMPEG_TIMEOUT_SECONDS", "900"))
VIDEO_FFPROBE_TIMEOUT_SECONDS = int(os.getenv("VIDEO_PROCESSOR_FFPROBE_TIMEOUT_SECONDS", "120"))
VIDEO_EXTENSIONS = {".mp4", ".mov", ".webm"}

WORK_DIR.mkdir(parents=True, exist_ok=True)
job_slots = asyncio.Semaphore(MAX_CONCURRENT_JOBS)
video_job_slots = asyncio.Semaphore(VIDEO_MAX_CONCURRENT_JOBS)

app = FastAPI(
    title="CollabTeams Audio Slicer",
    version="1.0.0",
    description="Internal FFmpeg service that prepares bounded audio chunks for Whisper.",
)


def require_api_key(
    x_audio_slicer_key: Annotated[str | None, Header()] = None,
) -> None:
    if API_KEY and (not x_audio_slicer_key or not secrets.compare_digest(x_audio_slicer_key, API_KEY)):
        raise HTTPException(status_code=401, detail="Invalid or missing audio slicer API key")


def safe_filename(value: str | None) -> str:
    candidate = Path(value or "audio.bin").name
    candidate = re.sub(r"[^A-Za-z0-9._-]+", "_", candidate).strip("._")
    return candidate[:180] or "audio.bin"


def job_directory(job_id: str) -> Path:
    if not re.fullmatch(r"[0-9a-f]{32}", job_id):
        raise HTTPException(status_code=404, detail="Audio slicing job not found")
    return WORK_DIR / job_id


def manifest_path(job_id: str) -> Path:
    return job_directory(job_id) / "manifest.json"


def read_manifest(job_id: str) -> dict[str, Any]:
    path = manifest_path(job_id)
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Audio slicing job not found or expired")
    return json.loads(path.read_text(encoding="utf-8"))


def cleanup_expired_jobs() -> int:
    cutoff = time.time() - JOB_TTL_SECONDS
    removed = 0
    for child in WORK_DIR.iterdir():
        if not child.is_dir():
            continue
        try:
            if child.stat().st_mtime < cutoff:
                shutil.rmtree(child, ignore_errors=True)
                removed += 1
        except FileNotFoundError:
            continue
    return removed


async def run_process(command: str, arguments: list[str], timeout: int) -> str:
    process = await asyncio.create_subprocess_exec(
        command,
        *arguments,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        stdout, stderr = await asyncio.wait_for(process.communicate(), timeout=timeout)
    except TimeoutError as error:
        process.kill()
        await process.communicate()
        raise HTTPException(status_code=504, detail=f"{command} exceeded its {timeout}-second timeout") from error

    if process.returncode != 0:
        message = stderr.decode("utf-8", errors="replace")[-3000:].strip()
        raise HTTPException(status_code=422, detail=f"{command} failed: {message}")
    return stdout.decode("utf-8", errors="replace").strip()


async def audio_duration_seconds(source_path: Path) -> float:
    output = await run_process(
        "ffprobe",
        [
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(source_path),
        ],
        FFPROBE_TIMEOUT_SECONDS,
    )
    try:
        duration = float(output)
    except ValueError as error:
        raise HTTPException(status_code=422, detail="ffprobe did not return a valid duration") from error
    if not math.isfinite(duration) or duration <= 0:
        raise HTTPException(status_code=422, detail="Audio duration must be greater than zero")
    return duration


async def save_upload(
    upload: UploadFile,
    destination: Path,
    *,
    max_bytes: int = MAX_UPLOAD_BYTES,
    media_label: str = "Audio",
) -> int:
    total = 0
    with destination.open("wb") as output:
        while data := await upload.read(1024 * 1024):
            total += len(data)
            if total > max_bytes:
                raise HTTPException(
                    status_code=413,
                    detail=f"{media_label} exceeds the {max_bytes}-byte upload limit",
                )
            output.write(data)
    if total == 0:
        raise HTTPException(status_code=422, detail=f"Uploaded {media_label.lower()} is empty")
    return total


async def encode_chunks(
    source_path: Path,
    output_directory: Path,
    original_stem: str,
    duration: float,
    source_size: int,
    overlap_seconds: float,
    *,
    use_source_size_estimate: bool = True,
    minimum_chunks: int = 2,
) -> list[dict[str, Any]]:
    count_by_source_size = math.ceil(source_size / TARGET_CHUNK_BYTES) if use_source_size_estimate else 1
    count_by_encoded_size = math.ceil((duration * ENCODED_BYTES_PER_SECOND) / TARGET_CHUNK_BYTES)
    chunk_count = max(minimum_chunks, count_by_source_size, count_by_encoded_size)

    while True:
        if chunk_count > MAX_CHUNKS:
            raise HTTPException(
                status_code=422,
                detail=f"Audio requires more than the {MAX_CHUNKS}-chunk safety limit",
            )

        for previous_chunk in output_directory.glob("*.mp3"):
            previous_chunk.unlink(missing_ok=True)

        base_duration = duration / chunk_count
        chunks: list[dict[str, Any]] = []
        largest_chunk = 0

        for index in range(chunk_count):
            nominal_start = index * base_duration
            start = max(0.0, nominal_start - (overlap_seconds if index > 0 else 0.0))
            nominal_end = min(duration, (index + 1) * base_duration)
            segment_duration = max(0.1, nominal_end - start)
            filename = (
                f"{original_stem}.part-{index + 1:03d}-of-{chunk_count:03d}.mp3"
            )
            output_path = output_directory / filename

            await run_process(
                "ffmpeg",
                [
                    "-hide_banner",
                    "-loglevel",
                    "error",
                    "-nostdin",
                    "-y",
                    "-ss",
                    f"{start:.3f}",
                    "-i",
                    str(source_path),
                    "-t",
                    f"{segment_duration:.3f}",
                    "-map",
                    "0:a:0",
                    "-vn",
                    "-ac",
                    "1",
                    "-ar",
                    "16000",
                    "-codec:a",
                    "libmp3lame",
                    "-b:a",
                    "48k",
                    str(output_path),
                ],
                FFMPEG_TIMEOUT_SECONDS,
            )

            chunk_size = output_path.stat().st_size
            largest_chunk = max(largest_chunk, chunk_size)
            chunks.append(
                {
                    "index": index,
                    "number": index + 1,
                    "count": chunk_count,
                    "filename": filename,
                    "content_type": "audio/mpeg",
                    "size_bytes": chunk_size,
                    "start_seconds": round(start, 3),
                    "duration_seconds": round(segment_duration, 3),
                    "overlap_seconds": overlap_seconds if index > 0 else 0.0,
                }
            )

        if largest_chunk <= MAX_CHUNK_BYTES:
            return chunks

        growth_factor = max(1.1, largest_chunk / MAX_CHUNK_BYTES * 1.05)
        chunk_count = max(chunk_count + 1, math.ceil(chunk_count * growth_factor))


def parse_optional_float(value: Any) -> float | None:
    try:
        parsed = float(value)
    except (TypeError, ValueError):
        return None
    return parsed if math.isfinite(parsed) else None


def parse_frame_rate(value: Any) -> float | None:
    text = str(value or "").strip()
    if not text or text == "0/0":
        return None
    if "/" in text:
        numerator, denominator = text.split("/", 1)
        top = parse_optional_float(numerator)
        bottom = parse_optional_float(denominator)
        if top is None or bottom in (None, 0):
            return None
        return round(top / bottom, 3)
    parsed = parse_optional_float(text)
    return round(parsed, 3) if parsed is not None else None


async def probe_media(source_path: Path) -> dict[str, Any]:
    output = await run_process(
        "ffprobe",
        [
            "-v",
            "error",
            "-show_format",
            "-show_streams",
            "-of",
            "json",
            str(source_path),
        ],
        VIDEO_FFPROBE_TIMEOUT_SECONDS,
    )
    try:
        probe = json.loads(output)
    except json.JSONDecodeError as error:
        raise HTTPException(status_code=422, detail="ffprobe returned invalid media metadata") from error

    streams = probe.get("streams")
    if not isinstance(streams, list):
        raise HTTPException(status_code=422, detail="Media contains no readable streams")
    video_stream = next((stream for stream in streams if stream.get("codec_type") == "video"), None)
    audio_stream = next((stream for stream in streams if stream.get("codec_type") == "audio"), None)
    if video_stream is None and audio_stream is None:
        raise HTTPException(status_code=422, detail="Media contains neither a video nor an audio stream")

    format_data = probe.get("format") if isinstance(probe.get("format"), dict) else {}
    duration_candidates = [
        format_data.get("duration"),
        video_stream.get("duration") if video_stream else None,
        audio_stream.get("duration") if audio_stream else None,
    ]
    duration = next(
        (parsed for value in duration_candidates if (parsed := parse_optional_float(value)) is not None and parsed > 0),
        None,
    )
    if duration is None:
        raise HTTPException(status_code=422, detail="Media duration is missing or invalid")
    if duration > VIDEO_MAX_DURATION_SECONDS:
        raise HTTPException(
            status_code=413,
            detail=f"Video duration exceeds the {VIDEO_MAX_DURATION_SECONDS:g}-second limit",
        )

    width = int(video_stream.get("width") or 0) if video_stream else 0
    height = int(video_stream.get("height") or 0) if video_stream else 0
    if video_stream and (width <= 0 or height <= 0):
        raise HTTPException(status_code=422, detail="Video dimensions are missing or invalid")
    if width > VIDEO_MAX_WIDTH or height > VIDEO_MAX_HEIGHT:
        raise HTTPException(
            status_code=413,
            detail=f"Video dimensions exceed the {VIDEO_MAX_WIDTH}x{VIDEO_MAX_HEIGHT} limit",
        )

    return {
        "duration_seconds": duration,
        "container_format": str(format_data.get("format_name") or "unknown"),
        "format_bit_rate": int(format_data.get("bit_rate") or 0),
        "video_stream": video_stream,
        "audio_stream": audio_stream,
        "video": {
            "present": video_stream is not None,
            "codec": str(video_stream.get("codec_name") or "unknown") if video_stream else None,
            "width": width or None,
            "height": height or None,
            "frame_rate": parse_frame_rate(video_stream.get("avg_frame_rate")) if video_stream else None,
        },
        "audio": {
            "present": audio_stream is not None,
            "codec": str(audio_stream.get("codec_name") or "unknown") if audio_stream else None,
            "sample_rate": int(audio_stream.get("sample_rate") or 0) or None if audio_stream else None,
            "channels": int(audio_stream.get("channels") or 0) or None if audio_stream else None,
        },
    }


def fixed_frame_timestamps(duration: float, interval_seconds: float, maximum: int) -> list[float]:
    if maximum < 1:
        return []
    candidates = {0.0, max(0.0, duration / 2), max(0.0, duration - 0.25)}
    timestamp = interval_seconds
    while timestamp < duration:
        candidates.add(timestamp)
        timestamp += interval_seconds
    ordered = sorted(round(value, 3) for value in candidates)
    if len(ordered) <= maximum:
        return ordered
    if maximum == 1:
        return [ordered[len(ordered) // 2]]
    selected_indices = {
        round(index * (len(ordered) - 1) / (maximum - 1))
        for index in range(maximum)
    }
    return [ordered[index] for index in sorted(selected_indices)]


async def extract_video_frames(
    source_path: Path,
    frames_directory: Path,
    duration: float,
    interval_seconds: float,
    maximum: int,
) -> list[dict[str, Any]]:
    timestamps = fixed_frame_timestamps(duration, interval_seconds, maximum)
    frames: list[dict[str, Any]] = []
    for index, timestamp in enumerate(timestamps):
        filename = f"frame-{index:03d}.jpg"
        output_path = frames_directory / filename
        scale_filter = (
            f"scale=w='min({VIDEO_FRAME_MAX_WIDTH},iw)':"
            f"h='min({VIDEO_FRAME_MAX_HEIGHT},ih)':force_original_aspect_ratio=decrease"
        )
        await run_process(
            "ffmpeg",
            [
                "-hide_banner",
                "-loglevel",
                "error",
                "-nostdin",
                "-y",
                "-ss",
                f"{timestamp:.3f}",
                "-i",
                str(source_path),
                "-map",
                "0:v:0",
                "-frames:v",
                "1",
                "-vf",
                scale_filter,
                "-q:v",
                "5",
                str(output_path),
            ],
            VIDEO_FFMPEG_TIMEOUT_SECONDS,
        )
        if not output_path.is_file() or output_path.stat().st_size == 0:
            raise HTTPException(status_code=422, detail=f"FFmpeg produced no frame at {timestamp:.3f} seconds")
        if output_path.stat().st_size > VIDEO_MAX_FRAME_BYTES:
            output_path.unlink(missing_ok=True)
            raise HTTPException(
                status_code=422,
                detail=f"Extracted frame exceeds the {VIDEO_MAX_FRAME_BYTES}-byte limit",
            )
        frames.append(
            {
                "index": index,
                "timestamp_seconds": timestamp,
                "filename": filename,
                "content_type": "image/jpeg",
                "size_bytes": output_path.stat().st_size,
            }
        )
    return frames


@app.get("/health")
async def health() -> dict[str, Any]:
    ffmpeg_version, ffprobe_version = await asyncio.gather(
        run_process("ffmpeg", ["-version"], 10),
        run_process("ffprobe", ["-version"], 10),
    )
    return {
        "status": "ok",
        "service": SERVICE_NAME,
        "ffmpeg": ffmpeg_version.splitlines()[0],
        "ffprobe": ffprobe_version.splitlines()[0],
        "video_processing": {
            "enabled": True,
            "extensions": sorted(extension.lstrip(".") for extension in VIDEO_EXTENSIONS),
            "max_upload_bytes": VIDEO_MAX_UPLOAD_BYTES,
            "max_duration_seconds": VIDEO_MAX_DURATION_SECONDS,
            "max_frames": VIDEO_MAX_FRAMES,
        },
    }


@app.post("/v1/audio/split", dependencies=[Depends(require_api_key)])
async def split_audio(
    file: Annotated[UploadFile, File(...)],
    overlap_seconds: Annotated[float | None, Form()] = None,
) -> dict[str, Any]:
    cleanup_expired_jobs()
    requested_overlap = DEFAULT_OVERLAP_SECONDS if overlap_seconds is None else overlap_seconds
    if requested_overlap < 0 or requested_overlap > 10:
        raise HTTPException(status_code=422, detail="overlap_seconds must be between 0 and 10")

    job_id = uuid.uuid4().hex
    directory = job_directory(job_id)
    chunks_directory = directory / "chunks"
    directory.mkdir(parents=True)
    chunks_directory.mkdir()
    original_filename = safe_filename(file.filename)
    source_path = directory / f"source{Path(original_filename).suffix.lower() or '.bin'}"

    try:
        async with job_slots:
            source_size = await save_upload(file, source_path)
            duration = await audio_duration_seconds(source_path)
            original_stem = safe_filename(Path(original_filename).stem)

            if source_size <= MAX_CHUNK_BYTES:
                chunk_filename = original_filename
                chunk_path = chunks_directory / chunk_filename
                shutil.move(source_path, chunk_path)
                chunks = [
                    {
                        "index": 0,
                        "number": 1,
                        "count": 1,
                        "filename": chunk_filename,
                        "content_type": file.content_type or "application/octet-stream",
                        "size_bytes": source_size,
                        "start_seconds": 0.0,
                        "duration_seconds": round(duration, 3),
                        "overlap_seconds": 0.0,
                    }
                ]
                strategy = "direct"
            else:
                chunks = await encode_chunks(
                    source_path,
                    chunks_directory,
                    original_stem,
                    duration,
                    source_size,
                    requested_overlap,
                )
                source_path.unlink(missing_ok=True)
                strategy = "ffmpeg-mono-16khz-48k"

        created_at = datetime.now(UTC)
        for chunk in chunks:
            chunk["download_path"] = f"/v1/audio/jobs/{job_id}/chunks/{chunk['index']}"

        manifest = {
            "job_id": job_id,
            "status": "ready",
            "strategy": strategy,
            "original_filename": original_filename,
            "original_size_bytes": source_size,
            "original_duration_seconds": round(duration, 3),
            "max_chunk_bytes": MAX_CHUNK_BYTES,
            "target_chunk_bytes": TARGET_CHUNK_BYTES,
            "created_at": created_at.isoformat(),
            "expires_at": (created_at + timedelta(seconds=JOB_TTL_SECONDS)).isoformat(),
            "chunks": chunks,
        }
        manifest_path(job_id).write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return manifest
    except Exception:
        shutil.rmtree(directory, ignore_errors=True)
        raise
    finally:
        await file.close()


@app.get("/v1/audio/jobs/{job_id}", dependencies=[Depends(require_api_key)])
async def get_job(job_id: str) -> dict[str, Any]:
    cleanup_expired_jobs()
    return read_manifest(job_id)


@app.get(
    "/v1/audio/jobs/{job_id}/chunks/{chunk_index}",
    dependencies=[Depends(require_api_key)],
)
async def download_chunk(job_id: str, chunk_index: int) -> FileResponse:
    cleanup_expired_jobs()
    manifest = read_manifest(job_id)
    chunks = manifest.get("chunks", [])
    if chunk_index < 0 or chunk_index >= len(chunks):
        raise HTTPException(status_code=404, detail="Audio chunk not found")
    chunk = chunks[chunk_index]
    path = job_directory(job_id) / "chunks" / chunk["filename"]
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Audio chunk has expired")
    return FileResponse(
        path,
        media_type=chunk["content_type"],
        filename=chunk["filename"],
    )


@app.delete("/v1/audio/jobs/{job_id}", dependencies=[Depends(require_api_key)])
async def delete_job(job_id: str) -> dict[str, Any]:
    directory = job_directory(job_id)
    if not directory.exists():
        return {"status": "already_deleted", "job_id": job_id}
    shutil.rmtree(directory)
    return {"status": "deleted", "job_id": job_id}


@app.post("/v1/video/analyze", dependencies=[Depends(require_api_key)])
async def analyze_video(
    file: Annotated[UploadFile, File(...)],
    sampling_mode: Annotated[str, Form()] = "fixed",
    max_frames: Annotated[int | None, Form()] = None,
    frame_interval_seconds: Annotated[float | None, Form()] = None,
    audio_overlap_seconds: Annotated[float | None, Form()] = None,
) -> dict[str, Any]:
    cleanup_expired_jobs()
    if sampling_mode != "fixed":
        raise HTTPException(status_code=422, detail="Only fixed video sampling is currently supported")
    requested_frames = VIDEO_MAX_FRAMES if max_frames is None else max_frames
    requested_interval = VIDEO_FRAME_INTERVAL_SECONDS if frame_interval_seconds is None else frame_interval_seconds
    requested_overlap = DEFAULT_OVERLAP_SECONDS if audio_overlap_seconds is None else audio_overlap_seconds
    if requested_frames < 1 or requested_frames > VIDEO_MAX_FRAMES:
        raise HTTPException(status_code=422, detail=f"max_frames must be between 1 and {VIDEO_MAX_FRAMES}")
    if requested_interval < 5 or requested_interval > 600:
        raise HTTPException(status_code=422, detail="frame_interval_seconds must be between 5 and 600")
    if requested_overlap < 0 or requested_overlap > 10:
        raise HTTPException(status_code=422, detail="audio_overlap_seconds must be between 0 and 10")

    original_filename = safe_filename(file.filename or "video.bin")
    suffix = Path(original_filename).suffix.lower()
    if suffix not in VIDEO_EXTENSIONS:
        raise HTTPException(
            status_code=415,
            detail=f"Unsupported video extension: {suffix or '(missing)'}. Allowed: {', '.join(sorted(VIDEO_EXTENSIONS))}",
        )

    job_id = uuid.uuid4().hex
    directory = job_directory(job_id)
    audio_directory = directory / "audio"
    frames_directory = directory / "frames"
    directory.mkdir(parents=True)
    audio_directory.mkdir()
    frames_directory.mkdir()
    source_path = directory / f"source{suffix}"

    try:
        async with video_job_slots:
            source_size = await save_upload(
                file,
                source_path,
                max_bytes=VIDEO_MAX_UPLOAD_BYTES,
                media_label="Video",
            )
            probe = await probe_media(source_path)
            duration = float(probe["duration_seconds"])
            original_stem = safe_filename(Path(original_filename).stem)
            warnings: list[str] = []

            audio_chunks: list[dict[str, Any]] = []
            if probe["audio"]["present"]:
                audio_chunks = await encode_chunks(
                    source_path,
                    audio_directory,
                    original_stem,
                    duration,
                    source_size,
                    requested_overlap,
                    use_source_size_estimate=False,
                    minimum_chunks=1,
                )
            else:
                warnings.append("no_audio_stream")

            frames: list[dict[str, Any]] = []
            if probe["video"]["present"]:
                frames = await extract_video_frames(
                    source_path,
                    frames_directory,
                    duration,
                    requested_interval,
                    requested_frames,
                )
            else:
                warnings.append("no_video_stream")

            if not audio_chunks and not frames:
                raise HTTPException(status_code=422, detail="Media produced no usable audio chunks or video frames")

        source_path.unlink(missing_ok=True)
        created_at = datetime.now(UTC)
        for chunk in audio_chunks:
            chunk["download_path"] = f"/v1/video/jobs/{job_id}/audio/{chunk['index']}"
        for frame in frames:
            frame["download_path"] = f"/v1/video/jobs/{job_id}/frames/{frame['index']}"

        manifest = {
            "job_id": job_id,
            "kind": "video",
            "status": "ready",
            "sampling_mode": sampling_mode,
            "original_filename": original_filename,
            "original_size_bytes": source_size,
            "duration_seconds": round(duration, 3),
            "container_format": probe["container_format"],
            "format_bit_rate": probe["format_bit_rate"],
            "max_audio_chunk_bytes": MAX_CHUNK_BYTES,
            "created_at": created_at.isoformat(),
            "expires_at": (created_at + timedelta(seconds=JOB_TTL_SECONDS)).isoformat(),
            "video": {
                **probe["video"],
                "sample_strategy": sampling_mode,
                "frames": frames,
            },
            "audio": {
                **probe["audio"],
                "chunks": audio_chunks,
            },
            "warnings": warnings,
        }
        manifest_path(job_id).write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        return manifest
    except Exception:
        shutil.rmtree(directory, ignore_errors=True)
        raise
    finally:
        await file.close()


@app.get("/v1/video/jobs/{job_id}", dependencies=[Depends(require_api_key)])
async def get_video_job(job_id: str) -> dict[str, Any]:
    cleanup_expired_jobs()
    manifest = read_manifest(job_id)
    if manifest.get("kind") != "video":
        raise HTTPException(status_code=404, detail="Video processing job not found")
    return manifest


@app.get(
    "/v1/video/jobs/{job_id}/audio/{chunk_index}",
    dependencies=[Depends(require_api_key)],
)
async def download_video_audio_chunk(job_id: str, chunk_index: int) -> FileResponse:
    cleanup_expired_jobs()
    manifest = read_manifest(job_id)
    chunks = manifest.get("audio", {}).get("chunks", [])
    if chunk_index < 0 or chunk_index >= len(chunks):
        raise HTTPException(status_code=404, detail="Video audio chunk not found")
    chunk = chunks[chunk_index]
    path = job_directory(job_id) / "audio" / chunk["filename"]
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Video audio chunk has expired")
    return FileResponse(path, media_type=chunk["content_type"], filename=chunk["filename"])


@app.get(
    "/v1/video/jobs/{job_id}/frames/{frame_index}",
    dependencies=[Depends(require_api_key)],
)
async def download_video_frame(job_id: str, frame_index: int) -> FileResponse:
    cleanup_expired_jobs()
    manifest = read_manifest(job_id)
    frames = manifest.get("video", {}).get("frames", [])
    if frame_index < 0 or frame_index >= len(frames):
        raise HTTPException(status_code=404, detail="Video frame not found")
    frame = frames[frame_index]
    path = job_directory(job_id) / "frames" / frame["filename"]
    if not path.is_file():
        raise HTTPException(status_code=404, detail="Video frame has expired")
    return FileResponse(path, media_type="image/jpeg", filename=frame["filename"])


@app.delete("/v1/video/jobs/{job_id}", dependencies=[Depends(require_api_key)])
async def delete_video_job(job_id: str) -> dict[str, Any]:
    directory = job_directory(job_id)
    if not directory.exists():
        return {"status": "already_deleted", "job_id": job_id}
    shutil.rmtree(directory)
    return {"status": "deleted", "job_id": job_id}
