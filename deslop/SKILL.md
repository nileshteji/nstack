---
name: deslop
description: "Use /deslop to clean generated code in a scoped diff and prevent unnecessary defensive logic or local style drift."
---

# Deslop

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Compare the patch to trusted nearby paths and the actual merge base. Inspect blanket exceptions, casts that hide type errors, invented fallbacks, nested branches, one-use wrappers, unrelated logging, speculative flags and disabled checks.
2. For each candidate name the input and invariant. Keep validation at external boundaries and necessary recovery. Remove invented scaffolding only after showing the original contract still holds. Defer behavior changes outside the request.
3. Limit cleanup to introduced code. Recheck the affected path and report actual changes. Let [no-comments](../no-comments/SKILL.md) handle commentary and [unslop](../unslop/SKILL.md) handle prose.
