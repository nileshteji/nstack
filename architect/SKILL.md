---
name: architect
description: "Use /architect to design ownership, types, API boundaries and caller behavior before implementation, or to produce a detailed implementation plan from a brief."
---

# Architecture decision

Design only. Start from the caller and trace the [owner](../ownership/SKILL.md), current contract, data lifetime and [reuse candidates](../reuse/SKILL.md). Inspect a working peer and its dependency wiring.

Show how a caller would use the proposed operation and where the decision lives. Name observable side effects and the failure path. For a consequential fork, compare the smallest change to an alternative on the same criteria of correctness, compatibility, change surface, maintainability and ease of verification. For a settled local pattern a single design suffices.

Check [impact](../blast-radius/SKILL.md) on current consumers. For stateful logic, inspect [transitions](../statechart/SKILL.md) before introducing another flag. Flag an unresolved transfer of ownership, new source of truth or migration for the lead. Separate recommendations from constraints.

Return the chosen shape, rejected alternative when applicable, source locations, preserved behavior and proof. Open [detailed planning](planning.md) only for an explicit implementation plan or the legacy planning workflow.
