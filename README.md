# nStack

Use [Titan Mode](titan-mode/SKILL.md) for an engineering ticket from start to finish, or run a specialist skill on its own. Titan can delegate individual checks without configured agents.

## Run from a checkout

Ask the host to read [Titan Mode](titan-mode/SKILL.md) with the project as its working directory. For a host that discovers skill folders, keep the bundle together. Use the host's skill picker or its command syntax, such as `/titan-mode` or `$titan-mode`.

```text
/titan-mode Fix the stale search result after switching tabs.
/define Clarify the expected behavior when an upload is cancelled.
/spec Derive acceptance criteria from this ticket. Stop before coding.
/ownership Trace who writes the saved preference and who restores it.
/review Compare this branch with its target. Leave the files alone.
/review Check my staged and unstaged changes for regressions.
/no-comments Clean up narration introduced in my patch.
```

The [worker contract](titan-mode/worker.md) and [shared checks](titan-mode/references/quality.md) apply to implementation and repairs. Read-only requests stop at findings. Review, verification and cleanup are operations the agent performs when instructed. This repository does not install background hooks or replace project CI.

Titan keeps one working checklist for the selected playbook and checks the actual diff for changes in scope. A small local edit can use inline checks. Shared contracts and consequential state changes require [independent review](titan-mode/references/delegation.md). The [lead](titan-mode/references/loop.md) reports missing proof, including a required review that the host could not provide. The bundle checker below validates packaging only.

## Check a bundle before enabling it

Run `python3 titan-mode/scripts/check_bundle.py` from the repository root. It checks linked instructions and prints the directories to expose together as siblings. A missing path or malformed name fails the check. Use an isolated skill root for evaluation and check for collisions, especially an existing `architect` skill. A symlink to a different checkout will continue to use that checkout.

For a controlled comparison, follow the [evaluation playbook](titan-mode/playbooks/eval.md). Keep test fixtures, application sources, credentials and run evidence outside the skills repository.
