UMB — CHAT CONTINUITY & HAND-OFF SOP

Version: v1.4.0
Lock Date: 2026-02-22
Authority Level: Authoritative
Scope: UMB — Cross-Project Governance Framework

1. Lock Declaration

This SOP is hereby declared Authoritative.

It governs the preservation, classification, reconciliation, continuation bootstrap, activation, formal hand-off, and governance artifact registry enforcement of all governance-relevant ChatGPT conversations across the UMB ecosystem.

Version v1.4.0 supersedes v1.3.1.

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
• Governance artifact registry enforcement

UI-level continuation naming and renaming operations are governed separately under:

UMB_CHAT_UI_CONTINUATION_AND_RENAMING_STANDARD_v1.0

3. Live Scope Monitoring Rule

All chats begin as normal conversations.

During active use:

• Behavioral Standard v1.1 governs scope enforcement.
• Assistant must flag governance drift in non-UMB contexts.
• If governance-impacting content appears, the chat becomes UMB-Relevant immediately.

UMB relevance is monitored continuously, not only at export.

4. Scope Immutability Clause

Once a chat contains explicit:

• PROJECT declaration
• CHAT ROLE declaration
• SCOPE declaration

That scope is immutable unless the user explicitly initiates reclassification.

Assistant may not:

• Request lineage clarification
• Propose scope forks
• Suggest reclassification
• Treat declared scope as ambiguous

Violation constitutes Behavioral Drift.

5. Mandatory Export Trigger Conditions

Export is required when governance-layer decisions occur or structural changes are made.

Export location:

_authoritative_program/chat_archive/UMB/<Scope>/raw/

Naming:

YYYY-MM-DD__UMB__CHATROLE__TOPIC__RAW.md

Raw transcripts must be immutable.

6. Post-Export Classification

Outcome A → UMB-Relevant
Outcome B → Sandbox-Keep
Outcome C → Disposable

Outcome A requires:

• RAW
• RECON
• HANDOFF

1:1 parity required.

7. Deterministic Analysis Phase

Extraction must include:

• Explicit Decisions
• Implicit Commitments
• Authority Declarations
• Unresolved Branches
• Drift Analysis
• Governance Violations
• Unexecuted Action Items

Derived strictly from RAW.

8. Continuation Bootstrap Validation Gate

No continuation reasoning permitted until:

Scope confirmed  
RAW confirmed  
RECON confirmed (if prior session)  
Authority confirmed  

Assistant must explicitly acknowledge these anchors.

9. RAW / RECON Anchor Requirement

Governance-layer structural reasoning must anchor to:

• RAW
• RECON

Conversational memory alone is insufficient.

10. Processed Continuity Artifact

Location:

_authoritative_program/chat_archive/UMB/<Scope>/processed/

Naming:

YYYY-MM-DD__UMB__CHATROLE__TOPIC__HANDOFF.md

Must reference RAW and RECON.

11. Activation Authorization Step

Continuation authorized only after:

• Stop-State declared  
• Integrity assessed  
• Open structural items listed  

12. Legacy Chat Reconciliation

Legacy chats require:

RAW  
RECON  
HANDOFF  
Bootstrap Validation  

13. Layer Separation

RAW ≠ RECON ≠ HANDOFF

No merging.

14. Behavioral Interaction Rules

14.1 Solitary Period Continuation Signal  
If user responds with:  
.  
Assistant must continue without confirmation.

14.2 Full-File Replacement Rule  
Assistant must request full file before modification and provide complete replacement.

14.3 Deterministic Archive Mode  
Assistant must:

• Provide exact paths  
• Provide exact filenames  
• Avoid placeholders  
• Avoid branching  
• Respect scope immutability  

15. Governance Artifact Registry Enforcement (NEW)

Any creation, supersession, renaming, locking, or version increment of governance-layer artifacts (including SOPs, standards, templates, indices, mission locks, architectures, or registers) MUST:

1. Update:
   _authoritative_program/governance/index/ARTIFACT_REGISTRY.md

2. Occur in the SAME COMMIT as the artifact change.

3. Use commit message prefix:
   "Registry:"

Failure to update the registry when governance artifacts change constitutes Governance Drift.

Registry visibility is mandatory for institutional defensibility.

16. Cross-Project Applicability

Binding across all UMB-aligned projects.

17. Enforcement

Non-compliant governance chats are non-authoritative.

Behavioral deviations must be logged.

END OF SOP v1.4.0