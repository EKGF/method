---
title: Relationships
description: >-
  How stories relate to workflows, personas, use cases,
  outcomes, concepts, and other elements in the Use Case
  Tree Method.
---

# Relationships

## Relationship to workflows

Stories are executed as steps within
[Workflows](../workflow.md).
For each Story, we always know in which Workflows it
participates as a Step.

This bidirectional relationship enables:

- **Story reuse** — Stories can be reused across multiple
  workflows, enabling composition and consistency
- **Workflow discovery** — Understanding which workflows use
  a given story helps discover related business processes
- **Impact analysis** — Knowing what workflows are affected
  when a story changes enables better change management
- **Process understanding** — Seeing how stories are
  composed into workflows provides insight into business
  processes

Stories define the "what" (the capability), while Workflows
define the "how" (the sequence and order of execution).

## Relationship to use cases

A Story is part of **exactly one Use Case**. That
[Use Case](../use-case/index.md) owns the Story: if the Use
Case is deleted, the Story is deleted too.

### Why only one

Sooner or later a second Use Case needs the same Story. That
is the moment to stop and think, because you have probably
found a reusable component.

- **Do not clone the Story.** The copies drift apart, and a
  fix in one does not reach the other.
- **Do not give the Story two Use Cases.** Nobody then
  clearly owns it, decides on changes, or knows which
  Outcomes it serves.

### What to do instead

Define a new Use Case around the Story and use that Use Case
in both of the others. It often turns out to contain more
than one Story, but one is enough.

For example, "Account Opening" has a Story to verify
someone's identity, and "Loan Application" now needs it as
well. Define the Use Case "Identity Check" and move the Story
into it. Then use "Identity Check" in both.

You now have another reusable component, with a clear owner,
its own Outcomes, its own vocabulary and its own place in the
[Use Case Tree](../use-case-tree.md). The next Use Case that
needs it only has to refer to it.

## Relationship to personas

A Story is played by one [Persona](../persona/index.md). That
Persona is therefore involved in the Use Case of the Story.
Record this as a
[Use Case Involvement](../persona/use-case-involvement.md), the
main link between a Persona and a Use Case.

A more specific Persona can play the Story too, but is not
involved for that reason alone. A stakeholder in the background,
such as someone who is asked for an approval in a Workflow, has
an involvement without a Story.

## Relationship to other concepts

Stories link to other data structures in the Knowledge
Graph:

- **[Personas](../persona/index.md)** — Each Story specifies
  which Persona needs the capability
- **[Use Cases](../use-case/index.md)** — Each Story is part
  of exactly one Use Case and defines part of its functional
  requirements
- **[Outcomes](../outcome/index.md)** — The "why" part of a
  Story is always an Outcome of its Use Case, or of a Use Case
  above that one. See
  [the sentence of a Story](story-structure.md#the-sentence-follows-from-the-facts)
- **[Concepts](../concept/index.md)** — Stories reference
  domain concepts that need to be understood and modeled
- **[Workflows](../workflow.md)** — Stories are executed as
  steps within workflows
- **[Story Stereotypes](story-stereotype.md)** — A Story can
  have one stereotype that says what it is mainly for

This integration ensures that Stories are not isolated
requirements but part of a cohesive, semantic model of the
enterprise.
