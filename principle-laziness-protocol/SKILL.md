---
name: principle-laziness-protocol
description: "Choose the smallest change that meets the contract before writing code or expanding a fix. Preserve existing behavior and avoid redundant state, dependencies and side effects."
---

# Laziness protocol

Start with the observable change. Check whether the existing owner already supplies it, can be reused directly or needs a local extension. Keep each decision in one place.

Before adding state, a dependency or an abstraction, identify the requirement the simpler path misses. For a new side effect, identify the event that permits it and the existing behavior it must preserve. If the requested outcome works without that effect, leave it out.

Apply this while choosing the change and again only when scope grows. Skip extra reports and passes. Keep checks that prove the behavior and protect unaffected callers.
