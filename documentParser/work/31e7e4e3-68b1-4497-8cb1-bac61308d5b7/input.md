---
title: "OPIT, Serenart, and Collab Teams — Launch, Operations, and Growth Knowledge Base"
document_type: "canonical project knowledge base"
owner: "Optimum Prime Innovation & Technology OÜ (OPIT)"
projects:
  - "Collab Teams"
  - "Serenart"
status: "working source of truth for launch planning"
last_verified: "2026-12-09"
intended_use: "Collab Teams AI Team Files, RAG, planning, decision support, and launch coordination"
languages: ["English", "Spanish", "French", "Italian"]
confidentiality: "Internal; sanitize before public redistribution"
---

# OPIT, Serenart, and Collab Teams Launch Knowledge Base

## 1. Purpose and interpretation rules

This document gives the OPIT launch team a shared, retrieval-friendly operating context for bringing **Collab Teams** and **Serenart** to production, validating their commercial value, operating them safely, and learning from real-world use. It combines product facts, technical facts, launch constraints, recommended strategy, open decisions, and execution priorities.

The document is intentionally explicit about evidence quality. AI Members and human collaborators must interpret each statement according to these labels:

- **Confirmed**: supported by current code, current repository documentation, or a verified public source.
- **Implemented, deployment unverified**: present in code or configuration, but live production activation or external provider state has not been independently proven.
- **Recommended**: a proposed course of action; it is not an approved decision until the founder records approval.
- **Hypothesis**: an assumption to test with customers or operational evidence.
- **Open decision**: requires an owner and a recorded choice.
- **Launch gate**: must be resolved or consciously accepted before the relevant production release.

If this document conflicts with current implementation, use this precedence order:

1. Current application and API code plus passing tests.
2. Current production configuration and controlled smoke-test evidence.
3. Current documents under `knowledge/current/` and active compliance records.
4. This consolidated document.
5. Historical plans, phase notes, and older presentations.

Never treat a committed workflow export as proof that the same version is active in n8n. Never treat a feature flag as proof that a feature is commercially enabled. Never treat a policy draft as legal approval. Never treat a migration script as proof that production data was migrated.

## 2. Canonical entity and relationship map

### 2.1 Entities

| Entity | Type | Canonical role | Relationship |
| --- | --- | --- | --- |
| Optimum Prime Innovation & Technology OÜ | Estonian company | Parent technology, innovation, engineering, and venture operator | Owns or operates the product initiatives and supplies strategy, engineering, infrastructure, and operational discipline |
| OPIT | Brand/alias | Short name for Optimum Prime Innovation & Technology OÜ | Parent of the product ecosystem |
| Collab Teams | OPIT product/project | Collaborative AI, shared knowledge, planning, business context, and marketing execution workspace | Sibling of Serenart; reusable collaboration and AI methodology layer |
| Serenart | OPIT product/project | AI-supported wellbeing, mindfulness, creative, audio, and relaxation experience | Sibling of Collab Teams; domain-specific application of selected collaborative AI methods |
| Human user | Actor | Sets goals, supplies context, reviews outputs, and makes decisions | Retains responsibility and oversight |
| AI Member | AI actor | Provides role-specific assistance inside an AI Team | Assistive; not an autonomous final decision-maker |
| AI Team | Collaboration container | Groups a goal, people, AI Members, workspaces, files, tasks, conversations, and memory | Primary Collab Teams operating unit |
| Workspace | Scope boundary | Organizes team knowledge and activity by stable identifier | Scopes files, notes, messages, Planner items, retrieval, and memory views |

### 2.2 Brand architecture

The canonical hierarchy is:

```text
OPIT — parent company, strategy, engineering, and venture operations
├── Collab Teams — collaborative AI and knowledge-work platform
└── Serenart — wellbeing, mindfulness, art, and relaxation platform
    └── may use selected Collab Teams methodology and AI-team concepts
```

Do not describe Serenart as a subsidiary of Collab Teams. Do not describe Collab Teams as Serenart's parent. Do not imply that every OPIT service is delivered through Collab Teams. Public material should describe both products as OPIT projects unless corporate counsel establishes a different legal structure.

### 2.3 Canonical Serenart domain

**Confirmed:** Serenart's canonical domain is `https://serenart.art`. Production configuration should use the canonical domain consistently in product metadata, legal documents, OAuth redirect URIs, analytics, sitemaps, search-console properties, emails, and cross-product links. Any owned `www` or legacy variant should redirect to the canonical URL rather than create duplicate public identities.

## 3. Company mission and venture thesis

### 3.1 Confirmed OPIT positioning

OPIT positions itself as a senior-led technology strategy and delivery partner that takes business-critical technology from discovery and architecture through implementation, production, and continuous improvement. Relevant capabilities include AI agents, retrieval-augmented generation, workflow automation, voice and vision AI, frontend and backend product engineering, data, DevOps, infrastructure, security, and technical advisory.

### 3.2 Venture thesis

The two products form a mutually reinforcing system:

- Collab Teams productizes the method for humans and specialized AI Members to work with shared goals and persistent, scoped context.
- Serenart applies AI, audio, creative media, and guided interaction to wellbeing and mindfulness while maintaining strong safety boundaries.
- OPIT supplies engineering, governance, and commercialization discipline.
- Collab Teams can be used as OPIT's internal operating workspace, creating authentic product feedback and a demonstrable customer story.
- Serenart can validate a domain-specific application of AI collaboration while exposing reusable requirements for consent, safety, personalization, media, and voice.

The products must still have distinct market promises. Collab Teams should not become a generic wrapper around Serenart, and Serenart should not expose workplace-productivity complexity that distracts from a calm wellbeing experience.

## 4. Shared strategic objectives

### 4.1 Immediate objectives: production readiness

1. Establish a reproducible release process for each web application, API, Firebase configuration, workflows, vector infrastructure, and provider integration.
2. Resolve all launch-blocking security, privacy, AI-governance, data-retention, backup, restore, deletion, legal-entity, and vendor-contract questions.
3. Validate the highest-value user journeys end to end in production-like environments.
4. Create observable support and incident processes with named owners and escalation paths.
5. Publish accurate product, pricing, privacy, terms, cookie, AI-transparency, security, support, and contact information.
6. Launch narrowly enough to learn safely, with controlled cohorts and explicit success/failure criteria.

### 4.2 Commercial objectives

1. Identify a narrow initial customer segment for each product rather than marketing to everyone.
2. Prove a repeated problem, activation event, and willingness to pay.
3. Measure acquisition cost, activation, engagement, retention, support cost, provider cost, and gross margin.
4. Turn founder-led learning into reusable onboarding, sales, support, and product documentation.
5. Build credible evidence for revenue, partnerships, grants, investment, or acquisition without inflating unverified metrics.

### 4.3 Operating principles

