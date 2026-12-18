# Perf issue

Pin the reported workload, user-facing metric and correctness floor. Capture a baseline using [benchmark checklist](../../benchmark-checklist/SKILL.md). Find the dominant measured cost before editing.

Change one bottleneck and repeat the same workload. Look for shifted work, cache effects, memory regressions and tail latency. Report variance and trade-offs. For sustained optimization use [hillclimb](hillclimb.md).
