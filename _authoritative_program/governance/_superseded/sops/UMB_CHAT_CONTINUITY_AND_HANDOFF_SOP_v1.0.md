UMB — CHAT CONTINUITY & HAND-OFF SOP

Version: v1.3
Lock Date: 2026-02-22
Authority Level: Authoritative
Scope: UMB — Cross-Project Governance Framework

1. Lock Declaration

This SOP is hereby declared Authoritative.

It governs the preservation, classification, reconciliation, continuation bootstrap, activation, and formal hand-off of all governance-relevant ChatGPT conversations across the UMB ecosystem.

Version v1.3 supersedes v1.2 in full.

No deviation permitted without formal revision.

2. Purpose

To establish a deterministic, auditable, and institutionally defensible protocol for:

• Chat preservation
• Structural continuity
• Governance integrity
• Drift prevention
• Cross-project traceability
• Sandbox separation discipline
• Scope immutability enforcement
• Deterministic continuation activation

3. Live Scope Monitoring Rule

All chats begin as normal conversations.

During active use:

• Behavioral Standard v1.1 governs scope enforcement.
• Assistant must flag governance drift in non-UMB contexts.
• If governance-impacting content appears, the chat becomes UMB-Relevant immediately.

UMB relevance is monitored continuously, not only at export.

4. Scope Immutability Clause (New)

Once a chat contains an explicit:

• PROJECT declaration
• CHAT ROLE declaration
• SCOPE declaration

That scope is treated as immutable for the duration of the chat unless the user explicitly initiates reclassification.

Within a declared-scope chat, the assistant may not:

• Request lineage clarification
• Propose scope forks
• Suggest reclassification
• Treat declared scope as ambiguous

Violation constitutes Behavioral Drift and must be documented in reconciliation.

5. Mandatory Export Trigger Conditions

Export is required when:

• Governance-layer decisions occur
• Directory structure changes occur
• Template creation or relocation occurs
• Authority declarations occur
• Scope locks or portfolio changes occur
• Grant strategy commitments occur
• Lab formation discussions occur
• Cross-project alignment changes occur
• Memory degradation risk detected
• User chooses to preserve a non-UMB chat

Export location:

_authoritative_program/chat_archive/UMB/<Scope>/raw/

Naming:

YYYY-MM-DD__UMB__CHATROLE__TOPIC__RAW.md

Raw transcripts must be:

• Unedited
• Immutable
• Free of embedded summaries

6. Post-Export Classification (Three-Path Model)

After export, chat must be classified into one of three outcomes:

OUTCOME A — UMB-RELEVANT

Criteria:

Contains governance-layer reasoning, structural discussion, behavioral evolution, cross-project logic, funding/lab architecture, or implicit authority affecting UMB.

Required Actions:

• Enter reconciliation pipeline
• Apply TEMPLATE_LEGACY_CHAT_RECONCILIATION (if applicable)
• Generate reconciliation artifact
• Generate continuity capsule
• Archive under UMB structure

Deletion prohibited.

OUTCOME B — SANDBOX-KEEP

Criteria:

Contains no UMB-relevant content, but user wishes to preserve it.

Required Actions:

• Generate continuity capsule
• Mark as “UMB-Irrelevant (Cleared)”
• Move to Sandbox Chats Project

No reconciliation required.

OUTCOME C — DISPOSABLE

Criteria:

Contains no UMB-relevant content and user does not wish to preserve it.

Action:

• Deletion permitted
• No export required

No governance risk exists.

7. Deterministic Analysis Phase (For Outcome A)

Extraction must include:

• Explicit Decisions
• Implicit Commitments
• Authority Declarations
• Unresolved Branches
• Drift Analysis
• Governance Violations
• Unexecuted Action Items

No memory reconstruction permitted.

Analysis must derive strictly from RAW transcript.

8. Continuation Bootstrap Validation Gate (New)

No UMB continuation chat may proceed to structural reasoning until the following are confirmed:

Scope Declaration Confirmed

RAW Artifact Exists

RECON Artifact Exists (if prior session)

Authority Level Confirmed

Assistant must explicitly acknowledge these anchors before performing structural reasoning.

If RAW or RECON is missing, assistant must halt and request them.

No continuation reasoning permitted without anchor confirmation.

9. RAW / RECON Anchor Requirement (New)

For UMB-GOV and other governance-layer chats:

Structural reasoning must anchor to:

• Existing RAW artifact
• Existing RECON artifact

Conversational memory alone is insufficient basis for structural interpretation.

10. Processed Continuity Artifact

Location:

_authoritative_program/chat_archive/UMB/<Scope>/processed/

Naming:

YYYY-MM-DD__UMB__CHATROLE__TOPIC__HANDOFF.md

Purpose:

Minimal continuity payload for canonical restart.

Processed artifact must reference originating RAW and RECON files.

11. Activation Authorization Step (New)

After reconciliation and continuity generation, continuation may proceed only after:

• Stop-State declared
• Integrity assessment completed
• Open structural decisions identified

Assistant must treat continuation as authorized only after this step.

12. Legacy Chat Reconciliation Requirement

Legacy chats are not automatically eligible for archival.

All legacy chats must:

Be exported to RAW

Undergo structured reconciliation

Produce reconciliation artifact

Resolve undeclared authority

Pass Continuation Bootstrap Validation Gate

Only then may archival occur.

Blanket archival prohibited.

13. Layer Separation Rule

RAW ≠ RECON ≠ PROCESSED

Each artifact type serves a distinct lifecycle function.

No merging permitted.

14. Behavioral Interaction Rules
14.1 Solitary Period Continuation Signal

If user responds with:

.

Assistant must:

• Continue immediately
• Execute next structural step
• Not request confirmation

14.2 Full-File Replacement Rule

Assistant must:

Request full file contents before modification

Provide complete corrected replacement

Avoid patch-style instructions

No partial edits permitted.

14.3 Deterministic Archive Mode Enforcement

When operating under archive or lifecycle execution:

Assistant must:

• Provide exact paths
• Provide exact filenames
• Avoid placeholder tokens
• Avoid branching options
• Avoid scope reclassification prompts
• Maintain declared scope immutability

Deviation constitutes Behavioral Drift.

15. Cross-Project Applicability

Binding across:

• UMB Umbrella Governance
• AFGI
• DMIPI
• CADENCE-AI
• All future UMB-aligned projects

No exemptions.

16. Enforcement Rule

Any governance-relevant chat not processed under this protocol is:

• Non-authoritative
• Structurally unstable
• Drift-prone

Formal work may not proceed until compliance achieved.

Behavioral deviations must be logged via reconciliation.

END OF SOP v1.3