- Human purpose and approval remain central.
- Claims must match implemented and deployed capability.
- Privacy, tenant boundaries, and workspace authorization take priority over convenience.
- Sensitive user content must not leak into logs, analytics, unrelated teams, public material, or model training.
- Every launch metric needs a definition, data source, owner, and review cadence.
- Limited resources should be concentrated on one measurable launch wedge per product.
- Real usage of Collab Teams by OPIT is valuable only if feedback is recorded, prioritized, and converted into product decisions.

# Part I — Collab Teams Project Dossier

## 5. Collab Teams product definition

### 5.1 Confirmed product purpose

Collab Teams is a multilingual, team-centered AI collaboration platform. Human members and specialized AI Members work toward shared objectives using persistent context rather than isolated prompts. A team can combine members, AI Members, workspaces, private files, folders, notes, messages, Planner items, conversation history, business context, marketing context, semantic retrieval, and memory visualization.

The product is a productivity, collaboration, document-intelligence, and workflow-support system. AI is assistive and scoped to authorized team/workspace context. It must not be presented as an autonomous final decision-maker.

### 5.2 Target problems

Collab Teams is designed to address:

- fragmented AI interactions with no durable project context;
- knowledge distributed across files, conversations, notes, tasks, and business systems;
- difficulty assembling multidisciplinary expertise for small teams;
- repeated prompting and loss of decisions between sessions;
- poor traceability between goals, source material, recommendations, and execution;
- operational friction between planning, collaboration, content work, and follow-up.

### 5.3 Core user journeys

The launch-critical journeys are:

1. A user understands the product, creates an account, and provides required consent.
2. The user discovers, creates, or receives an assisted recommendation for an AI Team.
3. The user customizes AI Member names and team composition without breaking stable member identity.
4. The user creates or selects a Workspace.
5. The user uploads authorized files, controls visibility, and confirms indexing status.
6. The user asks an AI Member a question requiring uploaded knowledge and receives a grounded answer with source names.
7. The user creates a Planner item, assigns it to a human or AI Member, reviews/refines AI interpretation, and explicitly approves the scope.
8. The user collaborates through Team Inbox/messages and notifications.
9. The user reviews conversation history and memory/context surfaces.
10. The user manages team membership, roles, workspace access, and removal/leave flows.
11. Where authorized, the team reads selected Business Company or Marketing Publisher/Campaign context.
12. The user can reach help, support, privacy, terms, data-rights, and deletion/export information.

### 5.4 Current product surface

**Confirmed:** The active web application supports English, Spanish, French, and Italian, desktop and mobile navigation, public product/legal routes, and authenticated team routes. Current team capabilities include:

- AI Team creation, discovery, invitations, membership, roles, and removal/leave lifecycle;
- stable Workspace IDs, localized labels, ordering, member assignment, access requests, and controlled deletion/reassignment;
- private team Files with nested folders, rename/move, search, sorting, breadcrumbs, responsive behavior, and visibility controls;
- Notes and immutable human messages with Inbox/Sent/thread/reply/unread behavior;
- Planner calendar/list/Gantt views, priorities, subtasks, duration, status, human/AI assignment, projections, notifications, and deep links;
- AI-assigned task interpretation, refinement, approval, reopen, retry, and stale-callback protection;
- encrypted shared Password records with auto-locking;
- voice and text AI conversations, member/language selection, dynamic prompting, and persistent team conversation history;
- RAG over authorized indexed file content and separate file/folder metadata tools;
- Memory Graph views backed by scoped vector queries;
- independent Business and Marketing modules with explicit team authorization;
- Help, FAQ, Feedback, Overview, Community, Profile, Settings, Pricing/Plans, and legal surfaces.

### 5.5 AI Member naming and identity

**Confirmed design rule:** Stable IDs, not display names, must identify AI Members. `AI-Companion-Platform-id` is the canonical platform identifier. `AI-Companion-CollabTeams-Name` is a user-facing, customizable name used in teams, prompts, and presentation. Provider-specific values such as ElevenLabs voice IDs, source voice names, or other legacy/provider identifiers must not be used as the member's product identity.

The assisted team-creation model may recommend culturally and linguistically appropriate display names. It must not be constrained to the companion catalog's existing names. After a draft role is matched to an available platform companion, the stable platform ID preserves capability mapping while the generated or user-edited Collab Teams name remains the presentation name.

## 6. Collab Teams architecture and data flow

### 6.1 Confirmed architecture

- Web: React 18, strict TypeScript, Vite, pnpm workspaces, and Turborepo.
- Identity and operational data: Firebase Authentication and Firestore.
- Trusted integration boundary: a separate Next.js API repository on Node.js.
- File bytes: private Vercel Blob objects mediated through authenticated API routes.
- Workflow orchestration: n8n on private infrastructure.
- Vector retrieval: Qdrant with team/workspace payload scoping.
- Current document-query inference: Ollama Cloud for embeddings/generation.
- Conversational voice/text: ElevenLabs agents with a dynamically overridden system prompt.
- Payments: Stripe implementation behind a product feature flag.
- Analytics: GA4 initialized only when configured and consent is granted.

### 6.2 RAG flow

The current document-question path is:

1. The authenticated client sends a natural-language question with browser-controlled active Team and Workspace context.
2. The API validates identity and Team membership before forwarding to n8n.
3. n8n validates the payload and creates a query embedding.
4. Qdrant searches vectors filtered by Team and, when appropriate, Workspace and explicit filename.
5. Retrieved chunks are assembled with source metadata.
6. Ollama Cloud generates an answer constrained to retrieved context.
7. The answer returns with sources, chunk count, model metadata, and a `hasContext` state.
8. The conversational agent communicates the answer and source filenames.

The ingestion and query embedding model and vector dimensions must match. A model/dimension change requires a planned re-index. Restricted files must not be RAG-indexed until requester-level retrieval access can enforce their visibility rules.

### 6.3 Important security boundaries

- The browser contains public configuration and authenticated user state, not service credentials.
- API routes own Firebase Admin, Blob, Qdrant, workflow, provider, callback, and webhook secrets.
- Team and Workspace identity is authorized by the platform; the model must not choose tenant identifiers.
- File operations and Memory Graph endpoints are authentication- and authorization-aware.
- Business and Marketing collections deny direct browser access; the trusted API enforces owner, Team, Company/Publisher/Campaign, and capability rules.
- Password vault data stores ciphertext and encryption metadata, never plaintext credentials or a vault passphrase.
- Analytics and usage records must never be repurposed for employee surveillance or individual productivity scoring.

## 7. Collab Teams Business and Marketing modules

### 7.1 Business

**Confirmed:** Business is an independent, user-owned knowledge layer, not an ERP or accounting system. It organizes Companies and imported/curated Customers, Vendors, Products, Services, Quotes, Invoices, Credit Memos, relationships, and informational reports. Teams receive explicit per-Company access. The AI context tool is read-only and repeats authorization checks.

