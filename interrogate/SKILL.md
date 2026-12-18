---
name: interrogate
description: "Use /interrogate for adversarial review of a consequential design or patch requiring reproducible failure evidence. Never apply fixes as part of the investigation."
---

# Interrogate

1. Recover intent independently from the original request and diff. Form concrete attempts to break it, including stale state, invalid input, concurrency, compatibility or hidden consumers. Use fresh independent reviewers when available and permitted, with isolated scratch areas.
2. Require the failing command or trace, inputs, expected outcome and observed result for each claim. Recheck against the candidate and baseline. Reject failures caused by setup, unrelated prior defects and unsupported speculation.
3. Report only reproduced violations, deduplicated by cause. State coverage, missing tools and whether review was independent. No verified findings is valid. Route structural concerns to ordinary review separately.
