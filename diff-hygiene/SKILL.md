---
name: diff-hygiene
description: "Use /diff-hygiene to locate unintended files, formatting churn and whitespace issues across a working tree or branch. Inspect first and fix only when authorized."
---

# Diff hygiene

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Establish requested baseline and initial user changes. For Git inspect status, staged and unstaged patches, untracked paths and nested repos. For a branch use the merge base with its real target. Inspect renames, modes, generated files, lockfiles and binary assets.
2. Compare normal and whitespace-insensitive diffs, using git diff --check for the relevant range and index. Inspect untracked files separately. Check indentation, line endings and final newlines. Whitespace can be meaningful in literals or indentation-sensitive formats.
3. Map each changed hunk to an acceptance criterion, required wiring or proof. Remove only your own separable, unrelated edits within authorized cleanup. Preserve user work and avoid file-wide formatting. Reinspect the final complete patch.