Important boundaries:

- Reports are estimates, not audited accounting outputs.
- No authoritative payment allocation, tax, journal, inventory, reconciliation, or accounting engine exists.
- Source business systems remain authoritative.
- Relationships to Files, Planner, Inbox, and conversations never broaden access.
- The AI tool does not mutate Business records.

**Recommended OPIT use:** Create OPIT as a Company and maintain a separate Company context for each product only if this reflects the desired reporting model. Import a minimal, non-sensitive operating dataset: vendor register, launch budget assumptions, commercial pipeline, product/service catalog, and approved quotations/invoices. Do not upload secrets, bank credentials, raw payroll, or unnecessary personal data.

### 7.2 Marketing

**Confirmed:** Marketing is an independent, user-owned publishing workspace. Its hierarchy is `User → Publisher → Campaign → Content → Publication Target → Publication Job`. Teams can receive explicit access to selected Publishers. The AI context tool is authorized and read-only.

Provider status is not uniform:

- Facebook/Instagram account connection exists, but publishing is not implemented in the current provider contract.
- YouTube supports a controlled private-video upload path.
- Threads supports text posts.
- LinkedIn supports public text posts to a personal member profile.
- Pinterest supports JPEG/PNG image Pins.
- TikTok supports direct video posts with required creator/privacy/disclosure checks; a sandbox end-to-end publication was recorded.
- X supports text, image, GIF, or video posts.
- Production credentials, provider review, quotas, and console configuration remain external gates.
- Marketing analytics/metric ingestion remains pending.

**Recommended OPIT use:** Create distinct Publishers for OPIT, Collab Teams, and Serenart. Use Campaigns for launch phases and content pillars. Require human approval and the final Review Publication step. Keep provider publishing disabled until each provider has production credentials, approved redirect URIs, correct permissions, a rollback plan, and a controlled test record.

## 8. Collab Teams commercial model

### 8.1 Confirmed current state

Paid subscriptions are feature-flagged. The present UI configuration includes Free, Pro, Team, and Enterprise concepts. Default displayed Pro pricing is 19 monthly or 190 yearly, and Team pricing is 49 monthly or 490 yearly, in configured USD/EUR/GBP-aware presentation. Enterprise is contact/custom pricing. These values are configuration, not final approved commercial commitments.

Stripe checkout and subscription lifecycle handling exist. PayPal is not operational and must not be offered as active. Feature-gate definitions do not prove that every entitlement is fully enforced.

### 8.2 Recommended commercial validation

Before enabling paid subscriptions:

1. Choose the initial target segment and exact paid promise.
2. Reconcile pricing-page copy, Stripe products/prices, taxes/VAT, invoices/receipts, cancellation, refunds, trial behavior, failed-payment handling, support expectations, legal terms, and actual entitlement enforcement.
3. Test checkout, webhook signature verification, idempotency, plan changes, renewal, cancellation, failure, and access downgrade.
4. Calculate variable cost per active team: LLM/embedding use, ElevenLabs minutes, Blob storage/bandwidth, Qdrant, n8n, Firebase, Vercel, email, support, and payment fees.
5. Run founder-led design-partner pilots before broad self-service acquisition.

### 8.3 Recommended initial customer hypotheses

Test, do not assume, these segments:

- founders and very small companies needing multidisciplinary support without hiring every specialty;
- consultants and agencies managing contextual client work;
- product/innovation teams coordinating research, files, tasks, and AI-assisted execution;
- professional communities or accelerators that can deploy repeatable team templates;
- organizations seeking governed, human-approved AI workflows rather than isolated chat tools.

The recommended initial wedge is **founder-led small teams preparing a launch or transformation**, because OPIT can dogfood the full workflow and produce a credible case study. The message should focus on maintained context and movement from knowledge to approved action, not the number of AI personas.

## 9. Collab Teams known risks and launch gates

| Priority | Risk/gate | Current evidence | Required resolution |
| --- | --- | --- | --- |
| P0 | Repository n8n document-query export contains an obsolete embedding endpoint | Confirmed documentation risk | Export, sanitize, version, test, and record the active workflow |
| P0 | Live n8n, Qdrant, Ollama Cloud, ElevenLabs, Vercel, Firebase, Stripe, and social-provider state cannot be proven from Git | External-state boundary | Create a deployment manifest and controlled production verification record |
| P0 | Retention, backup expiry, deletion verification, and restore-test evidence are incomplete | Confirmed governance gap | Approve a data-class schedule and test deletion/export/restore behavior |
| P0 | Controller details, privacy contact, subprocessors, processing regions/transfers, DPAs, and legal sign-off remain open | Confirmed legal gap | Complete counsel/privacy review and update legal pages and records |
| P0 | No consolidated service dashboard, alert ownership, or canonical production workflow versions | Confirmed operations gap | Define SLIs/SLOs, alerts, owners, escalation, and deployment inventory |
| P0 | Restricted file ACLs are not equivalent in RAG | Known design boundary | Continue excluding restricted files or implement requester-aware vector retrieval |
| P0 | Paid-plan promise may exceed verified enforcement/operations | Feature-gated state | Complete entitlement matrix and end-to-end billing certification |
| P1 | API route, workflow-contract, webhook, Blob authorization, and Memory Graph tests are incomplete | Test gap | Add targeted automated integration/security coverage |
| P1 | Community and legacy project data contain inherited or placeholder content | Catalog finding | Editorially validate, replace, or remove before marketing as curated content |
| P1 | Marketing provider readiness differs by channel | Confirmed boundary | Publish accurate capability status and activate one provider at a time |
| P1 | No dedicated secure AI-incident register | Governance gap | Implement minimal secure register and response drills |
| P1 | Documentation drifts across web, API, workflow, and handover files | Confirmed | Assign a release documentation owner and freshness review |

# Part II — Serenart Project Dossier

## 10. Serenart product definition

### 10.1 Confirmed product purpose

Serenart is an OPIT wellbeing and creative platform combining content, audio, AI-assisted interaction, guided experiences, mindfulness, meditation, relaxation, artistic experience, and personalization. Its intended value is to support self-awareness and everyday wellbeing through a sensitive combination of technology, art, and media.

Serenart is explicitly **non-clinical and non-therapeutic**. It is not a medical device, diagnostic system, psychological or psychiatric tool, clinical decision-support system, treatment, or substitute for professional healthcare.

Approved positioning concepts include:

- wellbeing and relaxation;
- mindfulness and meditation;
- art and creative self-expression;
- self-awareness;
- personalized non-clinical content;
- informational, carefully governed biofeedback-inspired experiences if introduced.

