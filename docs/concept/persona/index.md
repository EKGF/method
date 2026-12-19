---
description: >-
  A representation of the different types of players — people,
  systems, or entities — involved in a Use Case, defined using
  business language. Understand how personas shape requirements in the
  Use Case Tree Method.
keywords:
  - persona
  - user persona
  - stakeholder
  - EKG method
  - enterprise knowledge graph
schema_type: "Article"
---

# Persona

<!--summary-start-->

_A representation of the different types of players — people, systems,
or entities — involved in a Use Case, defined using business language_

<!--summary-end-->

=== "Business & Management Audience"

    ## What Is a Persona?

    For any given [Use Case](../use-case/index.md), we need to identify all
    the different types of players involved.
    In the initial stages of a use case's lifecycle, it matters less
    whether these players are called Stakeholders, Actors, Roles, User
    Types, or Systems.
    What matters is understanding what terms the actual users — the
    real customers of the use case — use for them in their daily
    practice.

    We call them **Personas**.

    ## Why Personas Matter

    Personas help us understand who interacts with a use case and
    what their needs are.
    They provide a common language that bridges business and
    technology, ensuring that everyone understands who is involved
    and what roles they play.

    !!! tip "Use business language"

        Start with the terms your organization already uses.
        Don't force technical terminology — let the business
        language guide you.

    ## Examples

    For example, in the use case "Legal Entity Management," you
    would have Personas like:

    - **Auditor** — Reviews and verifies legal entity information
    - **Data Owner** — Responsible for maintaining accurate data
    - **Shareholder** — Has ownership interest in the entity
    - **Director** — Member of the board of directors
    - **Signator** — Authorized to sign on behalf of the entity
      - Signator Power Pursuant to Commercial Register
    - **Board Member** — Serves on the entity's board
    - **Legal Council** — Provides legal guidance
    - **Liquidator** — Manages entity dissolution
    - ...

    ## Reuse Across Use Cases

    Many Personas are involved in multiple use cases and are
    grouped together in **persona taxonomies**.
    These taxonomies are defined in [ontologies](../ontology.md) with
    "machine-readable meaning" that enables algorithms to understand
    the actual context and act upon it.

    This reuse ensures consistency across the enterprise and enables
    the [composable business](../../objective/composable-business.md)
    approach, where Personas become reusable components in the
    Enterprise Knowledge Graph.

