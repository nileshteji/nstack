# Decision guide

Open only the linked rule that can change your next decision. A rule describes a constraint, not a new task or authorization.

- [Model the domain](../../principle-model-the-domain/SKILL.md) — Several flags can describe an impossible combination.
- [Boundary discipline](../../principle-boundary-discipline/SKILL.md) — A change adds parsing, defensive validation or framework dependencies.
- [Foundational thinking](../../principle-foundational-thinking/SKILL.md) — A new representation will influence several consumers.
- [Type system discipline](../../principle-type-system-discipline/SKILL.md) — A signature accepts values that make no sense together.
- [Attack the premise](../../principle-attack-the-premise/SKILL.md) — Two failed fixes depend on the same assumption.
- [Fix root causes](../../principle-fix-root-causes/SKILL.md) — A workaround hides a failing contract.
- [Prove it works](../../principle-prove-it-works/SKILL.md) — A change is about to be called complete.
- [Test behavior not implementation](../../principle-test-behavior-not-implementation/SKILL.md) — A proposed test asserts calls or internal structure.
- [Make operations idempotent](../../principle-make-operations-idempotent/SKILL.md) — A side effect can repeat after retry, reentry or restart.
- [Separate before serializing shared state](../../principle-separate-before-serializing-shared-state/SKILL.md) — Two actors can update the same resource.
- [Sequence verifiable units](../../principle-sequence-verifiable-units/SKILL.md) — A patch spans multiple independent changes.
- [Migrate callers then delete legacy APIs](../../principle-migrate-callers-then-delete-legacy-apis/SKILL.md) — An authorized contract replacement leaves old callers.
- [Outcome oriented execution](../../principle-outcome-oriented-execution/SKILL.md) — An intermediate migration state could quietly become permanent.
- [Laziness protocol](../../principle-laziness-protocol/SKILL.md) — Before writing code or expanding a fix. Reuse the decision from the coding checks.
- [Minimize reader load](../../principle-minimize-reader-load/SKILL.md) — A reviewer must retain hidden state across layers.
- [Subtract before you add](../../principle-subtract-before-you-add/SKILL.md) — New logic duplicates existing branches, validators or representations.
- [Experience first](../../principle-experience-first/SKILL.md) — A simpler implementation changes a user-visible interaction.
- [Redesign from first principles](../../principle-redesign-from-first-principles/SKILL.md) — A requirement would add another special case to a strained model.
- [Exhaust the design space](../../principle-exhaust-the-design-space/SKILL.md) — A consequential choice has no reliable precedent.
- [Build the lever](../../principle-build-the-lever/SKILL.md) — Repeated manual verification or transformation risks inconsistent results.
- [Explain the number](../../principle-explain-the-number/SKILL.md) — A measurement will guide a decision.
- [Guard the context window](../../principle-guard-the-context-window/SKILL.md) — A task has large traces, many files or long worker outputs.
- [Never block on the human](../../principle-never-block-on-the-human/SKILL.md) — A routine reversible choice is already within scope.
- [Encode lessons in structure](../../principle-encode-lessons-in-structure/SKILL.md) — A human correction recurs across independent changes.
- [Protect change scope](../../principle-protect-change-scope/SKILL.md) — The diff includes work that appears unrelated to the objective.
