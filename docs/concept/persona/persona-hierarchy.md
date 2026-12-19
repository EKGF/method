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

=== "Business & Management Audience"

    ## What is a Persona Hierarchy?

    Each [Use Case](../use-case/index.md) can define its own
    [Personas](index.md). It also inherits the Personas of every Use
    Case above it in the [Use Case Tree](../use-case-tree.md).

    Together they form one hierarchy, from general to specific. Think
    of it as the "cast of characters" for that Use Case.

    For example, the company defines Employee and System, and Lending
    adds Reviewer, a kind of Employee. Loan Approval, which is part of
    Lending, then plugs in two Personas of its own:

    - Employee (company)
        - Reviewer (Lending)
            - **Senior Reviewer** (Loan Approval)
    - System (company)
        - **Scoring Model** (Loan Approval)

    ## Why it Matters

    - **Define once**: A Persona is defined once, as high in the tree
      as it is needed.
    - **Generic Personas bubble up**: The more reusable a Persona is,
      the higher in the tree it ends up.
    - **Local freedom**: A Use Case can plug its own Personas into any
      part of the tree it inherits.
    - **No side effects**: This changes nothing for the Use Cases
      above it or beside it.

=== "Data & Tech Audience"

    ## Put Together at Run Time

    The hierarchy of a Use Case is not stored. It is put together at
    run time from two facts: which Use Case owns a Persona, and which
    more general Persona it belongs under. A change high in the tree
    is therefore visible in every Use Case below it at once.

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

=== "Ontology"

    --8<-- "fragment/uctm-diagram-persona-hierarchy.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Ownership

    - **Owned by a Use Case**: A Persona is owned by at most one
      [Use Case](../use-case/index.md), via `persona:partOfUseCase`.
      If the Use Case is deleted, its Personas are deleted too.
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
    defines these terms and the shapes that check them.