=== "Data & Tech Audience"

    ## Where the word comes from

    A *persona* is the mask a performer wears — the character, not the
    performer. The method borrows the word deliberately, and the rest
    of the vocabulary follows from it: a **Story** is
    [played by](../story/index.md) a Persona, the way a play is
    performed by its characters.

    The relation is named `playedBy` for that reason. Read as a
    sentence it explains itself — *this Story is played by this
    Persona* — where a structural name such as `hasPersona` would
    assert that a link exists without saying what it means. In a
    method whose product is the vocabulary itself, a name that teaches
    the model is doing real work.

    The metaphor also sets the expectations correctly. A character
    outlives any one performance and can appear in many stories; so
    can a Persona. And a performer is not reduced to a single
    character — which is the distinction the next section turns on.

    ## Persona vs. Actor vs. Role

    In traditional use case modeling, the term **Actor** is commonly
    used rather than **Persona**.
    The term Actor is also used in the TOGAF Metamodel, where it is
    combined with the term **Role** — an actor assumes a role to
    perform a task.

    The Use Case Tree Method does not make that distinction, primarily to keep
    things simple when capturing requirements — primarily as
    [Stories](../story/index.md) — but also because the term Persona combines
    both concepts into one unified model.

    ### Assuming a role versus having a Persona

    The deeper reason is that *assuming* is the wrong verb.

    In the Actor/Role model, an actor **assumes** a role in order to
    perform a task. That verb carries an exclusivity the model rarely
    states out loud: in a given context, at a given moment, the actor
    is in **one** role. AWS makes this explicit — a principal calls
    `AssumeRole` and, for the duration of that session, *is* the role;
    the identity it had before is set aside. Role is a hat you swap.

    A Persona is not a hat. A principal **has** Personas — several at
    once — and never switches between them. The closest analogy is a
    trait, interface or protocol in a programming language: a type
    implements many traits simultaneously, and a function that
    requires one of them is stating a **minimum**, not a restriction.

    That is exactly how a Story names its Persona. The Story says:

    > to invoke this, you must have **at least** this Persona.

    It does not say *only* this Persona, and it does not ask anyone to
    put a hat on first. Membership is checked; nothing is assumed, in
    either sense of the word.

    This is why [Real-Time Persona Computation](#real-time-persona-computation)
    below speaks of computing *the set* of Personas a user has. A set
    is the natural shape here; under an Actor/Role reading it would
    have to be a single current value.

    ### Why we diverge

    EKGF is part of the OMG, and traditional use case modeling, the
    TOGAF Metamodel and the OMG's own specifications all reach for
    Actor and Role. Being part of a standards body is not a reason to
    inherit a distinction that does not serve the reader — the method
    is free to model this its own way, and does.

    The practical gains are small and real: requirements capture has
    one term instead of two; a Story's authorization requirement is a
    predicate over what the caller *has*, needing no session in which
    a role was assumed; and a person who is simultaneously an approver,
    an auditor and an employee is described as they actually are,
    rather than as three context switches.

    ## Key Technical Characteristics

    ### Automated Role Assignment

    Actors assuming a Role is fully automated, context-dependent,
    and driven by models, rules, and policies.
    This means that the system determines which Persona applies
    based on the current context, rather than requiring manual
    assignment.

    ### Real-Time Persona Computation

    A proper EKG service layer is able to compute the set of
    Personas that the current user has **in real-time** and map
    them to lower-level roles and privileges local to the given
    technology stack.

    This dynamic computation enables:

    - **Contextual assignment** — Some Personas are assigned to a
      user temporarily, just in the context of a given use case or
      when working with a specific object
    - **Rule-based determination** — Personas can be computed
      based on business rules (e.g., you can be the "Account
      Owner" if the account is assigned to you, is in your region,
      etc.)
    - **Technology stack mapping** — The EKG service layer
      translates high-level Personas into the specific roles and
      privileges required by each technology stack (databases,
      APIs, applications)

    This approach ensures that authorization and access control are
    driven by business semantics (Personas) rather than
    technology-specific roles, while still respecting the
    constraints and capabilities of each underlying system.

    ### Ontology-Based Definition

    Technically (or ontologically), a **Persona is just another
    [Concept](../concept/index.md)** — tied to ontology-defined classes that
    can inherit from other Persona types.
    This fundamental equivalence enables:

    - **Inheritance relationships** — Personas can be organized in
      hierarchies (e.g., "Signator Power Pursuant to Commercial
      Register" is a sub-persona of "Signator")
    - **Semantic meaning** — Personas have machine-readable
      definitions that enable automated reasoning
    - **Reuse** — Personas defined once can be used across multiple
      use cases

    ### Concept Vocabulary and Reuse

    Each [Use Case](../use-case/index.md) can have its own vocabulary of
    concepts, including Personas.
    However, use cases also **inherit or borrow** concepts from
    higher-level or otherwise related use cases in the
    [Use Case Tree](../use-case-tree.md) (UCT).

    This approach enables:

    - **Local vocabulary** — Use cases can define concepts
      (including Personas) specific to their domain
    - **Inheritance** — Lower-level use cases inherit concepts from
      their parent use cases in the UCT hierarchy
    - **Borrowing** — Use cases can reference and reuse concepts
      from related use cases, even if they're not direct ancestors
    - **Consistency** — Common concepts (like standard Personas) are
      defined once and reused, ensuring consistency across the
      enterprise

    Since Personas are Concepts, they follow the same reuse and
    inheritance patterns as any other concept in the Use Case Tree Method.

    ### Beyond Active Users

    Personas are not just the "users" (or systems) of the use case
    but also any other party in the related data models (or EKG
    models/ontologies).

    For instance, your user can have the Persona "Legal Entity
    Maintainer," but since the legal entity can have a Director as
    well, the Director is also a Persona, even when that Director
    might never be an active user of the system.

    This broader definition ensures that all entities involved in
    the domain are properly represented, whether they actively
    interact with the system or are simply part of the data model.

    ## Relationship to Stories

    [Stories](../story/index.md) define what a Persona needs to accomplish.
    Each Story specifies:

    - **Who** — The Persona (e.g., "As an Auditor...")
    - **What** — The action or need (e.g., "...I need to get a
      list of all current board members...")
    - **Why** — The business outcome (e.g., "...so that I can
      Verify Stakeholders")

    This structure links Personas to business requirements in a
    clear, testable way.

    ## Persona Inheritance

    Personas support inheritance through the `isSubPersonaOf`
    relationship.
    This enables hierarchical organization where more specific
    Personas inherit characteristics from more general ones.

    **Example:**
    - `Signator Power Pursuant to Commercial Register` is a
      sub-persona of `Signator`
    - A user associated with the sub-persona automatically inherits
      the parent Persona's characteristics

    **How it works:**
    This inheritance works bottom-up: if a user is associated with
    `<persona-A>`, and `<persona-A>` is a sub-persona of
    `<persona-B>`, then the user is also associated with
    `<persona-B>`.

=== "Ontology"

    --8<-- "fragment/uctm-diagram-persona.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Persona

    - **Opaque universally unique identifier**
        - A Persona should have an **opaque**, **universally unique** identifier.
        - Prefer a random identifier such as **UUIDv4**, represented as a URI:
          `urn:uuid:550e8400-e29b-41d4-a716-446655440000`

    - **Business-friendly name**
        - A Persona must have a human-readable name (e.g., “Auditor”, “Chief Risk Officer”).

    - **Slug**
        - A Persona should have a kebab-cased slug (convenient identifier; do not use as a foreign
          key in the Knowledge Graph).
        - Example: `auditor`, `chief-risk-officer`, `legal-entity-maintainer`

    - **Definition**
        - A Persona should have a definition describing who it represents in the domain.

    - **Persona inheritance (optional)**
        - Personas can be related via `isSubPersonaOf` for hierarchical organization.

    - **Persona taxonomy membership (required)**
        - Personas are `skos:Concept`.
        - Every Persona is a member of exactly one **PersonaTaxonomy** (a `skos:ConceptScheme`)
          via `skos:inScheme`.
        - Each Use Case can have **zero or one PersonaTaxonomy** that provides the scheme for
          Personas used in that Use Case.

    - **Involvement in Use Cases**
        - A Persona can be involved in **zero or more** Use Cases.
        - Link them directly, or through a
          **[Use Case Involvement](use-case-involvement.md)** when
          something must be recorded about this Persona in this Use
          Case, such as a security role.

    - **Participation in Stories**
        - Stories reference Personas in the “Who” part, via
          `story:playedBy`.
        - A Story has exactly one Persona. To record a role,
          responsibility or entitlement, use the
          [Use Case Involvement](use-case-involvement.md).
