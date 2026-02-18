# Cross-Version Resolver Tests Draft

Subsystem: S1 — Capability Registry & Resolution Engine  
Status: DRAFT / WORK IN PROGRESS

## Purpose

Define initial set of tests to validate resolver behavior across future schema versions
and platform targets, ensuring deterministic outputs and policy compliance.

## Known Requirements

• Must use capability_registry.version.json as source of truth  
• Must enforce resolver_normalization_contract.md  
• Must verify platform_binding_rules.md compliance  
• Must check that identical deterministic envelope inputs produce identical outputs

## To Define

• Specific test cases for version upgrades  
• Multi-platform execution validation  
• Advisory layer non-authoritative overrides detection  
• Edge cases for deprecated or new schema fields  

