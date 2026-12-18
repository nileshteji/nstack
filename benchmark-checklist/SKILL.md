---
name: benchmark-checklist
description: "Use /benchmark-checklist when measuring a speedup, throughput change, resource use or performance regression."
---

# Benchmark checklist

1. Specify a real workload, metric, unit, direction, budget and correctness control. Pin hardware, configuration, input, warm-up, versions and background load. Confirm the workload actually exercises the code.
2. Interleave repeated baseline and candidate runs under comparable conditions. Report sample count, distribution, variation, outliers and observed trade-offs. Check for caching, skipped work or moved costs.
3. Call small changes inconclusive when noise or setup dominates. Provide the reproducible invocation and avoid generalizing outside the workload.
