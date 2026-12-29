---
description: >-
  The Personas that a Use Case owns, merged with those it inherits
  from the Use Cases above it. Learn how Persona hierarchies are put
  together at run time.
keywords:
  - persona hierarchy
  - persona inheritance
  - persona organization
  - EKG method
schema_type: "Article"
---

# Persona Hierarchy

<!--summary-start-->

_The Personas that a Use Case owns, merged with those it inherits from
the Use Cases above it_

<!--summary-end-->

=== "Overview"

    ## What is a Persona Hierarchy?

    A [Persona](index.md) takes part in a [Use
    Case](../use-case/index.md) by playing its
    [Stories](../story/index.md). The Stories say what the Persona is
    for. If the Persona is an Agent, it sees these [Stories as the
    Tools it can use](../story/index.md#stories-as-tools-for-agents).
    That it takes part is recorded as a [Use Case
    Involvement](use-case-involvement.md).

    A Persona Hierarchy orders the Personas of a Use Case from general
    to specific. Think of it as the "cast of characters" for that Use
    Case.

    For example, Loan Approval is part of Lending, which is part of
    Banking:

    | Persona | Plays the Story | In the Use Case |
    | --- | --- | --- |
    | Employee | Report a conflict of interest | Banking |
    | Reviewer, an Employee | Review an application | Lending |
    | Senior Reviewer, a Reviewer | Approve a large loan | Loan Approval |
    | System | Record an audit trail | Banking |
    | Scoring Model, a System | Score an application | Loan Approval |

    ## Who Can Play a Story

    A Story names the Persona that is needed **at least**. A more
    specific Persona can play it too.

    A Senior Reviewer can therefore also review an application and
    report a conflict of interest. A Reviewer cannot approve a large
    loan.

    Being able to play a Story does not mean that the Persona does. A
    Senior Reviewer is therefore not involved in Lending just because
    a Reviewer is.

    ## Where Personas Come From

    Each Persona is defined in one Use Case. A Use Case can use its
    own Personas and those of every Use Case above it in the
    [Use Case Tree](../use-case-tree.md):

    - Employee (Banking)
        - Reviewer (Lending)
            - **Senior Reviewer** (Loan Approval)
    - System (Banking)
        - **Scoring Model** (Loan Approval)

    Loan Approval has plugged its own two Personas, in bold, into
    different parts of the tree that it inherits.

    ## Why it Matters

    - **Define once**: A Persona is defined once, as high in the tree
      as it is needed.
    - **Generic Personas bubble up**: The more reusable a Persona is,
      the higher in the tree it ends up.
    - **Local freedom**: A Use Case can plug its own Personas into any
      part of the tree it inherits.
    - **No side effects**: This changes nothing for the Use Cases
      above it or beside it.

    ## Reusable Personas Bubble Up

    A Persona is available in the Use Case that owns it and in
    everything below, but not in its siblings. To make it available to
    sibling Use Cases and their descendants, make it part of the
    parent Use Case instead.

    Do not copy the Persona, and do not give it two owners. Highly
    reusable, generic Personas bubble up the tree this way, and
    specific ones stay close to where they are used.

    A Use Case cannot plug a Persona into another branch, because it
    does not inherit the Personas defined there.

    ## Put Together at Run Time

    The hierarchy of a Use Case is not stored. It is put together at
    run time from two facts: which Use Case owns a Persona, and which
    more general Persona it belongs under. A change high in the tree
    is therefore visible in every Use Case below it at once.

    The Stories complete the picture. Which Stories someone can play
    follows from their Personas and all the more general ones. For an
    Agent, the result is its list of Tools.

=== "Ontology"

    --8<-- "fragment/uctm-diagram-persona-hierarchy.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Stories

    - **Played by a Persona**: Each [Story](../story/index.md) names
      one Persona, via `story:playedBy`. Because the Story is part of
      a Use Case, the Persona is involved in that Use Case. Record
      it as a [Use Case Involvement](use-case-involvement.md).
    - **At least this Persona**: Every sub-persona can play the Story
      too.
    - **Available Persona**: The Persona of a Story should be owned or
      inherited by the Use Case of that Story. An exception is
      accepted, and a data quality check reports it.

    This query finds the Stories that `ex:seniorReviewer` can play:

    ```sparql
    PREFIX persona: <https://ekgf.org/ontology/persona#>
    PREFIX story: <https://ekgf.org/ontology/story#>
    PREFIX ex: <https://example.org/>

    SELECT DISTINCT ?story ?useCase WHERE {
        ex:seniorReviewer persona:isSubPersonaOf* ?required .
        ?story story:playedBy ?required ;
            story:partOfUseCase ?useCase .
    }
    ```

    ### Ownership

    - **Owned by a Use Case**: A Persona is owned by at most one
      [Use Case](../use-case/index.md), via `persona:partOfUseCase`.
      If the Use Case is deleted, its Personas are deleted too.
      Ownership does not say that the Persona is involved.
    - **No container**: The owner already groups its Personas, so
      there is no separate object for the collection.

    ### Inheritance

    - **Available Personas**: A Use Case has its own Personas and
      those of all its ancestors, found by following `partOf` up the
      tree.
    - **Plugging in**: A Persona can be placed under any Persona that
      its Use Case owns or inherits, via `persona:isSubPersonaOf`.

    This query finds the Personas of `ex:loanApproval`:

    ```sparql
    PREFIX persona: <https://ekgf.org/ontology/persona#>
    PREFIX use-case: <https://ekgf.org/ontology/use-case#>
    PREFIX ex: <https://example.org/>

    SELECT DISTINCT ?persona ?owner WHERE {
        ex:loanApproval use-case:partOf* ?owner .
        ?persona persona:partOfUseCase ?owner .
    }
    ```

    The EKGF
    [Persona Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-persona.ttl)
    and
    [Story Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-story.ttl)
    define these terms and the shapes that check them.
