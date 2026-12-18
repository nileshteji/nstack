---
name: spec
description: "Use /spec for a PRD, feature brief or ambiguous request needing an engineering specification with acceptance criteria. Do not implement from a spec-only request."
---

# Spec

1. Extract each requested behavior with its source. Separate confirmed facts, assumptions and decisions. Check the current system, existing owner and competing paths before recommending new work.
2. For each distinct outcome record starting conditions, event, observable result, forbidden side effects and proof. Cover missing data, reentry, failures and recovery when they change behavior. Use [statechart](../statechart/SKILL.md) when ordering matters.
3. Name the existing contracts, required changes, explicitly excluded work, compatibility and migration impact. Preserve analytics and accessibility unless the ticket changes them.
4. Resolve technical uncertainty by inspection or a scoped experiment. Ask only for unresolved choices that change the product or commit a consequential architecture. Return a concise spec with traceable acceptance checks. Save a file only on request or when required by the project.
