---
name: no-comments
description: "Use /no-comments for comment hygiene in the requested change, including inline narration, stale code, suppressions and documented workarounds."
---

# No comments

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Inspect introduced and touched comments against repository instructions and history. Preserve required legal and project headers, documentation contracts, directives and non-obvious external constraints. Keep tooling suppressions unless separately verified safe to change.
2. Remove redundant narration, banners and dead commented code in scope. When a comment masks a workaround, identify the cause. Comment-only cleanup reports the code issue. A broader authorized repair can remove the workaround and verify the same behavior.
3. Check the resulting diff for altered directives, generated markers, meaningful documentation or accidental code changes. Read-only reviews return findings. Never mass-strip unrelated files.
