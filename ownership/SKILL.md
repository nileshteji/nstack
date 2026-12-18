---
name: ownership
description: "Use /ownership when a change touches shared data, persistence, state transitions, new gateways or competing sources of truth. Read-only."
---

# Ownership

1. Name the fact and its lifetime. Trace an initiating event to the write, including service, key or record, then trace reload through a different consumer. Search competing writes, restore, reset, migration and synchronization by key and aliases.
2. Distinguish authoritative data from a projection, transient screen state, cache, history or analytics. Compare partial and full operations for completion, notifications, side effects and synchronization.
3. Prefer an existing owner's narrow operation. Consider extending that API before adding a store. If the requested result already holds, return evidence and propose no edit.
4. Return fact, owner, readers, competing writers, invariant and allowed boundary with source pointers. Surface any unresolved conflict policy or unrelated migration separately.

When a decision depends on the latest event, identify which producers can change it. Trace a pending operation and an unrelated failure through both the displayed state and the operation it enables. Check that both use the same decision and that a newer authoritative result can replace it.
