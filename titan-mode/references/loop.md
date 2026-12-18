# Evidence and completion

Use the checklist from [Titan Mode](../SKILL.md). For each required outcome keep the owner, check, checked state, result and supporting observation. For a non-applicable step record why. An unread required instruction, a planned test or a worker's assurance leaves the item open. Keep this in session unless a handoff or long run warrants [a decision log](../../show-me-your-work/SKILL.md).

1. Inspect the current result. Stop early when the requested behavior already holds. For read-only tasks return findings and stop. For edits compare the complete diff to the original brief and re-evaluate the triggers. Add any newly exposed checks before accepting the work.
2. Classify a failure against the original base. Check for an invalid measurement or missing environment before assigning blame. Route intent gaps to specification, competing writers to ownership, regressions to diagnosis and unrelated edits to cleanup.
3. Make the smallest justified repair. Keep an experiment only when evidence supports it. Undo only changes you can attribute to your experiment and safely separate. Verify affected paths and re-inspect the final diff.
4. Recheck the scope of prior evidence. Wording-only edits need the relevant text and diff checks. A local repair needs its reproducer and nearby control. Redesign, new behavior or changed ownership requires renewed impact analysis and [fresh review](delegation.md). Reuse still-valid observations. Repeat only for a failed check, changed risk or missing evidence you can obtain.
5. If two attempts fail on the same assumption, test that assumption before another edit. Change strategy when the result no longer distinguishes hypotheses. Stop with the concrete blocker when no authorized action can produce new evidence or the agreed budget is exhausted. Never weaken the finish condition.

Before closing, the lead inspects the actual results for the final state. A compile proves compilation only. For repeated corrections use [correct](../../correct/SKILL.md) to propose enforceable changes at the owner, type, repository lint, CI or test level. Leave tooling and policy changes outside the task untouched.

**Verified** requires evidence for every applicable item on the delivered state. **Partial** names open checks, failures and risk. **Blocked** names the decision or dependency preventing progress. A clean review alone cannot upgrade missing verification. Report the outcome, relevant checks, gaps and consequential choices concisely. A saved or published change requires separate authority.
