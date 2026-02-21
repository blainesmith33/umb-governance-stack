UMB — IMPORTED ARTIFACT ROUTING & DISCREPANCY CONTROL SOP

Version: v1.0
Authority Level: Operational
Scope: UMB — Cross-Project Governance Framework

1. Purpose

This SOP governs how imported legacy chat content is evaluated, routed, and formally integrated into the UMB governance structure.

It prevents:

Role leakage

Cross-project contamination

Silent authority escalation

Structural drift

Misplaced artifact creation

2. Definitions
2.1 Imported Discrepancy

Any governance-relevant content discovered during chat migration that:

Does not belong to the current chat’s declared role

Belongs to another project

Implies undeclared authority

Introduces untracked commitments

Creates cross-project coupling

3. Routing Dispositions

Every extracted item must be assigned exactly one of the following:

3.1 RETAIN (In-Scope)

The content belongs to the current project and chat role.

Required Action:

Integrate into structured artifact

Declare authority level explicitly

Document in routing audit

3.2 REDIRECT (Cross-Role)

The content belongs to a different functional role within the same project.

Examples:

Hardware architecture inside GOV → ARC

Grant narrative drafting inside IMP → GRA

Required Action:

Create formal hand-off artifact

Log transfer reference

Maintain originating chat ID trace

3.3 ESCALATE (Cross-Project)

The content impacts another project under UMB.

Required Action:

Create cross-project interface record

Notify impacted project chat

Document interface in manifest

Prevent silent coupling

3.4 REJECT (Non-Governance)

The content is exploratory and carries no governance impact.

Required Action:

Document as Non-Authoritative

Do not migrate into structured artifact layer

4. Mandatory Routing Audit Section

Every processed hand-off must include:

SECTION — ROUTING AUDIT

For each extracted item:

Item Description:

Current Chat Role:

Correct Role:

Project Impact:

Disposition: Retain / Redirect / Escalate / Reject

Action Taken:

No implicit routing permitted.

5. Governance Boundary Enforcement

A chat operating under:

CHAT ROLE: GOV

May not:

Perform ARC-level system modeling

Perform IMP-level execution directives

Perform GRA-level proposal drafting

Perform PRS-level messaging refinement

If such content appears:

It must be flagged and routed under this SOP.

6. Discrepancy Detection Checklist

During migration audits, explicitly check for:

Role leakage

Authority leakage

Cross-project contamination

Undeclared lock elevation

Implicit grant commitments

Infrastructure discussion embedded in governance chat

Governance decisions buried inside implementation threads

Each detected issue must be routed.

7. Cross-Chat Handoff Mechanism

When Redirecting or Escalating:

A new chat must be created with:

CLASSIFICATION HEADER
Originating Chat ID
Transfer Type: Redirect / Escalate
Transferred Elements List
Authority Level: Informational (unless upgraded formally)

This prevents silent migration and preserves lineage.

8. Enforcement Rule

If imported content is integrated without routing classification:

The integration is considered procedurally invalid

Authority level cannot be elevated

Artifact must be reprocessed

No retroactive implicit corrections.

9. Relationship to Other Governance Layers

This SOP operates after:

Chat Continuity & Hand-Off SOP

Legacy Chat Migration Protocol

It governs integration, not preservation.

END OF SOP
UMB_IMPORTED_ARTIFACT_ROUTING_AND_DISCREPANCY_CONTROL_SOP_v1.0