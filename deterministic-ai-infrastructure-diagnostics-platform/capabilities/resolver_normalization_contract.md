# Resolver Normalization Contract

Subsystem: S1 — Capability Registry & Resolution Engine  
Status: ACTIVE (v1.0 Draft)

## Purpose

Define deterministic normalization guarantees for capability resolution
across Linux, SteamOS, and Windows targets.

## Deterministic Invariants

Resolver MUST:

• Normalize platform identifiers to canonical enum values
• Reject unknown platform identifiers (no implicit fallback)
• Reject missing capability IDs
• Reject ambiguous matches
• Reject duplicate capability definitions
• Never rely on environment state not declared in registry
• Never auto-discover shell commands
• Use structured argv only
• Produce identical resolution output given identical:
    - registry file
    - schema version
    - registry hash
    - platform identifier

## Forbidden Behavior

• Case-insensitive silent matching
• Partial string matching
• OS auto-detection without explicit parameter
• Implicit default capability execution
• Environment-based path injection

## Unknown

• Cross-platform path normalization edge cases
• Windows PowerShell vs CMD execution policy harmonization

These remain UNKNOWN until formally resolved.

