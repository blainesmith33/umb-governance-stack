# Platform Binding Rules

Subsystem: S1 — Capability Registry & Resolution Engine  
Status: UNKNOWN (Not Yet Formalized)

## Purpose

Define rules to bind capabilities deterministically to supported platforms
and enforce cross-platform invariants.

## Known Requirements

• Platform must be explicitly declared per capability  
• Linux, SteamOS, Windows supported  
• Resolver normalization contract must be enforced  
• No implicit OS detection or environment reliance  
• Structured argv must be valid for target platform

## Unknown / To Formalize

• Windows PowerShell vs CMD differences  
• SteamOS minor version handling  
• Capability inheritance across platforms  
• Conflict resolution for multi-platform overrides

No modification allowed until formal rules are defined.

