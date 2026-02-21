# UMB — AI CONTROL STACK STANDARD
Version: v1.0  
Authority Level: Authoritative  
Status: Locked  
Scope: UMB — Cross-Project Governance Framework  
Effective Date: 2026-02-21  

---

## 1) Purpose

Define the mandatory control stack that governs all AI-assisted work performed under UMB, ensuring:

- reviewer-defensible governance maturity,
- deterministic traceability,
- authority separation (authoritative vs advisory),
- and prevention of silent drift.

This standard is binding across all UMB projects, chats, and artifacts.

---

## 2) Control Stack Layers (Mandatory)

### Layer 0 — Evidence Preservation (Immutable)
Requirements:
- All continuity-critical chats must be exported to RAW transcript files.
- RAW files are immutable evidence and must not be edited after export.

Canonical location:
- `_authoritative_program/chat_archive/`

### Layer 1 — Classification & Routing (Deterministic)
Requirements:
- Every exported chat must be classified into Outcome A/B/C as defined in the chat lifecycle control flow.
- Routing must prevent scope mixing.

Canonical reference:
- `_authoritative_program/governance/index/UMB_CHAT_LIFECYCLE_CONTROL_FLOW_v1.0.md`

### Layer 2 — Reconciliation (No Silent Integration)
Requirements:
- For Outcome A (UMB-relevant), reconciliation is mandatory.
- Reconciliation must explicitly adopt/merge/reject extracted items.
- No implicit adoption permitted.

### Layer 3 — Continuity Capsules (Minimal, Executable)
Requirements:
- Preserved chats must have a minimal continuity capsule (handoff).
- Capsule must reference RAW evidence path(s).
- Capsule is used to start new canonical continuation chats.

### Layer 4 — Authority Separation (Authoritative vs Advisory)
Requirements:
- Advisory outputs are never decision-making inputs unless explicitly adopted via reconciliation and logged.
- Authoritative standards/SOPs/locked artifacts dominate conflicts.

### Layer 5 — UI Hygiene (Archive Project Enforcement)
Requirements:
- Once continuation fragmentation exists, a dedicated ChatGPT archive project is mandatory.
- Archived chats are read-only and never resumed.

Canonical standard:
- `_authoritative_program/governance/standards/UMB_ARCHIVE_PROJECT_STANDARD_v1.0.md`

### Layer 6 — Versioning & Change Logging
Requirements:
- All governance modifications require:
  - explicit versioning,
  - commit history,
  - and entry in the Governance Change Log.

Canonical register:
- `_authoritative_program/governance/registers/UMB_GOVERNANCE_CHANGE_LOG_v1.0.md`

---

## 3) Prohibited Behaviors (Hard Fail)

- Silent authority elevation (“treating advisory as authoritative”).
- Making decisions without evidence references.
- Editing RAW transcripts after export.
- Running parallel canonical chats for the same scope inside an active project.
- Using empty/placeholder governance artifacts as if valid.

---

## 4) Enforcement

Violations require remediation:

- create/repair missing evidence artifacts,
- regenerate continuity and reconciliation,
- log remediation in the Governance Change Log,
- commit + push.

This standard is LOCKED as v1.0. Revisions require formal protocol and version increment.

---

END OF STANDARD