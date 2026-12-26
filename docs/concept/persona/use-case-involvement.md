---
description: >-
  The main link between a Persona and a Use Case. It says that the
  Persona takes part in the Use Case, or has a role in the background,
  and it is the place that security roles refer to.
keywords:
  - use case involvement
  - persona
  - stakeholder
  - security role
  - EKG method
schema_type: "Article"
---

# Use Case Involvement

<!--summary-start-->

_The main link between a Persona and a Use Case: it says that the
Persona takes part, or has a role in the background_

<!--summary-end-->

=== "Overview"

    ## What is a Use Case Involvement?

    A **Use Case Involvement** says that a [Persona](index.md) is
    involved in a [Use Case](../use-case/index.md). It is the main link
    between the two.

    A Persona can be involved in many Use Cases, and not always in the
    same way. For example, a Reviewer may approve applications in Loan
    Approval, but only read them in another Use Case. These are two
    involvements of the same Persona.

    ## Why it Matters

    - **Everyone is on record**: Shows who takes part in a Use Case,
      including people who never use the system.
    - **Clear access**: Shows what each Persona may do in each Use
      Case.
    - **Stable business model**: The Persona and the Use Case stay the
      same when access arrangements change.

    ## Stories Are the Normal Reason

    A Persona is normally involved because it plays
    [Stories](../story/index.md) of the Use Case. For example, the
    Reviewer plays the Story "Review an application", which is part of
    Loan Approval.

    A more specific Persona, such as a Senior Reviewer, **can** play
    that Story too. That does not mean that it does. Give it an
    involvement of its own if it really takes part.

    ## Stakeholders in the Background

    Some stakeholders play no Story, but do have a role in the
    background. They are not users of the system. Record and document
    them too.

    For example, a Credit Director is asked for an approval in the
    [Workflow](../workflow.md) when a loan is above the limit. Another
    example is a director who is accountable for the Use Case.

    No Story explains why they are involved, so say it in a comment on
    the involvement: "Approves loans above the limit when the Workflow
    asks for it."

    ## Ownership Is a Different Matter

    Each Persona is defined in one Use Case, which owns it. That says
    where the Persona comes from, not what it does. A Persona can be
    involved in Use Cases that do not own it, and need not be involved
    in the one that does. See
    [Persona Hierarchy](persona-hierarchy.md#where-personas-come-from).

    ## Security Roles per Environment

    A security role depends on where and how a Use Case is deployed.
    It is not part of the business model, so it belongs neither to the
    Persona nor to the Use Case.

    Keep it in a separate deployment dataset that refers to the
    involvement. Each environment can have its own dataset about the
    same involvement.

    ## Gaps Are Accepted and Reported

    Gaps and inconsistencies will occur, especially in the first
    stages of the life cycle of a Story or Use Case. For example, a
    Story has a Persona but nobody has recorded the involvement yet.

    The data is accepted, and a data quality check reports the
    exceptions. Each organization decides when they must be resolved,
    for example before a Use Case moves to a later stage of its
    [life cycle](../use-case/index.md#lifecycle-stages).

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
    - **Persona**: A reference to one [Persona](index.md), via
      `persona:involvedPersona`.
    - **Use Case**: A reference to one
      [Use Case](../use-case/index.md), via `persona:useCase`.
    - **Comment (optional)**: Why the Persona is involved, via
      `rdfs:comment`. Add it when the Persona plays no Story of the
      Use Case.

    The EKGF
    [Persona Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-persona.ttl)
    defines this as `persona:UseCaseInvolvement`.

    ### Example

    The business data, with one Persona that plays a Story and one
    stakeholder in the background:

    ```turtle
    @prefix persona: <https://ekgf.org/ontology/persona#> .
    @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
    @prefix story: <https://ekgf.org/ontology/story#> .
    @prefix ex: <https://example.org/> .

    ex:reviewApplication a story:Story ;
        story:partOfUseCase ex:loanApproval ;
        story:playedBy ex:reviewer .

    ex:reviewerInLoanApproval a persona:UseCaseInvolvement ;
        persona:involvedPersona ex:reviewer ;
        persona:useCase ex:loanApproval .

    ex:creditDirectorInLoanApproval a persona:UseCaseInvolvement ;
        persona:involvedPersona ex:creditDirector ;
        persona:useCase ex:loanApproval ;
        rdfs:comment "Approves loans above the limit when the workflow asks for it."@en .
    ```

    A separate deployment dataset, with a property of your own:

    ```turtle
    @prefix deployment: <https://example.org/deployment#> .
    @prefix ex: <https://example.org/> .

    ex:reviewerInLoanApproval
        deployment:securityRole ex:loanReviewerRole .
    ```

    ### Short Form

    `persona:involvedInUseCase` links a Persona directly to a Use
    Case, without room for details. A reasoner derives it from an
    involvement and from the Stories that the Persona plays. It is
    derived only for the Persona that a Story names, not for more
    specific ones.

    A reasoner cannot create the involvement itself. The
    [ontology guide](https://github.com/EKGF/ekg-ontologies/blob/main/docs/persona-involvement.md)
    has a query that does.

    ### Reported Exceptions

    | Exception | Severity |
    | --- | --- |
    | A Persona plays a Story of the Use Case, or has the short form, but has no involvement | Warning |
    | A Story is played by a Persona that belongs to a Use Case that is not at or above the Use Case of the Story | Warning |
    | An involvement has no Persona or no Use Case yet | Warning |
    | An involvement has neither a Story nor a comment that explains it | Info |

    The SHACL shapes in the Persona Ontology and the
    [Story Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-story.ttl)
    find these exceptions. The last one is legitimate: the check only
    asks for an explanation.
