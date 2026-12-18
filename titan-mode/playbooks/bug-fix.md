# Bug fix

Save the original reproducer or observable symptom. Use [debug](../../debug/SKILL.md) and inspect the last working behavior. Separate a producer error from stale state or wrong rendering. When useful obtain a failing [test](../../tdd/SKILL.md) before changing code.

Repair at the first wrong transition. Repeat the exact starting state and action plus a neighboring case that was already correct. Report residual uncertainty if the environment cannot recreate the issue. Do not label a speculative fix verified.
