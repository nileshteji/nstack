---
name: simplify
description: "Use /simplify to reduce needless implementation within the requested change while preserving contracts and observed behavior."
---

# Simplify

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Trace changed logic from the caller. Challenge each new class, wrapper, flag, conversion, fallback and dependency. Look for an existing abstraction, a redundant representation or a local operation with fewer moving parts.
2. Remove a layer only if it contributes no distinct invariant, lifecycle, dispatch, compatibility or test boundary. Avoid speculative generalization and unrelated cleanup.
3. Check the simplified result against original behavior and affected callers. In read-only review give precise deletions and risks without modifying files.
