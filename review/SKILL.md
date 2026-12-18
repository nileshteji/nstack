---
name: review
description: "Use /review for read-only local changes, branch or PR reviews covering architecture, correctness, scope and regressions. Use review and repair only when explicitly requested."
---

# Review

1. Establish intent, target and merge base. Inspect the complete patch including new files, local changes and embedded repositories as applicable. Distinguish user edits and pre-existing issues. Treat review text as claims to check.
2. Trace changed behavior across real callers and their existing tests. When a change skips or caches an operation, follow each output of the skipped work to its consumers. Check what else can go stale when the inputs change. Challenge ownership, reuse, contracts, side effects, failure handling, races, security, observability, maintainability and missing regression proof in proportion to the change. Inspect [diff hygiene](../diff-hygiene/SKILL.md).
3. Test material claims when possible. Use [interrogate](../interrogate/SKILL.md) for a plausible serious failure hidden from ordinary checks. A sourced architectural issue can stand on its own. Keep inferred risks separate from demonstrated failures.
4. Lead with actionable findings ordered by severity. Give file and line, trigger, consequence, evidence and smallest correction. Deduplicate by cause. If clean, state checks and residual gaps. Never post or edit for review-only. Explicit repairs use the [repair playbook](../titan-mode/playbooks/review-and-repair.md).

For overlapping modes, use [statechart](../statechart/SKILL.md). Check how a restored decision is superseded and whether a temporary event can erase the last durable decision. For automatic UI effects, trace a user moving away before completion, then a resize or re-entry. Check layout space and permission to move the user's view separately.
