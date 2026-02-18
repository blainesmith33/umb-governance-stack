# ALIP — S4: Hardware Architecture Trajectory

STATUS: AUTHORITATIVE  
SUBSYSTEM: S4  
SCOPE: Compute architecture evolution across phases  

---

## PURPOSE

S4 defines the architectural trajectory of compute infrastructure across Phase-1, Phase-2, and Phase-3.

Hardware must evolve toward the declared Phase-3 architecture.

Procurement must be:

• Phase-aligned  
• Facility-aligned  
• Grant-aligned  
• Governance-compatible  

Optics-driven acquisition is forbidden.

---

# 1. ARCHITECTURAL PRINCIPLE

Hardware decisions must satisfy:

“Does this move ALIP toward the declared Phase-3 end-state?”

If NO → acquisition invalid.

---

# 2. PHASE-1 HARDWARE PROFILE

Characteristics:

• Single-node baseline or minimal-node configuration
• High-memory GPU tier
• Deterministic validation capable
• Limited concurrency experimentation
• Stable power envelope

Prohibited:

• Multi-rack deployment
• Overprovisioned redundant clusters
• Hardware exceeding facility envelope

Purpose:

Validation and infrastructure proof.

---

# 3. PHASE-2 HARDWARE PROFILE

Characteristics:

• Multi-node research expansion
• Concurrent workload experimentation
• Structured storage tiers
• Network segmentation
• Scalable compute density

Prohibited:

• Architectural divergence from Phase-3 target
• Reactive hardware purchases
• Unsupported power draw increases

Purpose:

Controlled scaling with governance stability.

---

# 4. PHASE-3 HARDWARE PROFILE

Characteristics:

• Multi-rack configuration
• Structured rack-mounted systems
• Segmented compute tiers
• Dedicated infrastructure management node
• Storage redundancy
• Scalable network backbone

Phase-3 defines end-state density and structural layout.

Exact hardware SKUs are not defined here.

This subsystem governs architecture class, not model numbers.

---

# 5. GPU CLASS GUIDANCE

GPU tiers must prioritize:

• High VRAM capacity
• Stability under sustained load
• Vendor support lifecycle
• Deterministic reproducibility compatibility

Consumer gaming optics alone do not justify selection.

Enterprise alignment is preferred in later phases.

---

# 6. STORAGE TRAJECTORY

Storage must evolve:

Phase-1 → Structured drives  
Phase-2 → Tiered redundancy  
Phase-3 → Formalized storage architecture with defined roles  

Ad-hoc expansion is forbidden.

---

# 7. NODE ROLE SEGMENTATION

By Phase-3, infrastructure must distinguish:

• Research nodes  
• Infrastructure management nodes  
• Storage nodes  
• Validation nodes  

Role ambiguity increases risk.

---

# 8. GRANT ALIGNMENT RULE

Hardware expansion must:

• Align with declared grant strategy  
• Be financially justifiable  
• Match facility envelope  

Unfunded speculative scaling is discouraged.

---

# 9. REVISION CONTROL

S4 may evolve only if:

• Phase-3 architecture changes formally  
• Facility constraints change  
• Grant constraints materially change  

Informal drift is prohibited.

---

END OF S4
