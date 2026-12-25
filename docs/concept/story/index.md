---
description: >-
  A structured business requirement — who, what, why — that
  captures what a Persona needs to accomplish within the context
  of a Use Case and the Outcome it contributes to.
keywords:
  - story
  - user story
  - business requirement
  - persona story
  - EKG method
  - enterprise knowledge graph
schema_type: "Article"
---

# Story

<!--summary-start-->

_A structured business requirement — who, what, why — that
captures what a Persona needs to accomplish within the context
of a Use Case and the Outcome it contributes to_

<!--summary-end-->

=== "Business & Management Audience"

    A **Story** — in the context of a
    [Use Case](../use-case/index.md) in the
    [Use Case Tree](../use-case-tree.md) — defines a business
    requirement.
    It captures what someone needs to accomplish, expressed in
    their own language.

    That "someone" is a [Persona](../persona/index.md): a person, a
    system or an Agent. An Agent sees its Stories as the Tools it can
    use.

    ## Story Stereotypes

    A Story can have a [Story Stereotype](story-stereotype.md) that
    says what it is mainly for: a **Query**, an **Update**, a
    **Transformation Rule**, a **Validation Rule**, or a purpose that
    your organization defines itself. It is optional, and it says
    nothing about how the Story is implemented.

=== "Data & Tech Audience"

    "User Stories" start out as plain English sentences that,
    as the name suggests, come from the user.
    In other words, "the Business" or "the Customer" — the
    end user of a system or application — is responsible for
    explaining to the people who need to deliver that system
    what the system is supposed to do.

    ## Stories as Tools for Agents

    If the Persona is an Agent, the Agent sees its Stories as the
    Tools it can use. The Story already holds what a Tool needs:

    | Tool | Story |
    | --- | --- |
    | Name | The slug, such as `score-application` |
    | Description | [The sentence of the Story](story-structure.md#the-sentence-follows-from-the-facts), and its comment if it has one |
    | Parameters | The Input Concepts |
    | Result | The Output Concepts |
    | Who may use it | The Persona that plays the Story |

    So there is no separate list of Tools to design and maintain. An
    Agent gets the Stories of its own Persona and of every more
    general one in the
    [Persona Hierarchy](../persona/persona-hierarchy.md), and no
    others. People and Agents work with the same Stories.

=== "Ontology"

    <span id="ontology"></span>

    --8<-- "fragment/uctm-diagram-story.md"

    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Story

    - **Opaque universally unique identifier**
        - A Story must have an **opaque**, **universally unique** identifier.
        - Prefer a random identifier such as **UUIDv4**.
        - Represent it as a URI, for example:
          `urn:uuid:550e8400-e29b-41d4-a716-446655440000`

    - **Business-friendly name**
        - A Story must have a concise, human-readable name that
          starts with a verb and reads well after "I want to".

    - **Slug**
        - A Story should have a kebab-cased slug that is unique at least within the organization.
        - Example: `assess-risk-position`, `verify-stakeholders`

    - **Comment (optional)**
        - A Story can have a comment with what its sentence does not
          say. The comment is not the description of the Story: that
          follows from its Persona, its name and its Outcome.

    - **Structured statement (who / what / why)**
        - A Story should capture:
            - **Who**: a reference to a Persona,
              named `playedBy` — a Story is
              [played by](../persona/index.md#where-the-word-comes-from)
              a Persona, and the caller must **have** that Persona to
              invoke it, not be restricted to it
            - **What**: the capability/action needed
            - **Why**: a reference to an Outcome (the intended business value),
              named `contributesTo` — the Story contributes to the Outcome
              rather than merely having one. It is an Outcome of the
              Use Case that owns the Story, or of a Use Case above it

    - **Owned by a Use Case**
        - A Story is **part of exactly one** Use Case, which **owns**
          the Story.
        - When another Use Case needs the same Story, do not clone or
          share the Story. Create a
          [new Use Case](relationships.md#relationship-to-use-cases)
          around it and reuse that.
        - If the owning Use Case is deleted, its Stories are deleted as well.

    - **Story stereotype (optional)**
        - A Story can have **zero or one**
          [Story Stereotype](story-stereotype.md), named
          `hasStereoType`, that classifies its primary purpose.

    - **Concept usage (relationship-object)**
        - Model the relationship between a Story and a Concept as a **relationship-object**
          (not a direct link), because it carries meaning about *how* the Concept is used.
        - This is the
          [Story Concept Usage](../concept/story-concept-usage.md). It
          has a usage type, for example:
            - **Input Concept** — required/mandatory input parameter (or optional)
            - **Output Concept** — definition of the output (often a shape/compound object)
            - **Dependent Concept** — referenced in filters/constraints (e.g., SQL/SPARQL `WHERE`)

    - **Workflow participation**
        - A Story can participate as a **Step** in one or more WorkflowDefinitions.
        - Model this via a relationship-object (e.g. a "WorkflowStep") so you can capture step
          order, conditions, and other execution semantics.
