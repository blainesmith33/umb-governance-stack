ALIP ↔ DAIDP — Cross-Project Governance Bridge

Status: AUTHORITATIVE (ALIP-side mirror)
Timestamp: 2026-02-15
Scope: Governance-bound + artifact-aware linkage between ALIP (host infrastructure) and DAIDP (hosted execution system).
Repository coupling: FORBIDDEN.

1) Definitions

ALIP (AI Lab & Infrastructure Program)
- Long-term physical host environment for DAIDP execution at Phase-3 scale.
- Own governance scope; may host other systems in the future.

DAIDP (Deterministic AI Infrastructure & Diagnostic Platform)
- Controlled execution system deployed within ALIP.
- Can exist without ALIP (baseline), but Phase-3 DAIDP requires ALIP.

2) Dependency Direction (Asymmetric)

ALIP → does NOT depend on DAIDP.
DAIDP → depends on ALIP for:
- Phase-3 scale compute
- Validation environment
- Funding narrative credibility
- Thermal/electrical stability proof

No dependency loops permitted.

3) Coupling Depth (Allowed)

Governance-bound: REQUIRED
Artifact-aware: ALLOWED (lightweight)
Repository-coupled: FORBIDDEN

Interpretation:
- Shared invariants must remain aligned across both programs.
- Artifacts may be exchanged for validation/proof purposes only.
- Neither repository may import, vendor, or hard-depend on the other’s source tree.

4) Shared Governance Primitives (Must Align)

The following invariants are jointly enforced by intent and must not diverge without explicit amendment in BOTH projects:
- Deterministic execution discipline (explicit inputs; reproducibility focus)
- Human approval gating for destructive/privileged actions
- Audit integrity (cryptographically bound audit artifacts)
- Reproducibility / replay posture (evidence-first; no silent mutation)
- Phase-gated scaling (Phase-1 baseline to Phase-3 target)

If either project updates these primitives, the other project must receive a mirrored bridge update.

5) Artifact Interaction Boundaries

Allowed cross-project artifacts (examples):
- Validation results
- Phase transition proofs
- Benchmark outputs
- Infrastructure stability evidence (power/thermal/network baselines)

Forbidden:
- Cross-repository code imports
- Shared source trees
- Runtime dependency on the other repository’s internal modules
- Any mechanism that makes one repo’s build/test/run depend on the other repo’s source checkout

6) Authority Boundaries

ALIP retains authority over:
- Infrastructure scaling decisions
- Facility envelope definition (power/cooling/space)
- Operational constraints and compliance posture
- Phase transition readiness for host infrastructure

DAIDP retains authority over:
- Execution logic and capability framework
- Determinism envelope definition for DAIDP runs
- Run artifact schemas and validation rules
- Human approval gate semantics for DAIDP actions

Neither charter overrides the other.
This bridge defines relationship boundaries only.

7) Mirroring and Divergence Handling

This document must exist in BOTH repositories at the canonical path:
- ALIP: governance/cross_project_bridge_ALIP_DAIDP.md
- DAIDP: governance/cross_project_bridge_ALIP_DAIDP.md

Copies are independently hash-bound in each repository.
They must remain semantically identical.

If divergence occurs:
- Treat as a governance event.
- Record in each project’s changelog / activity log.
- Resolve by explicit amendment and re-mirroring.
