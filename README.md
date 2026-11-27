# blAIne Governance Infrastructure

This repository is an umbrella for governance and infrastructure programs developed under the broader blAIne direction. It brings together program documentation, operational records, and selected software work. It is not one unified application, and the presence of a program folder or a completed-document flag does not by itself show that the overall program is deployed or independently validated.

## Purpose

The work explores how AI-assisted systems can support consequential technical and organizational work while keeping evidence visible, operations bounded, and human approval explicit. The user’s source records and program artifacts show recurring attention to traceability, deterministic controls where practical, scope boundaries, and correction when implementation diverges from intended behavior. Some of this direction is expressed through Blaine’s requirements; AI tools have also contributed substantial code, analysis, documentation, and troubleshooting.

## Programs and workstreams

The repository currently includes distinct workstreams, including:

- **AI Lab Infrastructure Program (ALIP):** a documented program for a proposed controlled AI research/infrastructure facility. Requirements, architecture, planning, risk, and facility materials are present. These documents do not establish that the facility has been completed or is operational.
- **Deterministic AI Infrastructure Diagnostics Platform (DAIDP):** diagnostics and governed operational tooling, with its project introduction at [`deterministic-ai-infrastructure-diagnostics-platform/README.md`](deterministic-ai-infrastructure-diagnostics-platform/README.md). The nested directory includes code, capability and approval contracts, safety/governance specifications, diagnostic records, and validation plans. Its extensive footprint is not proof of a complete, independently validated end-to-end product.
- **Other program and governance records:** financial-governance and media-integrity work, plus `_authoritative_program/` policies, records, and source conversation archives. Each has its own maturity and evidence; this umbrella README does not imply they are integrated.

The nested DAIDP work is distinct from the separate GitHub repository named **Deterministic AI Operations Platform (DAIOP)**. Similar names do not establish a shared implementation or architecture.

## Current status and evidence

This repository is a mixed program workspace. Its strongest evidence is program documentation, recorded constraints, code/configuration for selected workstreams, and historical activity. It should not be described as a single deployed platform. Before making claims about a particular program, consult that program’s status, architecture, validation, and operational records.

For DAIDP, start with `deterministic-ai-infrastructure-diagnostics-platform/README.md`, then inspect `deterministic-ai-infrastructure-diagnostics-platform/PROJECT_CONTEXT.md`, `SAFETY_CONSTITUTION.md`, `governance/`, `capabilities/`, `execution/`, `milestones/`, `validation_testbed/`, and `logs/`. Plans, draft test specifications, integrity sidecars, and run records are not interchangeable with a reproduced passing test suite. No tests were run as part of this documentation review.

For ALIP, begin at `ai-lab-infrastructure-program/ALIP_PROGRAM_STATUS.md`, `CURRENT_STATE.txt`, the phase architecture documents, and the validation and operations logs. Treat facility construction, funding, and operational milestones according to their associated evidence rather than the planned end state.

## Relationship to blAIne and adjacent projects

blAIne is the broader ecosystem direction; this repository holds a governance/infrastructure portfolio under that umbrella. This repository also preserves earlier governance and infrastructure work that informed the broader blAIne direction; that historical lineage does not make every current workstream archival. KGI, PEIS, CICS, shared RAG, and Engineering RAG are separate repositories and are not automatically dependencies of the programs here. No completed integration across these workstreams is asserted by this README.

## Development approach

Blaine’s contributions include identifying problems, setting program objectives, establishing authority and safety constraints, choosing priorities, reviewing proposed approaches, and correcting claims that exceed the evidence. AI tools have materially assisted with technical design, code and document production, and troubleshooting. The repository history and source archives should be used to attribute specific implementation work; this umbrella description does not claim that Blaine independently authored every subsystem or that AI assistance alone created the program direction.

## References

- [`_authoritative_program/`]( _authoritative_program/ )
- [`ai-lab-infrastructure-program/ALIP_PROGRAM_STATUS.md`](ai-lab-infrastructure-program/ALIP_PROGRAM_STATUS.md)
- [`deterministic-ai-infrastructure-diagnostics-platform/PROJECT_CONTEXT.md`](deterministic-ai-infrastructure-diagnostics-platform/PROJECT_CONTEXT.md)
- [`deterministic-ai-infrastructure-diagnostics-platform/SAFETY_CONSTITUTION.md`](deterministic-ai-infrastructure-diagnostics-platform/SAFETY_CONSTITUTION.md)
- [`deterministic-ai-infrastructure-diagnostics-platform/governance/`](deterministic-ai-infrastructure-diagnostics-platform/governance/)
