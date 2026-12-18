---
name: principle-make-operations-idempotent
description: "Titan principle for make operations idempotent. A side effect can repeat after retry, reentry or restart."
---

# Make operations idempotent

Choose a stable operation identity and the layer that can enforce uniqueness. Check duplicate delivery, late responses and restart between effect and acknowledgement. Confirm legitimate subsequent operations still run.
