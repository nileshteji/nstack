---
name: maintain-verification-skill
description: "Use /maintain-verification-skill to reconcile an existing project verification workflow with new entry points, behavior, or test infrastructure."
---

# Maintain verification skill

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Locate the project skill and last verified revision. Compare changed public behavior, routes, fixtures and tool commands with the existing feature map. Distinguish a stale check from a real regression.
2. Replay affected paths on the real surface when available, including an unaffected control. Preserve the intended assertion. Do not relax it to accommodate a new bug.
3. Apply requested maintenance only for supported changes, report old and new evidence, and mark blocked steps as unverified. Never mark a whole feature verified from one path.
