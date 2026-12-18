---
name: verify
description: "Use /verify to determine whether a change actually works, including behavioral evidence, build checks and verification gaps. No code repair by default."
---

# Verify

1. Map each requirement to a falsifiable observation and one unchanged path. Discover project checks, CI, runtime instructions and available tools. Start at the affected target, then check affected consumers and platforms.
2. Run appropriate non-destructive checks. Record conditions, command, result and checked revision or working state. Compare failures to the same baseline when possible. A passing compilation cannot prove a UI transition or persistence.
3. Exercise real behavior when authorized and available. Separate test results, runtime observations and code-only inference. Label each critical outcome passed, failed or unverified. For a missing check, name the risk and the narrowest way to obtain evidence.