Disallowed claims include diagnosing, treating, curing, preventing, or objectively determining anxiety, depression, trauma, insomnia, stress disorders, psychological state, or any health condition.

### 10.2 Target audiences to validate

The current source set identifies mindfulness users, therapists, creatives, and wearable/device users as possible audiences. These are not one homogeneous segment and must not be launched with one message.

**Recommended primary hypothesis:** digitally comfortable adults who already use mindfulness, ambient audio, journaling, or relaxation apps and want a more personal, artistic, conversational experience without clinical claims.

**Secondary hypotheses:**

- creators seeking guided reflection and immersive audio/art experiences;
- wellbeing practitioners using non-clinical content as an optional supplement, with clear professional-use boundaries;
- technology enthusiasts interested in responsible personalization and future wearable-informed experiences.

Do not target vulnerable users with manipulative dependence claims. Do not market AI companions as replacements for human relationships or care professionals.

### 10.3 Product families and journeys

Confirmed product families include:

- content and media discovery;
- audio playback and immersive sessions;
- AI-guided conversations and companions;
- AI Teams and collaborative discovery concepts;
- favorites and playlists;
- mobile-first and desktop experiences;
- billing, account, access, and operational flows.

Launch-critical user journeys are:

1. Understand the non-clinical promise and AI nature of the experience.
2. Create/sign into an account and make informed consent choices.
3. Discover relevant content or a guided experience.
4. Start, pause, resume, and complete audio/media playback reliably on mobile and desktop.
5. Select an AI companion, language, and interaction mode.
6. Have a transparent AI interaction with safe escalation language.
7. Save favorites/playlists and return to useful content.
8. Review/delete/export applicable personal history.
9. Understand subscription status, billing, cancellation, and support.
10. Reach crisis/emergency guidance when user language indicates immediate risk; Serenart itself must not attempt clinical intervention.

## 11. Serenart architecture and dependencies

### 11.1 Confirmed technical shape

- React 18 single-page application with route-driven surfaces.
- Firebase is the primary backend for authentication and operational data.
- The product also contains Supabase client capability/configuration, but Firebase is the documented default provider; production use must be verified.
- ElevenLabs supports conversational AI and text-to-speech interactions.
- Vercel Blob supports media/storage flows.
- React Query supports client data fetching/state.
- WaveSurfer supports audio waveform/playback functionality.
- PDF and page-flip libraries support document/media presentation.
- GA4 integration exists and must remain consent-gated.
- n8n configuration exists for workflow automation.
- Mobile and desktop surfaces are intentionally distinguished.
- Audio and media are core product systems, not optional decoration.

### 11.2 Known AI modules and sensitive data

The current AI system register covers:

- live ElevenLabs companion conversations;
- persisted conversation transcripts and metadata;
- team and content recommendation logic;
- AI Team creation/management and discovery;
- semantic Memory Graph exploration using Qdrant-backed data;
- conversational selection, routing, history, and language flows.

Potentially processed data includes account identifiers, voice, transcripts, wellness preferences, content history, journals/self-reflection, recommendations, usage analytics, team collaboration metadata, and—only if enabled in the future—wearable or physiological signals such as sleep, HRV, EEG, heart rate, or stress indicators.

### 11.3 Data and vendor rules

- Collect only data necessary for a documented purpose.
- Obtain explicit, informed consent before processing sensitive, health-adjacent, biometric, wearable, or physiological data.
- Do not train models on user data without explicit consent and contractually safe provider terms.
- Do not place raw journals, transcripts, wellness signals, voice content, or identifiers into analytics events.
- Separate identity from analytics where practical.
- Enforce least privilege and team/member visibility.
- Define retention, export, deletion, backup purge, and audit evidence for every material data category.
- Review provider regions, subprocessors, transfer mechanisms, retention, security, incident duties, and model-training terms.

## 12. Serenart AI safety and governance

### 12.1 Risk position

The documented baseline treats Serenart as limited/low risk only while it remains non-clinical, avoids prohibited practices, discloses AI interaction, and applies appropriate safeguards. This classification is a working product/governance position, not legal approval.

Risk escalates if Serenart:

- diagnoses or infers medical, psychiatric, or psychological conditions;
- claims treatment or clinical benefit;
- presents emotion inference as objective fact;
- performs biometric identification or surveillance;
- materially affects users through automated decisions;
- processes wearable/health data without strict consent and controls;
- manipulates, shames, pressures, isolates, or exploits vulnerable users;
- exposes private reflections or health-adjacent content beyond authorized recipients.

### 12.2 Required safeguards

1. Clear disclosure that the user is interacting with AI.
2. Persistent, understandable non-medical and non-therapeutic positioning.
3. Safer prompt rules for health-adjacent statements and uncertainty.
4. Human review for public or consequential wellness content.
5. A crisis/self-harm escalation design reviewed by qualified professionals and counsel.
6. Prompt-injection, tool-abuse, and data-exfiltration defenses.
7. Output evaluation for harmful advice, dependency language, hallucination, bias, privacy leakage, and age-inappropriate content.
8. A current model/vendor inventory and AI system register.
9. AI-literacy training for builders, reviewers, marketers, support, and content owners.
10. An incident process for harmful output, privacy leakage, missing disclosure, or unsafe manipulation.

### 12.3 Future biofeedback/neurofeedback boundary

Biofeedback, neurofeedback, EEG, HRV, sleep, heart rate, stress, or emotion-related capabilities are **future, risk-sensitive concepts**, not a basis for present-tense clinical marketing. Before any such feature is designed or released, require:

- a separately approved product purpose and claims matrix;
- legal classification review, including whether medical-device rules may be implicated;
- a DPIA/health-data assessment;
- explicit consent and withdrawal flow;
- data minimization, accuracy limitations, and deletion behavior;
- vendor/device evidence and security review;
- qualified domain review and human oversight;
- a controlled research/beta protocol;
- new safety tests and incident procedures.

## 13. Serenart commercial strategy

### 13.1 Positioning recommendation

Lead with the experience and outcome category, not with a long technology list:

> Serenart is an artistic, AI-supported space for everyday mindfulness, relaxation, and self-awareness—personalized without pretending to diagnose or treat.

The differentiators to test are:

- combination of conversational guidance, audio, art, and mindful interaction;
- emotionally resonant personalization with transparent limits;
- deliberate non-clinical positioning and governance;
- an experience designed for return rituals rather than one-off content consumption;
- future interoperability with user-controlled signals only when safe and justified.

### 13.2 Monetization hypotheses

Do not finalize pricing without user and cost evidence. Candidate structures to test:

- free discovery layer plus paid personalized sessions, expanded content, history, playlists, or premium voices;
- monthly and annual individual subscription;
- themed content packs or creator collaborations, provided licensing is clear;
- practitioner/partner access for non-clinical guided wellbeing programs;
- carefully scoped B2B wellbeing offering, avoiding employee monitoring and health inference.

