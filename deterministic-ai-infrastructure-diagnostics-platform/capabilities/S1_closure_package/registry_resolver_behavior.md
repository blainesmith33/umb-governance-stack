# Registry Resolver Behavior Guidelines

Subsystem: S1 — Capability Registry & Resolution Engine  
Status: ACTIVE (v1.0 Draft)

## Purpose

Define mandatory resolver behavior ensuring deterministic, policy-compliant
capability resolution across platforms.

## Requirements

1. Resolver MUST:
   • Use capability_registry.json anchored to capability_registry.schema.json  
   • Enforce capability_contract_structure.md per entry  
   • Enforce resolver_normalization_contract.md  
   • Enforce registry_validation_constraints.md  
   • Respect platform_binding_rules.md  
   • Never rely on implicit environment state  
   • Produce identical outputs for identical deterministic envelope inputs

2. Resolver MUST NOT:
   • Perform implicit matching or fallback  
   • Auto-discover shell commands  
   • Execute unapproved or unstructured argv  
   • Override authoritative registry data with advisory data  

## Unknown / Future Formalization

• Multi-platform conflict resolution  
• Advisory layer interaction nuances  
• Error reporting format for failed normalization  

