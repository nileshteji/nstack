---
name: tdd
description: "Use /tdd when a regression or requested behavior has a cheap executable test path or the user explicitly requests test-first implementation."
---

# Tdd

For authorized edits, read the [work contract](../titan-mode/worker.md) and apply its shared coding checks once.

1. Follow the project's test conventions, applicable device exploration requirements and user scope. Pin the public outcome and one meaningful control. If setup is impossible, report the missing prerequisite.
2. Run the smallest focused failing case first. Check that the failure is the intended behavior difference and that setup works. If it already passes, investigate the premise.
3. When implementation is authorized, fix the cause minimally, repeat the same case and run adjacent checks. Refactor only after green and recheck. Report what failed before, what passed after and any remaining runtime gap.
