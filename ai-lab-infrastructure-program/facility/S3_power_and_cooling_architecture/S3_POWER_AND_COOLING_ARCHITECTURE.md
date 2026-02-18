# ALIP — S3: Power & Cooling Architecture

STATUS: AUTHORITATIVE  
SUBSYSTEM: S3  
SCOPE: Electrical and thermal envelope governance  

---

## PURPOSE

S3 defines the power delivery and thermal management architecture that governs infrastructure scaling.

Compute growth is constrained by:

• Electrical envelope  
• Thermal envelope  
• Headroom discipline  
• Sustained-load validation  

Power and cooling must scale ahead of compute.

---

# 1. ELECTRICAL ARCHITECTURE MODEL

Infrastructure must follow:

• Dedicated circuit allocation
• Load-balanced breaker distribution
• Documented circuit mapping
• Surge protection
• UPS strategy (if applicable)

No shared household-style distribution.

---

# 2. HEADROOM REQUIREMENTS

At all times:

Minimum continuous headroom:

• Phase-1 ≥ 20%
• Phase-2 ≥ 25%
• Phase-3 ≥ 30%

Headroom is calculated against sustained peak load.

Violation = scaling halt.

---

# 3. LOAD VALIDATION PROTOCOL

Before adding hardware:

• Measure sustained load at ≥ 80% stress
• Validate breaker stability
• Log voltage fluctuation
• Confirm thermal stability

Load validation must be documented.

Reactive scaling is forbidden.

---

# 4. UPS AND POWER CONTINUITY

Power continuity strategy must define:

• UPS presence (if any)
• Runtime duration targets
• Graceful shutdown procedures
• Surge isolation model

Full redundancy is optional.

Uncontrolled abrupt shutdown risk must be minimized.

---

# 5. COOLING ARCHITECTURE MODEL

Cooling must include:

• Structured airflow planning
• Intake/exhaust separation
• Environmental monitoring sensors
• Defined thermal ceiling

Passive-only cooling beyond baseline loads is prohibited.

---

# 6. THERMAL LIMITS

Thermal targets:

• Sustained load temperature within safe GPU/CPU envelope
• No thermal throttling during validation runs
• Stable temperature under 24-hour load test

Thermal ceiling target: TBD  
Monitoring solution: TBD  

---

# 7. HOTSPOT MITIGATION

Hotspots must be addressed via:

• Airflow redesign
• Cooling augmentation
• Load redistribution

Adding hardware to compensate for thermal inefficiency is forbidden.

---

# 8. FAILURE CONTAINMENT

Power and cooling failures must trigger:

• Automatic shutdown protocols
• Hardware protection logic
• Incident logging
• Risk register update

Silent thermal drift is unacceptable.

---

# 9. ARCHITECTURAL ALIGNMENT RULE

Every hardware addition must answer:

“Is power capacity validated?”
“Is cooling validated?”
“Is headroom preserved?”

If any answer is NO → scaling prohibited.

---

END OF S3