For every option, model voice minutes, generation, media delivery, storage, support, payment fees, content licensing/production, refunds, and expected engagement. Avoid an unlimited promise until abuse limits and unit economics are known.

### 13.3 Go-to-market recommendation

Launch to a small cohort around one repeated ritual, such as a personalized 10–20 minute evening relaxation or creative reflection routine. Measure whether users complete it, return, save content, and report value. Expand only after proving retention and safe operation.

Potential acquisition channels:

- founder-led community outreach and demonstrations;
- educational content on mindful technology, sound, creativity, and responsible AI;
- creator/musician/artist collaborations with explicit rights;
- partnerships with non-clinical wellbeing practitioners;
- SEO landing pages built around specific non-medical use cases;
- short-form demonstrations of experiences, clearly labeled when AI-generated.

## 14. Serenart known risks and launch gates

| Priority | Risk/gate | Current evidence | Required resolution |
| --- | --- | --- | --- |
| P0 | Clinical/therapeutic interpretation of copy or AI outputs | Explicit no-go criterion | Claims review, prompt/evaluation tests, visible disclaimers, human escalation rules |
| P0 | Raw transcripts, journals, voice, or wellness data retained without approved schedule | DPIA and retention gap | Data map, legal basis, consent, retention, export/deletion, backup-purge proof |
| P0 | Vendor/model policies and regions not fully verified | Model inventory contains unknowns/placeholders | Confirm actual providers, contracts, DPA, no-training terms, regions, and subprocessors |
| P0 | Build/deploy/rollback path and live configuration need reproducible evidence | Diligence no-go criterion | Clean install/build/deploy record, rollback drill, environment manifest |
| P0 | Access control, backup, restore, and deletion not proven end to end | Diligence requirement | Authorization tests plus backup/restore/deletion evidence |
| P0 | Crisis and harmful-output handling requires qualified review | Safety-critical gap | Define, test, and document response with professional/legal input |
| P1 | Single-person operational dependency | Explicit diligence no-go criterion | Runbooks, credentials escrow/access policy, ownership matrix, handoff drill |
| P1 | Critical vendor dependency lacks documented fallback | Explicit diligence no-go criterion | Vendor failure modes, degraded behavior, export/migration plan |
| P1 | Product audience is too broad | Strategy issue | Select launch wedge and evidence-based persona |
| P1 | Content/media/IP ownership may be unclear | Diligence no-go criterion | Rights register for code, music, art, voices, prompts, datasets, and trademarks |
| P1 | Future wearable/neurofeedback language may create regulatory overreach | Known risk trigger | Keep future-tense; require separate review before build or marketing |

# Part III — Shared Launch and Operating Plan

## 15. Production-readiness definition of done

A product is not production-ready merely because it builds. For each product, the founder should approve a release record containing:

### 15.1 Product and UX

- Named target user and launch use case.
- Accurate scope and non-goals.
- Tested onboarding, core value journey, return journey, billing/support, and account/data-rights flows.
- Responsive mobile and desktop checks.
- Accessibility review covering keyboard use, focus, labels, contrast, screen-reader-critical paths, reduced motion, and media controls.
- Clear empty, loading, failure, retry, and offline/degraded states.
- Four-language parity where a product claims support; otherwise explicitly list the available languages.

### 15.2 Engineering and release

- Reproducible clean install, type-check, tests, and production build.
- Environment-name inventory with owners; no secret values in shared documents.
- Versioned deployment manifest for web, API, Firebase rules/indexes/functions, n8n workflows, Qdrant schema, and provider configurations.
- Database/index/rule migrations recorded with target, dry run, counts, and rollback/recovery choice.
- Rollback procedure tested for web/API and documented for external workflows.
- Dependency, license, and vulnerability review.
- Performance budgets for startup, route transitions, API latency, retrieval latency, audio start, and error rate.

### 15.3 Security and privacy

- Threat model for authentication, authorization, file access, prompt injection, cross-tenant leakage, OAuth, callbacks, webhooks, SSRF, and secret exposure.
- Least-privilege review of Firebase, Vercel, n8n, Qdrant, provider consoles, and administrative accounts.
- MFA and recovery procedures for all production administrators.
- Encryption and key-rotation responsibilities.
- Data inventory, purposes, legal bases, consent records, retention periods, export, deletion, and backup purge.
- Vendor/subprocessor inventory and contracts.
- Incident response contacts and tabletop exercise.
- Privacy and cookie behavior verified against actual analytics and providers.

### 15.4 AI governance

- Current AI system and model inventories.
- Documented provider/deployer responsibilities and applicable legal review.
- AI notices and generated-content labeling where required.
- Human-approval points for external publication, destructive actions, permission changes, material business changes, and health-adjacent content.
- Evaluation set for grounding, hallucination, unsafe advice, privacy leakage, prompt injection, bias, language quality, and refusal/escalation behavior.
- Audit metadata sufficient for investigation without storing unnecessary sensitive content.

### 15.5 Operations

- Named service owner and backup owner.
- Monitoring for availability, errors, latency, workflow failures, provider failures, queue backlog, billing webhooks, file indexing, and cost anomalies.
- Alert thresholds and escalation channels.
- Support intake, severity definitions, response targets, user communication templates, and bug triage.
- Backup schedule, recovery-point objective, recovery-time objective, and restore-test record.
- Status-page/incident-communication decision.
- Daily launch dashboard and go/no-go owner.

### 15.6 Commercial and legal

- Final legal entity and contact details on all policies and invoices.
- Terms, privacy, cookies, data-rights, acceptable-use, AI-transparency, refunds/cancellation, and support terms reviewed for the actual product.
- Final price and entitlement matrix reconciled with product behavior.
- VAT/tax/invoicing treatment reviewed for target markets.
- Brand, domain, trademark, code, content, music, image, voice, dataset, and contractor IP ownership recorded.
- Customer promises and public metrics backed by evidence.

## 16. Recommended phased launch

### Phase 0 — Truth and control (weeks 1–2)

- Freeze the canonical product claims and launch scope.
- Build the production deployment/provider manifest.
- Verify that all Serenart production links, metadata, integrations, and redirects use `https://serenart.art` as the canonical domain.
- Inventory all production data, vendors, owners, and secrets locations without copying secret values.
- Classify P0 risks and assign one accountable owner per risk.
- Export and sanitize active n8n workflows; compare them with repository versions.
- Confirm Qdrant schema, vector model/dimensions, payload indexes, backups, and deletion behavior.
- Reconcile legal pages and privacy/cookie behavior with actual services.
- Define the core activation event and five launch metrics per product.

### Phase 1 — Controlled internal alpha (weeks 2–4)

