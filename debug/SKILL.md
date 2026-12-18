---
name: debug
description: "Use /debug to reproduce a failure and narrow competing causes. Stop at diagnosis unless a repair is requested."
---

# Debug

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Capture the triggering sequence, environment, expected outcome and observed failure. Check a nearby working case and [history](../why/SKILL.md) for a regression window.
2. Name two mechanisms consistent with the symptom. Choose the cheapest observation that separates them. Trace the first incorrect value or transition, changing one variable per attempt. Remove only temporary probes you created.
3. For a requested fix, change the responsible layer and rerun the same reproducer and a nearby control. For an inaccessible environment give the narrowest supported diagnosis, missing signal and remaining risk.
