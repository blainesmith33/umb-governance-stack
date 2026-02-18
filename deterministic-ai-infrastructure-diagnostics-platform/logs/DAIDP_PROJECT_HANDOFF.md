UNIVERSAL OPERATING CONTRACT & HAND-OFF — PROJECT INSTANCE

PROJECT: Deterministic AI Infrastructure Diagnostics Platform (DAIDP)
STATUS: CONTINUATION CHECKPOINT — NOT COMPLETION
DATE: 2026-02-14

--------------------------------------------------
PROJECT CHARTER (VERBATIM)

Purpose

To design and build a deterministic, safety-bounded AI infrastructure diagnostics
platform capable of analyzing real computing systems, generating
evidence-backed remediation proposals, and executing only explicitly
authorized actions with full forensic auditability.

Core Objectives

• Deterministic diagnostic reasoning over heterogeneous computing systems  
• Explicit human authorization for any state-changing action  
• Closed-world capability execution (no arbitrary command emission)  
• Full transcript, evidence snapshot, and audit artifact generation  
• Local-first AI inference with offline capability  
• Cross-platform diagnostics (Linux, SteamOS, Windows initially)  

Non-Negotiable Principles

Determinism over convenience  
Evidence over assumption  
Safety enforced architecturally, not by prompt discipline  
Human authority over AI execution  
Auditability as a first-class system property  

This system is:

NOT a chatbot  
NOT autonomous repair software  
NOT unsupervised infrastructure automation  
NOT cloud-dependent AI  

It is an AI infrastructure engineering diagnostic system.

--------------------------------------------------
MISSION STATEMENT (VERBATIM)

To create AI-powered systems that operate, adapt, and improve complex
real-world infrastructure under strict human approval and oversight.

--------------------------------------------------
GOVERNANCE STATUS

Governance Artifacts: IN PROGRESS

Immutable Decisions (Current):

• Execution gated through capability allowlisting  
• Explicit human approval required for any non-informational action  
• Deterministic execution layer separate from reasoning layer  
• Local-first inference preferred whenever feasible  
• External drive used as canonical project documentation repository  

Forbidden Changes:

• Direct LLM shell command execution  
• Autonomous destructive actions  
• Removal of audit logging requirements  
• Cloud dependency as a mandatory requirement  

--------------------------------------------------
AUTHORITY BOUNDARIES

This chat MAY:

• Generate documentation and governance artifacts  
• Assist funding positioning and hardware justification  
• Interpret repository structure when explicitly provided  
• Produce runnable commands when implementation requested  

This chat MAY NOT:

• Assume repository contents without tree snapshot  
• Modify implementation without explicit instruction  
• Declare project completion  
• Replace human approval authority  

If unclear → STOP.

--------------------------------------------------
REPOSITORY STATE (CURRENT KNOWN)

Development Workspace:

/home/deck/ai-computer-diagnostician/

Contains:

• Active diagnostician implementation (ai-agent/)  
• Multiple related AI infrastructure projects  
• Local LLM inference environment  
• Experimental tooling  

Grant / Project Documentation Root:

/run/media/deck/.../deterministic-ai-infrastructure-diagnostics-platform/

Contains:

• Funding positioning material  
• Hardware constraint documentation structure  
• Governance artifacts  
• Benchmarks and validation plans  
• Risk register  
• Project documentation  

This separation is intentional.

--------------------------------------------------
CURRENT AUTHORITATIVE STATE

Implementation exists but inactive for several months.

Existing components include:

• Capability registry and approval policy framework  
• Deterministic execution gating modules  
• Diagnostic collection tooling  
• Planning and execution plan framework  
• Local LLM integration (llama.cpp vendor stack)  
• Run artifact logging with transcripts and metadata  

Primary current constraint:

Development hardware limited to Steam Deck-class environment.

Funding positioning:

Research infrastructure acquisition to enable:

• Scalable diagnostics validation  
• Cross-platform benchmarking  
• Local AI inference reliability  
• Formal validation testbed development  

--------------------------------------------------
IMMEDIATE CONTINUATION ANCHOR

Populate:

hardware_validation/current_constraints/system_profile/

with empirical hardware constraint evidence:

• CPU/GPU utilization benchmarks  
• Memory pressure measurements  
• Thermal and throttling behavior  
• Storage I/O characteristics  
• Local inference performance limits  

Purpose:

Support funding justification and technical credibility.

--------------------------------------------------
KNOWN RISKS

• Hardware limitations slowing development  
• Multi-project workspace complexity  
• Documentation lag vs implementation  
• Funding dependency for scaling validation  

Risk details tracked in:

risk_register/

--------------------------------------------------
CONTINUATION RULE

Hand-off = continuation checkpoint only.

Never assume completion.

Default assumption:

WORK CONTINUES.

--------------------------------------------------
END HAND-OFF
