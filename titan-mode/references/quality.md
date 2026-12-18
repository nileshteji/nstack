# Shared coding checks

Use one checklist. Under Titan, open the matching instructions once and use them in place, including after a repair. The local shortcut uses the inline checks here. Never restart this checklist from its children. A standalone skill applies only the checks relevant to its own scope.

## Before writing

Apply the [Laziness Protocol](../../principle-laziness-protocol/SKILL.md) before the first edit. Use the same decision while writing and reviewing.

Identify the nearest [pattern](../../patterns/SKILL.md), [existing operation](../../reuse/SKILL.md) and [owner](../../ownership/SKILL.md). Trace side effects before using a broader API. If the behavior already exists, demonstrate it and stop. Prefer names and types that make the behavior visible. Avoid new narration, unneeded fallbacks, speculative abstractions, unrelated sorting or reformatting.

Before changing a shared contract, locate the definition, a real consumer and the tests that assert the old behavior. Read the assertions. If a search misses a known definition, check the root, exclusions and errors, then search by path or another method. An empty result alone cannot justify changing a contract. Distinguish a restriction at one entry point from a new rule for every caller.

## For each coherent change

Inspect the complete patch, including new and nested files. Apply [deslop](../../deslop/SKILL.md) to invented fallbacks and style drift, [no-comments](../../no-comments/SKILL.md) to redundant narration and [simplify](../../simplify/SKILL.md) to duplicate state or needless layers in the same pass. Retain required headers, directives and meaningful external constraints. Keep fixes within the authorized objective.

Use [diff hygiene](../../diff-hygiene/SKILL.md) to account for staged, unstaged, untracked and nested edits. Run project-owned formatting checks, lint, compilation and relevant tests as warranted. Do not rewrite untouched code or silently change a baseline to pass.

## At handoff

[Verify](../../verify/SKILL.md) the changed behavior and one unaffected path. [Review](../../review/SKILL.md) each acceptance condition against the actual diff, including explicit values and exceptions that differ from local defaults. A later edit invalidates any proof it can affect. Return findings to the [lead loop](loop.md). Apply [technical writing](../../technical-writing/SKILL.md) to authored docs and [unslop](../../unslop/SKILL.md) to summaries.
