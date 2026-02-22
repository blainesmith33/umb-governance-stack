GOVERNANCE ARTIFACT REGISTRY — UMB
Version: v1.0
Date: 2026-02-22
Authority Level: Operational (Registry)
Status: Active

Purpose:
Provide a single authoritative index of ACTIVE governance artifacts (templates, SOPs, standards, index documents, mission/lock records, and key governance architectures).
This registry prevents “sprawl confusion” while preserving correct per-scope archival dispersion under chat_archive/.

Rules:
1) This registry indexes ACTIVE artifacts only.
2) Superseded artifacts MUST be moved under: _authoritative_program/governance/_superseded/<class>/
3) Every entry must include: Path, Version, Authority Level, Status.
4) If an artifact is referenced by a handoff or standard, it MUST appear here (active) or in the superseded archive (historical).
5) Updates to this registry require commit message prefix: "Registry:".

----------------------------------------------------------------------
SECTION A — Templates (Active)
----------------------------------------------------------------------

A1) Universal Project Hand-Off Template (Canonical)
Path: _authoritative_program/templates/TEMPLATE_UNIVERSAL_PROJECT_HANDOFF.md
Version: (see file header)
Authority Level: Operational (Canonical Template)
Status: Active

----------------------------------------------------------------------
SECTION B — SOPs (Active)
----------------------------------------------------------------------

B1) Chat Continuity & Hand-Off SOP
Path: _authoritative_program/governance/standards/UMB_CHAT_CONTINUITY_AND_HANDOFF_SOP_v1.3.1.md
Version: v1.3.1
Authority Level: Operational / Standard
Status: Active

Superseded:
- _authoritative_program/governance/_superseded/sops/UMB_CHAT_CONTINUITY_AND_HANDOFF_SOP_v1.0.md

----------------------------------------------------------------------
SECTION C — Standards (Active)
----------------------------------------------------------------------

C1) Chat UI Continuation & Renaming Standard
Path: _authoritative_program/governance/standards/UMB_CHAT_UI_CONTINUATION_AND_RENAMING_STANDARD_v1.0.md
Version: v1.0
Authority Level: Authoritative
Status: Locked

----------------------------------------------------------------------
SECTION D — Index Documents (Active)
----------------------------------------------------------------------

D1) Governance Layer Index
Path: _authoritative_program/governance/index/UMB_GOVERNANCE_LAYER_INDEX_v1.0.md
Version: v1.0
Authority Level: Operational (Index)
Status: Active

----------------------------------------------------------------------
SECTION E — Mission / Lock Records (Active)
----------------------------------------------------------------------

E1) Mission Lock Record — Grant Strategy & Lab Formation
Path: (fill exact path)
Version: v1.0
Authority Level: Authoritative
Status: Locked

----------------------------------------------------------------------
SECTION F — Registers (Active)
----------------------------------------------------------------------

F1) (Add active registers here: risk registers, decision registers, etc.)
Path:
Version:
Authority Level:
Status:

----------------------------------------------------------------------
SECTION G — Governance Architectures (Active)
----------------------------------------------------------------------

G1) Grant Strategy & Lab Formation — Architecture
Path: (pending instantiation as file)
Version: v1.0 (draft)
Authority Level: Intended Authoritative
Status: Draft-only (chat-derived; not yet committed)

----------------------------------------------------------------------
SECTION H — Supersession Archive (Reference)
----------------------------------------------------------------------

Superseded artifacts reside under:
_authoritative_program/governance/_superseded/
  - templates/
  - sops/
  - standards/

END OF REGISTRY