- Operate the OPIT launch program entirely inside a dedicated Collab Teams AI Team.
- Upload this document and a minimal approved evidence set.
- Use Workspaces, Files, Planner, Inbox, Business, and Marketing in real workflows.
- Record friction as reproducible product feedback, not informal observations.
- Run security, deletion, restore, authorization, billing, and provider failure tests.
- Run Serenart AI safety evaluations and the must-not-break media journeys.
- Produce support and incident runbooks and conduct a tabletop incident.

### Phase 2 — Design-partner/private beta (weeks 4–8)

- Recruit a small, deliberately selected cohort for each product.
- Use founder-led onboarding and obtain explicit research/communication consent.
- Establish baseline task completion, activation, time-to-value, week-1/week-4 retention, safety, support, cost, and qualitative value.
- Avoid paid acquisition until activation and retention are credible.
- Release weekly only when telemetry and rollback are adequate.
- Close or formally accept every P0 issue before expanding access.

### Phase 3 — Paid pilot/soft launch (weeks 8–12)

- Enable one simple paid offer per product or continue free beta if payment/legal readiness is incomplete.
- Test the entire customer lifecycle from landing page to cancellation and data request.
- Publish transparent capability boundaries and a public support path.
- Activate only verified social-publishing providers.
- Create the first evidence-based OPIT case study using Collab Teams, without invented metrics.

### Phase 4 — Scaled growth (after evidence)

- Expand acquisition only when activation, retention, gross margin, support load, and safety remain within approved thresholds.
- Add segments and features through explicit experiments.
- Prioritize integrations requested by retained users, not speculative breadth.
- Formalize partner, grant, funding, or acquisition materials from audited evidence.

## 17. Recommended Collab Teams workspace structure for this program

Create one private AI Team named, for example, **OPIT Product Launch Command Center**. Preserve AI Member stable platform IDs even if display names are changed.

Recommended Workspaces:

1. **00 — Command Center and Decisions**: objectives, launch stage, weekly review, decision log, dependencies, and executive dashboard.
2. **01 — OPIT Company and Finance**: corporate details, budget, runway, vendors, funding, grants, contracts, and financial assumptions.
3. **02 — Collab Teams Product and Engineering**: product scope, architecture, backlog, QA, deployments, RAG, AI Members, and billing.
4. **03 — Serenart Product and Engineering**: product scope, audio/media, companion behavior, mobile UX, deployments, and content systems.
5. **04 — Security, Privacy, Legal, and AI Governance**: data maps, DPIAs, policies, vendor reviews, AI registers, incidents, and launch gates.
6. **05 — Market and Customer Research**: interviews, competitor evidence, personas, jobs-to-be-done, objections, and willingness-to-pay tests.
7. **06 — Brand, Content, and Growth**: positioning, messaging, SEO, social, campaigns, creative assets, and channel experiments.
8. **07 — Sales, Partnerships, and Funding**: design partners, pipeline, grants, investors, diligence, and partnership proposals.
9. **08 — Operations and Customer Success**: onboarding, support, runbooks, service metrics, retention, and incident communication.
10. **09 — Analytics and Experiments**: event definitions, metric dictionary, dashboards, experiment briefs, and results.

Recommended tags:

- Product: `collabteams`, `serenart`, `opit`, or `shared`
- Evidence: `confirmed`, `deployment-unverified`, `recommendation`, `hypothesis`, `decision`
- Priority: `p0`, `p1`, `p2`
- Discipline: `product`, `engineering`, `security`, `privacy`, `legal`, `finance`, `marketing`, `sales`, `operations`, `support`
- Lifecycle: `backlog`, `in-progress`, `blocked`, `review`, `approved`, `released`, `measured`

## 18. Planner governance

Each Planner item should contain:

- desired outcome and user/business value;
- product and Workspace;
- accountable human owner;
- supporting AI Member, if any;
- priority and risk;
- dependencies;
- source/evidence links;
- acceptance criteria;
- test/evidence requirement;
- privacy/security/legal impact;
- target date;
- rollback or recovery note where relevant;
- final decision and outcome metric.

AI-assigned tasks must be refined until the scope is testable and then explicitly approved by a human. AI interpretation is a working brief, not authorization for publication, deletion, permission change, spending, contract acceptance, or production deployment.

## 19. Team role model for limited resources

Use a lean role system with one human accountable owner and AI support. One person may hold multiple roles, but accountability must remain explicit.

| Function | Human accountability | AI contribution |
| --- | --- | --- |
| Founder/Product owner | Vision, tradeoffs, final go/no-go, budget | Synthesis, decision options, backlog refinement |
| Technical/release owner | Architecture, implementation, deployment, rollback | Code/document analysis, QA plans, release checklists |
| Security/privacy/AI-governance owner | Risk acceptance, control evidence, incident decisions | Register maintenance, gap analysis, test-case generation |
| Commercial/finance owner | Pricing, runway, tax/accounting coordination | Models, scenarios, sensitivity analysis |
| Growth/brand owner | Positioning, campaigns, creative approval | Research synthesis, copy variants, content calendars |
| Customer success/operations owner | Onboarding, support, retention, runbooks | Help content, issue classification, trend analysis |
| Legal counsel/external specialist | Legal opinions and contract/policy approval | AI may organize issues but must not replace counsel |
| Wellbeing/clinical-safety adviser for Serenart | Reviews boundaries and high-risk user scenarios | AI may prepare evaluation cases but not approve safety |

Avoid separate AI roles that produce duplicate generic strategy. Prefer complementary specialties tied to outputs and acceptance criteria.

## 20. Metrics and measurement dictionary

### 20.1 Shared business metrics

- Qualified visitors and source.
- Signup conversion.
- Activation rate using a product-specific definition.
- Time to first value.
- Day-1, week-1, week-4, and month-3 retention where cohort size permits.
- Free-to-paid conversion and time to conversion.
- Monthly recurring revenue and annual recurring revenue, only from actual billing data.
- Churn, expansion, refunds, and failed payments.
- Gross margin after variable AI, voice, storage, hosting, support, and payment costs.
- Customer-acquisition cost by channel and payback period.
- Support contacts per active user and median resolution time.
- Safety, privacy, and security incidents by severity.

### 20.2 Collab Teams activation hypothesis

A user is activated when they create/join a Team, define a goal or Workspace, add meaningful context, and complete at least one grounded AI or collaborative action. Candidate evidence includes a sourced file answer, an approved AI Planner brief, or a human/AI workflow completed in the team.

Supporting measures:

- Team creation completion and assisted-creation success/failure/latency.
- Percentage of teams with a second session and second human member where relevant.
- File upload-to-index success and time.
- Grounded-answer success, no-context rate, source use, and user-rated usefulness.
- Planner creation-to-approved-scope and completion rate.
- AI conversation completion, tool success/error, and latency.
- Workspace/member authorization failures and support cases.
- Provider cost per active team and per completed outcome.

