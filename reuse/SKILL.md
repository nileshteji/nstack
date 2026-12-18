---
name: reuse
description: "Use /reuse to locate existing operations, components and contracts before creating a helper, class or dependency. Read-only when called alone."
---

# Reuse

1. Search by domain verb, data type, component behavior and underlying key. Trace how nearby production callers use candidates, including hidden defaults and side effects.
2. Choose among direct reuse, a narrow extension of the owner, local code or a new abstraction. Reject a candidate whose lifecycle, ownership, accessibility, error semantics or dependencies conflict with the task.
3. Return the chosen symbol and caller, why it fits and any concrete gap. A coincidentally similar shape alone is weak evidence for extracting a shared abstraction.
