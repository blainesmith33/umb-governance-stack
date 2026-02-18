# Registry Validation Constraints

Subsystem: S1 — Capability Registry & Resolution Engine  
Status: ACTIVE (v1.0 Draft)

## Purpose

Define mandatory checks for validating the integrity and compliance
of the capability registry prior to any resolver evaluation.

## Validation Rules

1. Schema Validation  
   • capability_registry.json must pass capability_registry.schema.json

2. Contract Validation  
   • Each capability entry must conform to capability_contract_structure.md  
   • argv field must be structured array, no shell text  
   • platform field must match allowed enums

3. Hash & Version Checks  
   • Registry hash must match capability_registry.schema.json.sha256  
   • Version file integrity must be verified prior to resolution

4. Governance Enforcement  
   • Any schema or registry modification triggers:
       - Registry re-hash
       - Version file update
       - Activity log entry

## Unknown / Future Formalization

• Automated cross-platform resolution tests  
• Integration with advisory layer (S8) for non-authoritative checks