### 20.3 Serenart activation hypothesis

A user is activated when they complete a meaningful guided/audio/AI-supported session, save or select a future return path, and return for another session within a defined interval.

Supporting measures:

- Content discovery-to-start and start-to-completion.
- Audio start latency, interruption, resume, and completion.
- Companion conversation start/completion and explicit usefulness rating.
- Favorites/playlists and return-session behavior.
- Opt-in/withdrawal and deletion/export success.
- Harmful-output, crisis-language, disclaimer, and escalation-path test results.
- Voice/AI/media cost per completed session.
- Retention by use case, not inferred emotional state.

### 20.4 Measurement rules

- Never place private file contents, prompts, transcripts, journals, voice, health-adjacent data, or secrets in analytics.
- Analytics requires valid consent.
- A declared event is not a measured result until runtime emission and data quality are verified.
- Small cohorts should be reported with counts and qualitative evidence, not misleading percentages alone.
- Do not publish vanity metrics from fixtures, templates, seeded ratings, or internal testing as customer traction.

## 21. Market research and competitive analysis method

For each product, maintain a dated evidence table with:

- competitor/alternative name and URL;
- target customer and job-to-be-done;
- main promise and proof;
- onboarding and activation path;
- relevant features and meaningful omissions;
- public pricing and packaging date;
- privacy/AI disclosure and trust signals;
- distribution/channel strategy;
- customer praise and complaints from attributable sources;
- reason a user would switch or remain with the alternative;
- implication for the product backlog or positioning.

Include non-software alternatives: hiring consultants, assembling freelancers, using generic chat tools and folders for Collab Teams; meditation apps, music/audio platforms, journaling, human practitioners, and offline routines for Serenart.

Do not produce undifferentiated feature matrices. The useful question is which user problem, workflow, trust requirement, or distribution advantage each alternative owns.

## 22. Brand, content, SEO, and campaign principles

### 22.1 Shared

- Use evidence-based, human language and avoid inflated autonomy claims.
- Separate OPIT corporate services from product promises while showing the ecosystem relationship.
- Provide reciprocal ecosystem links with the correct parent/sibling hierarchy.
- Localize meaning naturally across English, Spanish, French, and Italian; keep legal names and URLs unchanged.
- Label AI-generated public content as required and always review it before publication.
- Maintain a rights register for every image, video, music track, voice, font, dataset, and creator collaboration.

### 22.2 Collab Teams content pillars

- Moving from isolated prompts to maintained team context.
- Governed human/AI collaboration and approval.
- Knowledge-to-action workflows: files, retrieval, Planner, Inbox, Business, and Marketing.
- Small-team operating leverage demonstrated through real OPIT use.
- Practical security, privacy, and AI-governance lessons.

### 22.3 Serenart content pillars

- Mindful technology without clinical overclaiming.
- Sound, art, attention, reflection, and everyday relaxation rituals.
- Transparent and responsible AI companionship.
- Creator stories and the making of experiences.
- User-controlled personalization and privacy.

### 22.4 SEO foundations

- One canonical domain and URL policy per brand.
- Unique page intent, title, description, heading structure, internal links, and structured data where appropriate.
- XML sitemap, robots policy, canonical tags, Open Graph/social previews, and search-console verification.
- Fast, accessible pages with meaningful server-visible copy where feasible.
- Topic clusters based on real user questions, not mass-generated thin pages.
- No medical-condition targeting or treatment claims for Serenart without a new legal/product classification.

## 23. Customer onboarding, support, and retention

### 23.1 Onboarding

Collab Teams onboarding should lead to one useful outcome with minimal configuration: choose a goal, accept/edit a recommended team, create a Workspace, add one approved source, and complete one grounded or planned action.

Serenart onboarding should ask only what is needed to recommend a safe first experience, clearly explain AI and data choices, allow skipping optional personalization, and lead directly to a short session.

### 23.2 Support model

Define:

- a single public support entry point per product;
- severity levels for access/billing, data/security, safety, service outage, and ordinary product issues;
- expected response targets appropriate to the plan;
- incident-to-status communication rules;
- refund/cancellation escalation;
- privacy and data-rights routing;
- responsible disclosure/security contact;
- Serenart safety escalation that does not make support staff act as clinicians.

### 23.3 Retention loop

Retention must come from accumulated value, not manipulative engagement:

- Collab Teams: maintained knowledge, visible progress, reusable decisions, useful reminders, completed work, and trusted collaboration context.
- Serenart: user-chosen rituals, saved preferences, meaningful content discovery, reliable media, and transparent personalization.

Avoid guilt, coercive notifications, false urgency, dependency language, or claims that the AI needs the user.

## 24. Shared risk register

| Risk | Likelihood | Impact | Owner role | Mitigation/decision |
| --- | --- | --- | --- | --- |
| Founder becomes a single point of failure | High | High | Founder/operations | Runbooks, backup owners, access inventory, handoff exercises |
| Scope expands across two products before launch learning | High | High | Product owner | Freeze launch wedges; require evidence for new scope |
| External workflow/provider configuration drifts from Git | High | High | Technical owner | Deployment manifest, sanitized exports, version/hash record, smoke tests |
| User or team data crosses authorization boundaries | Medium | Critical | Security owner | Authorization tests, fixed scopes, least privilege, incident drill |
| AI output is mistaken for verified professional advice | Medium | High/Critical | AI-governance owner | Disclosure, source grounding, uncertainty, human review, product boundaries |
| Serenart is interpreted as clinical/therapeutic | Medium | Critical | Product/legal/safety | Claims matrix, prompt tests, qualified review, strict marketing boundary |
| Variable AI/voice cost makes pricing unprofitable | High | High | Finance/product | Cost telemetry, limits, caching/model routing, package redesign |
| Payment/legal/support launched inconsistently | Medium | High | Commercial owner | End-to-end lifecycle certification before enabling payments |
| Content or media rights are incomplete | Medium | High | Legal/content owner | Asset/IP register and signed licenses/assignments |
| Backup exists but restore fails | Medium | Critical | Technical/operations | Scheduled restore tests and evidence |
| Provider review blocks social or voice capability | High | Medium/High | Integration owner | Capability flags, fallback flow, accurate public copy |
| Analytics violates consent or captures sensitive data | Medium | High | Privacy/analytics | Consent gating, event schema review, payload audits |
| Product learning is distorted by founder-only usage | High | Medium | Research owner | External design partners and structured interviews |
| AI-generated marketing damages trust | Medium | High | Brand owner | Human approval, provenance/labels, brand and claims checks |
| Localization creates inconsistent promises or unsafe language | Medium | High | Localization/product | Four-locale parity, native review for critical copy, placeholder/encoding tests |

## 25. Decision log and unresolved questions

