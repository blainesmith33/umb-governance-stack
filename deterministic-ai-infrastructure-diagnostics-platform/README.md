# Deterministic AI Infrastructure Diagnostics Platform (DAIDP)

DAIDP is a local-first diagnostic and controlled-execution project. It is designed to collect system evidence, use a language model to help interpret that evidence, and constrain any proposed system changes to registered capabilities that pass policy checks and human approval.

DAIDP is a nested workstream in the [`umb-governance-stack`](../README.md) repository. It is distinct from the separate `deterministic_ai_operations_platform` (DAIOP) repository.

## Problem and intended use

System troubleshooting often mixes diagnostic observations, uncertain model suggestions, and commands that can change a machine. DAIDP's design separates those steps so a model can help explain findings without receiving unrestricted authority to execute shell commands. The intended operator is a person diagnosing and maintaining a local or remote computer.

The project records a local-first design using a local inference stack, with remote diagnostic collection and execution represented as controlled options. The exact currently working model invocation and remote workflow have not been re-established in this review.

## Design principles

The safety and governance documents specify these boundaries:

- Model output proposes registered capability identifiers; it does not create arbitrary executable commands.
- The capability registry and operating-system-specific resolvers define allowed actions.
- Unknown capabilities should be rejected before approval.
- Approval is explicit, scoped, and recorded. The approval prompt defaults to skipping an action.
- Policy and safety gates check risk, privilege, target, and other execution constraints.
- Runs should leave transcripts, events, metadata, and artifacts that support later review.
- Destructive actions, remote execution, and privileged operations receive additional controls.

These are design requirements. Their presence in specifications does not by itself prove that every path enforces them end to end.

## Architecture in the repository

| Area | Repository evidence | Intended role |
|---|---|---|
| Orchestration and diagnostics | [`agent.py`](agent.py), [`collect_diagnostics.py`](collect_diagnostics.py), [`analyze.py`](analyze.py) | Collect system observations and produce a model-assisted diagnostic analysis. |
| Capability catalog | [`capabilities/`](capabilities/), [`tools/validate_capabilities.py`](tools/validate_capabilities.py) | Define and validate named actions and operating-system-specific resolution. |
| Approval and policy | [`execution/approval.py`](execution/approval.py), [`execution/policy_gate.py`](execution/policy_gate.py), [`execution/safety.py`](execution/safety.py) | Collect operator decisions and apply execution restrictions. |
| Execution and records | [`execution/`](execution/), [`schemas/run_artifacts/`](schemas/run_artifacts/) | Execute approved steps and preserve run, event, approval, and transcript records. |
| Local inference | [`vendor/llama.cpp/`](vendor/llama.cpp/), [`PROJECT_CONTEXT.md`](PROJECT_CONTEXT.md) | Provide a vendored local inference runtime; the project context names a Mistral model, but current model invocation has not been verified. |
| Validation and benchmarks | [`validation_testbed/`](validation_testbed/), [`benchmarks/`](benchmarks/) | Describe test and reproducibility goals; current artifacts include scaffolding and protocol documents rather than a demonstrated benchmark suite. |

The project index describes a broader, draft subsystem sequence including replay, model identity, benchmarks, drift detection, and remote execution controls. That roadmap is not evidence that these subsystems are complete.

## Current implementation evidence

The repository contains Python entrypoints, capability definitions and resolvers, approval and policy code, run-artifact schemas, a vendored `llama.cpp` tree, and timestamped run records under [`data/runs/`](data/runs/). The current-state snapshot dated 2026-02-14 reports diagnostic capture, artifact/log generation, registry validation and resolution, policy-gated execution, and plan materialization. It also says the exact model invocation path requires re-verification and remote/cross-host execution needs re-validation. See [`CURRENT_STATE.txt`](CURRENT_STATE.txt).

The run records demonstrate that the project captured operational traces. They do not establish a current reproducible baseline, benchmark performance, safe behavior across all capability paths, or independent validation. The project snapshot identifies re-baselining and measured benchmarks as next steps.

## Development status and limitations

DAIDP is an implemented but incompletely re-baselined prototype with extensive safety and governance specifications. The available evidence supports real code and historical run artifacts; it does not support describing DAIDP as a completed, independently validated diagnostic platform.

Known gaps recorded in the repository include:

- The project has been inactive, and the next stated milestone is to reproduce a known-good local run.
- The local model invocation path needs verification.
- Remote and cross-platform execution require re-validation.
- Benchmark and reproducibility materials are not yet organized as a demonstrated test suite.
- A project-specific raw conversation archive was not found in the locations reviewed, so the design and implementation history cannot yet be reconstructed from primary conversation records.
- No test suite was run for this README review.

Safety rules in [`SAFETY_CONSTITUTION.md`](SAFETY_CONSTITUTION.md) are normative project requirements; capability flags, milestone files, and handoff labels are status records, not test results.

## Development and contribution context

The repository records a detailed problem definition and safety model in [`PROJECT_CONTEXT.md`](PROJECT_CONTEXT.md), [`SAFETY_CONSTITUTION.md`](SAFETY_CONSTITUTION.md), and [`governance/`](governance/). Those artifacts establish the documented design direction: local-first diagnosis, constrained capabilities, explicit human authorization, and auditable execution. Because a DAIDP-specific raw conversation export was not located, this README does not assign the origin of individual architectural decisions or code to Blaine or an AI tool. That contribution history remains to be established from primary records.

## Relationship to other work

DAIDP is one program inside the blAIne governance umbrella. It shares concerns with KGI and PEIS—evidence preservation, explicit authority, bounded execution, and reviewable records—but the repositories do not demonstrate an integrated runtime between them. Its diagnostic and execution focus is distinct from KGI's conversation-to-knowledge lifecycle and PEIS's engineering control core. THA is a relevant interpretive lens across the broader work; this repository does not demonstrate a separate THA enforcement engine.

## References

- [Project context](PROJECT_CONTEXT.md)
- [Current state snapshot](CURRENT_STATE.txt)
- [Safety constitution](SAFETY_CONSTITUTION.md)
- [Execution operations](EXECUTION_REMOTE_OPS.md)
- [Project index and subsystem sequence](PROJECT_INDEX_DAIDP_INDEX_D.md)
- [Capability safety policy](governance/capability_safety_policy.md)
- [Approval model](governance/approval_model.md)
- [Audit requirements](governance/audit_requirements.md)
- [Run artifact schemas](schemas/run_artifacts/README_RUN_ARTIFACT_SCHEMAS.md)
- [Validation testbed definition](validation_testbed/test_environment_definition.md)
- [Benchmarks and reproducibility documents](benchmarks/)
- [Historical run records](data/runs/)
