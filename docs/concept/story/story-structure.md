---
title: Story structure
description: >-
  The structured format of a Story, capturing who needs what
  and why, with concrete examples.
---

# Story structure

Stories follow a simple, structured format that captures
three essential elements:

- **Who** — The [Persona](../persona/index.md) who needs
  this capability
  (e.g., "As a Chief Risk Officer...")
- **What** — What they want to do or know, which is the label
  of the Story (e.g., "...I want to see our current risk
  position...")
- **Why** — The business [Outcome](../outcome/index.md) that
  it contributes to (e.g., "...so that I can achieve Risk
  Mitigation")

!!! tip "Start simple"

    In the early phases of a use case, we only ask for these
    three elements.
    Don't worry about how it will be implemented — that comes
    later.

## The sentence follows from the facts

A Story refers to its Persona and its Outcome, and has a label.
Its sentence follows from these three:

> As a **[Persona]**, I want to **[label of the Story]**, so that
> I can achieve **[Outcome]**

So nobody has to write that sentence, and it says what the facts
say:

- **The label starts with a verb** and reads well after "I want
  to", such as "See our current risk position".
- **The part after "so that" always leads to an Outcome**, never
  to a free reason. It is one of the Outcomes of the
  [Use Case](../use-case/index.md) that the Story is part of, or
  of any of the Use Cases above it in the
  [Use Case Tree](../use-case-tree.md).
- **A Story can say what it adds to a broad Outcome.** Its own
  phrase then follows "so that", and the Outcome comes after it:
  "so that we spend less time on manual reviews (Operational
  Efficiency)". See
  [Outcome Contribution](../outcome/outcome-contribution.md).
- **A comment is optional.** It is extra text for what the
  sentence does not say, such as which records count. It is not
  the description of the Story.

If no Outcome fits, either the Use Case lacks an Outcome or the
Story belongs somewhere else. Both are worth knowing.

## Examples

A business user could specify requirements as follows:

- _As a Chief Risk Officer, I want to see our current risk
  position against a counterparty, so that I can achieve Risk
  Mitigation_
- _As an Auditor, I want to list the current board members of a
  legal entity, so that I can achieve Regulatory Compliance_
- _As an Employee, I want to find the colleagues in my unit, so
  that I can achieve Operational Efficiency_
- _As a Customer, I want to compare all products, so that I can
  achieve Customer Satisfaction_

And so forth.
That's all we ask in the early phases of a given use case.