The AI Team should create one decision record per item, including date, owner, options, evidence, decision, consequences, and revisit trigger.

### Company and portfolio

1. What are the exact legal and operating relationships between OPIT and each product?
2. Which product receives primary launch focus if resources conflict?
3. What monthly runway, launch budget, and maximum variable-service spend are approved?
4. Is the near-term goal revenue, design-partner evidence, grant funding, investment, acquisition readiness, or a prioritized combination?

### Collab Teams

1. Which initial segment and use case define the launch wedge?
2. Are current Free/Pro/Team/Enterprise names, prices, limits, and entitlements approved?
3. Which capabilities are truly active in production, and which remain beta/coming soon?
4. What retention periods apply to files, messages, conversations, AI outputs, vectors, logs, backups, and deleted accounts?
5. Will restricted-file RAG be implemented or kept disabled?
6. Which Marketing providers will be production-ready at launch?
7. What service levels and support promises belong to each plan?

### Serenart

1. What single use case defines the first launch experience?
2. Which content and companion experiences are approved and fully licensed?
3. What age eligibility and vulnerable-user safeguards apply?
4. What crisis-language response is approved by qualified reviewers?
5. Are transcripts stored by default, optionally, or not at all, and for how long?
6. Which AI, voice, media, analytics, and storage providers are actually active?
7. Which future wearable/biofeedback concepts should be removed from near-term public promises?
8. What is the approved paid offer, limit model, cancellation policy, and refund policy?

## 26. RAG retrieval guide and canonical facts

Use these query patterns:

- “What is confirmed about [product/feature]?” — return confirmed facts and evidence boundaries.
- “What is recommended for [topic]?” — return proposals and state that founder approval is required.
- “What blocks launch?” — return P0 launch gates first, then P1 risks.
- “What should we do next?” — consider current phase, dependencies, owner, and acceptance evidence.
- “Can we claim [statement] publicly?” — check implemented/deployed state, legal/safety boundaries, and evidence.
- “Can AI execute [action]?” — require human approval for publication, deletion, permissions, spending, contracts, production deployment, and consequential user outcomes.

Canonical relationship statements:

- OPIT is the parent technology and innovation company behind Collab Teams and Serenart.
- Collab Teams and Serenart are sibling OPIT projects.
- Collab Teams provides reusable collaborative AI and knowledge-work methodology.
- Serenart is a non-clinical wellbeing, mindfulness, relaxation, art, and creative experience.
- Stable IDs identify AI Members; display names may be generated or customized.
- Collab Teams uploaded-file retrieval is scoped by authorized Team and Workspace context.
- Collab Teams Business is not an ERP/accounting system.
- Collab Teams Marketing provider capabilities differ and require external configuration/review.
- Collab Teams paid subscriptions remain feature-gated until explicitly enabled and certified.
- Serenart must not diagnose, treat, or replace healthcare professionals.
- Wearable, biometric, biofeedback, or neurofeedback concepts require a separate pre-release review.
- Human owners remain accountable for decisions and irreversible actions.

## 27. Recommended first 20 Planner items

1. Audit production dependencies and confirm that all Serenart URLs, metadata, integrations, and redirects use `https://serenart.art` canonically.
2. Approve one launch wedge and activation definition for Collab Teams.
3. Approve one launch wedge and activation definition for Serenart.
4. Create the production service/deployment manifest for both products.
5. Export, sanitize, version, and test active Collab Teams n8n workflows.
6. Record Qdrant schema, embedding model/dimensions, payload indexes, backup, and re-index process.
7. Complete the data inventory and retention/deletion/export schedule for Collab Teams.
8. Complete the data inventory and retention/deletion/export schedule for Serenart.
9. Verify all active vendors, regions, subprocessors, DPAs, and no-training terms.
10. Reconcile legal-entity, privacy-contact, controller, cookie, and data-rights copy.
11. Run Collab Teams team/workspace/file/RAG authorization tests.
12. Run Serenart companion safety, disclaimer, privacy, and crisis-language evaluations.
13. Run backup restore and deleted-data purge tests for each product.
14. Certify the Collab Teams Stripe lifecycle and entitlement matrix or keep payments disabled.
15. Audit Serenart media, art, voice, code, prompt, and dataset rights.
16. Establish monitoring, alerts, owners, and on-call/escalation rules.
17. Create support severity, response, incident, refund, and privacy-request runbooks.
18. Recruit five to ten qualified design partners per launch wedge, or a smaller justified cohort.
19. Create the metric dictionary and privacy-safe event plan.
20. Conduct a formal go/no-go review with all P0 risks resolved or explicitly accepted by the accountable human.

## 28. Source provenance and freshness

This file was compiled on 2026-12-09 from:

- current Collab Teams implementation documentation under `knowledge/current/`;
- `knowledge/opit-ecosystem.md`;
- Collab Teams compliance and governance records;
- the separate Collab Teams API infrastructure contract;
- current Serenart repository, package configuration, wiki, funding-readiness, diligence, and compliance materials;
- public OPIT positioning at `https://www.optimumprimeit.com/`;
- the public Serenart page at `https://serenart.art/`;
- European Commission AI Act and EU data-protection information.

Key internal source files include:

- `knowledge/current/01-product-navigation.md`
- `knowledge/current/02-collaboration-knowledge.md`
- `knowledge/current/03-ai-automation.md`
- `knowledge/current/04-data-security-operations.md`
- `knowledge/current/06-compliance-governance.md`
- `knowledge/current/07-api-infrastructure.md`
- `knowledge/current/08-commercial-billing.md`
- `knowledge/current/09-engineering-quality-analytics.md`
- `knowledge/current/10-product-catalog-governance.md`
- `knowledge/current/11-open-risks-and-documentation-boundaries.md`
- `knowledge/current/12-business-module.md`
- `knowledge/current/13-marketing-module.md`
- Serenart `knowledge/wiki/Serenart/Project Overview.md`
- Serenart `knowledge/wiki/Serenart/Systems Index.md`
- Serenart `knowledge/raw/funding/readinessPlan/`
- Serenart `compliance/serenart-wellness-positioning.md`
- Serenart `compliance/gdpr-dpia-initial-assessment.md`
- Serenart `compliance/ai-system-register.md`
- Serenart `compliance/ai-risk-classification.md`
- Serenart `compliance/ai-model-inventory.md`
- Serenart `compliance/ai-launch-checklist.md`

Public regulatory references:

- European Commission AI Act overview: `https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai`
- European Commission EU data-protection framework: `https://commission.europa.eu/law/law-topic/data-protection/legal-framework-eu-data-protection_en`

This document is operational guidance, not legal, medical, accounting, tax, investment, or cybersecurity certification. Legal and safety-critical conclusions require qualified human review. Review the document after any material product release, provider/model change, pricing change, legal-policy change, security incident, or at least monthly during launch.

