# Feature

Trace the initiating event through the owner and a consumer. Define the expected change and an unaffected control. Confirm the feature is missing before editing. For a new contract sketch the caller and the narrowest owner operation. If several states overlap, map events and stale completions with [statechart](../../statechart/SKILL.md).

Before adding an automatic action, identify which event currently authorizes it. Check the existing conditions and [their history](../../why/SKILL.md) when available. For delayed work, include a user changing position, focus or selection before completion. Preserve that choice unless the requirement explicitly overrides it.

For state that survives a round trip, trace the writer outside this feature and the consumer on return. Check success and cancellation with the same instance, then a failed reload and a change of identity. Preserve the last valid decision only within its original scope. Check existing callers and tests before moving a restriction into a shared operation.

Implement a thin observable path first. Fit existing feature switches, reuse presentation and analytics contracts and preserve fallback behavior. Exercise the actual surface, including restoration and a different existing consumer where relevant. Run shared quality checks. Stop at the requested delivery boundary.
