# Capability Contract Structure Specification

Subsystem: S1 — Capability Registry & Resolution Engine  
Status: ACTIVE (v1.0 Draft)

## Purpose

Define the required structural contract for each capability entry
within capability_registry.json.

This document constrains registry evolution beyond JSON schema shape.

## Mandatory Fields (Per Capability)

• capability_id (globally unique, immutable)
• version (monotonic)
• platform (explicit enum: linux | steamos | windows)
• argv (structured array, no shell text)
• description (human-readable)
• risk_level (non-destructive | privileged | destructive)
• approval_required (boolean)
• policy_binding (reference to approval_policy.json)

## Determinism Requirements

• capability_id must never be reused
• version increments require migration policy reference
• argv must be static — no templated expansion
• No environment variable interpolation
• No implicit path resolution

## Governance Constraints

• Any modification to a capability entry requires:
    - Registry re-hash
    - Activity log entry
    - Version file integrity update
• Removal of capability requires deprecation notice
• Renaming capability_id is forbidden

## Unknown

• Capability grouping taxonomy
• Multi-platform shared capability inheritance model

Remain UNKNOWN until formally resolved.

