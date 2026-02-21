UMB_ARCHIVE_PROJECT_STANDARD_v1.0

Authority Level: Authoritative
Status: Locked
Scope: UMB — Cross-Project Governance Framework
Effective Date: 2026-02-21

1. Purpose

This standard formalizes the creation and operation of dedicated ChatGPT archive projects within the UMB governance ecosystem.

It ensures:

UI-level structural hygiene

Deterministic lineage preservation

Elimination of active/archived chat ambiguity

Reviewer-visible governance discipline

Prevention of scope drift across memory resets

This standard governs ChatGPT project organization only.
It does not replace Git-level archival requirements.

2. Archive Project Requirement

A dedicated ChatGPT archive project must be created when:

A scope accumulates continuation fragments (e.g., original, cont a, cont b).

Memory reset forces multi-thread continuation.

A governance scope becomes cluttered with superseded chats.

A thread is reconciled and no longer active.

The archive project is mandatory once continuation fragmentation exists.

3. Naming Convention

The canonical name for the umbrella archive project is:

UMB — Central Archive (Historical Lineage)

Sub-project archives (if ever needed) must follow:

<PROJECT> — Archive (Historical Lineage)

Names must include “Archive” and “Historical Lineage”.

4. Archive Project Rules

Archive projects are:

Read-only.

Non-operational.

Non-decision-making.

Non-continuable.

Prohibited within archive projects:

New governance reasoning.

Scope expansion.

Revision drafting.

Policy modification.

Decision-making.

Archived chats may not be resumed.

If new reasoning is required, a new canonical chat must be opened in the active project.

5. Canonical Chat Enforcement

Within any active UMB project:

Only one canonical live chat per scope is permitted.

Superseded continuation fragments must be moved to archive.

No parallel live governance threads for the same scope.

Violation constitutes structural drift.

6. Relationship to Git Archive

ChatGPT archive projects do not replace Git archive.

Git archive remains the authoritative evidence layer:

_authoritative_program/chat_archive/

ChatGPT archive projects serve only UI-level separation.

Both layers must exist for full compliance.

7. Lifecycle Integration

Before moving a chat to archive:

RAW export must exist.

Continuity capsule must exist.

Reconciliation artifact must exist (if UMB-relevant).

After archival:

No further modifications permitted.

Status updated in Governance Change Log.

8. Enforcement

This standard is binding across all UMB scopes.

Deviations require:

Formal revision

Version increment

Governance Change Log entry

No implicit exceptions permitted.

9. Lock Declaration

This standard is declared LOCKED as v1.0.

It governs all future ChatGPT archive handling under UMB.