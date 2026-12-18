---
name: blast-radius
description: "Use /blast-radius for downstream impact of a diff, public symbol, schema, callback or shared state change. Analyze only, with non-mutating proof where available."
---

# Blast radius

1. Pin base and candidate. Compare affected contracts and reverse dependencies on both sides. Distinguish production callers from tests and previews. Look beyond direct references to serialization, defaults, events, generated registrations, flags, reentry and other clients.
2. Identify the assumption that makes the highest-impact change safe. Try a real invocation, fixture, behavior check or trace that would disprove it, with one unaffected control. Do not infer completeness from grep.
3. Return each credible affected consumer, trigger, consequence, evidence and relevant check. Label static inference, runtime observations and unknown dispatch. Recommend the smallest boundary or migration that contains the risk.
