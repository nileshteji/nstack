---
name: statechart
description: "Use /statechart when interaction order, timers, retries or lifecycle changes can produce invalid combinations. Produce a behavioral model without application edits."
---

# Statechart

1. Derive states from the real source of truth. Separate durable facts from transient presentation and one-shot effects. Name the event that starts each timer and which event cancels, supersedes or resumes it.
2. Record source state, event, guard, destination, effect, owner and invalidation. Include stale and duplicate delivery, interruption, restoration, success and error where applicable. Prefer a transition table or Mermaid state diagram to a list of booleans.
3. For delayed presentation, trace fresh, restored and programmatic entry to the same result. Identify the actual completion signal, including slow or failed dependencies. If work depends on a lazily rendered item, explain how it progresses when that item is offscreen or recycled.
4. Walk the shortest plausible path to each forbidden state and derive acceptance checks. Compare the diagram with real code and note unresolved product decisions. If a formal model and verifier are supplied, run them when possible and report actual proof gaps. A hand trace is not a formal proof.
