---
name: how
description: "Use /how to explain an existing subsystem, runtime path or dependency with source locations. Read-only. Use /why for historical intent."
---

# How

1. Start at a real entry point or call site. Follow dispatch, state transitions, persistence and the observation that reaches a consumer. Include callbacks and generated wiring where relevant.
2. Trace a representative successful path and the first meaningful alternate path. Identify who decides, who stores and who renders.
3. Explain the flow with symbol locations. Distinguish executed behavior, observed source and unresolved runtime dispatch. Stop before suggesting a rewrite unless asked.
