---
description: >-
  A relationship object that connects a Persona to a Use Case, so that
  details such as a security role can be recorded about that
  combination.
keywords:
  - use case involvement
  - persona
  - security role
  - deployment
  - EKG method
schema_type: "Article"
---

# Use Case Involvement

<!--summary-start-->

_Connects a Persona to a Use Case, so that details can be recorded
about that combination_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is a Use Case Involvement?

    A [Persona](index.md) can be involved in many
    [Use Cases](../use-case/index.md), and not always in the same way.
    A **Use Case Involvement** represents one Persona in one Use Case.

    For example, a Reviewer may approve cases in "Case Review", but
    only read them in "Case Reporting". These are two involvements of
    the same Persona.

    ## Why it Matters

    - **Clear access**: Shows what each Persona may do in each Use
      Case.
    - **Stable business model**: The Persona and the Use Case stay the
      same when access arrangements change.
    - **Completeness**: Shows which Personas still need an access
      decision.

=== "Data & Tech Audience"

    ## Three Ways to Relate a Persona to a Use Case

    - **Through a Story**: The Persona plays a
      [Story](../story/index.md) that is part of the Use Case. This is
      the usual way.
    - **Direct link**: The Persona is involved but plays no Story,
      such as a Director who never uses the system.
    - **Use Case Involvement**: A relationship object, for when
      something must be recorded about this Persona in this Use Case.

    A Persona that plays a Story does not get an involvement
    automatically. Create one when there is something to record.

    ## Security Roles and Deployment

    A security role depends on where and how a Use Case is deployed.
    It is not part of the business model, so it belongs neither to the
    Persona nor to the Use Case.

    Keep it in a separate deployment dataset that refers to the
    involvement. Each environment can have its own dataset about the
    same involvement.

=== "Ontology"

    --8<-- "fragment/uctm-diagram-use-case-involvement.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Use Case Involvement

    - **Opaque universally unique identifier**: An involvement must
      have an IRI, not a blank node, because other datasets refer to
      it.
    - **Persona**: A reference to exactly one [Persona](index.md).
    - **Use Case**: A reference to exactly one
      [Use Case](../use-case/index.md).

    The EKGF
    [Persona Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-persona.ttl)
    defines this as `persona:UseCaseInvolvement`.

    ### Example

    The business data:

    ```turtle
    @prefix persona: <https://ekgf.org/ontology/persona#> .
    @prefix ex: <https://example.org/> .

    ex:reviewerInCaseReview a persona:UseCaseInvolvement ;
        persona:involvedPersona ex:reviewer ;
        persona:useCase ex:caseReview .
    ```

    A separate deployment dataset, with a property of your own:

    ```turtle
    @prefix deployment: <https://example.org/deployment#> .
    @prefix ex: <https://example.org/> .

    ex:reviewerInCaseReview
        deployment:securityRole ex:caseReviewApproverRole .
    ```
