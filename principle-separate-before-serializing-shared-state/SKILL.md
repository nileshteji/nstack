---
name: principle-separate-before-serializing-shared-state
description: "Titan principle for separate before serializing shared state. Two actors can update the same resource."
---

# Separate before serializing shared state

Assign disjoint outputs or a single integration owner first. If ordering is required, define the invariant and atomic boundary. Exercise conflicting updates in opposite orders and check cancellation releases ownership.
