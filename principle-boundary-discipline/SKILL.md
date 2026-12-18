---
name: principle-boundary-discipline
description: "Titan principle for boundary discipline. A change adds parsing, defensive validation or framework dependencies."
---

# Boundary discipline

Identify the trust boundary. Validate outside input once on entry, translate it to domain values and keep transport concerns out of ordinary decisions. Retain checks for genuinely unreliable sources. Trace failure back to the caller.
