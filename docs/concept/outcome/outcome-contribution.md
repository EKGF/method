---
description: >-
  What one Story adds to a broad Outcome, in its own words after
  "so that".
keywords:
  - outcome
  - outcome contribution
  - user story
  - so that
  - EKG method
schema_type: "Article"
---

# Outcome Contribution

<!--summary-start-->

_What one Story adds to a broad Outcome, in its own words after
"so that"_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is an Outcome Contribution?

    An [Outcome](index.md) such as Operational Efficiency is broad, and
    many [Stories](../story/index.md) share it. An **Outcome
    Contribution** says what one Story adds to it:

    > _As a KYC Analyst, I want to see a customer in one view, so that
    > we spend less time on manual reviews (Operational Efficiency)_

    The Outcome stays the same for every Story. The words after "so
    that" belong to this Story alone.

    ## Why it Matters

    - **Clear value**: Everyone sees what this Story brings about, not
      only the general goal.
    - **Traceability**: The Outcome is still there, so you can find
      every Story that contributes to it.

    ## Writing the Phrase

    - **Say what this Story brings about.** It is narrower than the
      Outcome, and truly a part of it.
    - **Write what is true for every reader**: "we ..." or
      "customers ...", not "I ...".
    - **Do not repeat the Story.** "So that we can see the customer"
      adds nothing.

    The phrase is optional. Without it, the Story ends with the Outcome
    itself: "so that I can achieve Operational Efficiency".

=== "Data & Tech Audience"

    ## A Story and Its Contributions

    The Outcome Contribution is an object between a Story and an
    Outcome. A Story can have several of them. Each belongs to exactly
    one Story and names exactly one Outcome: an Outcome of the
    [Use Case](../use-case/index.md) that owns the Story, or of a Use
    Case above it.

    A Story that has nothing to add can refer to the Outcome directly.
    Do not use both forms for the same Outcome.

    ## Stories and Use Cases

    | Object | Belongs to | Says |
    | --- | --- | --- |
    | Outcome Contribution | a Story | what this Story brings about |
    | [Outcome Relationship](outcome-relationship.md) | a Use Case | how the Use Case helps achieve the Outcome |

    The Outcome Relationship is the contribution of a Use Case.

=== "Ontology"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        These terms are in the EKGF
        [Outcome Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-outcome.ttl)
        and
        [Story Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-story.ttl).

    | Term | Meaning |
    | --- | --- |
    | `story:outcomeContribution` | a contribution of the Story |
    | `outcome:targetOutcome` | the one Outcome that it contributes to |
    | `outcome:soThat` | the optional phrase, at most one per language |
    | `outcome:contributionDescription` | an optional longer explanation |
    | `story:contributesTo` | the short form: a direct link from the Story to an Outcome |

    Write the phrase without "so that" and without a full stop at the
    end. The sentence adds them.

    ## Example

    The first Story has a phrase. The second one uses the short form.

    ```turtle
    @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
    @prefix outcome: <https://ekgf.org/ontology/outcome#> .
    @prefix persona: <https://ekgf.org/ontology/persona#> .
    @prefix story: <https://ekgf.org/ontology/story#> .
    @prefix use-case: <https://ekgf.org/ontology/use-case#> .
    @prefix ex: <https://example.org/> .

    ex:OperationalEfficiency a outcome:Outcome ;
        rdfs:label "Operational Efficiency"@en .

    ex:CustomerReview a use-case:UseCase ;
        rdfs:label "Customer Review"@en ;
        outcome:hasOutcome ex:OperationalEfficiency .

    ex:KycAnalyst a persona:Persona ;
        rdfs:label "KYC Analyst"@en .

    ex:SeeCustomer a story:Story ;
        rdfs:label "See a customer in one view"@en ;
        story:partOfUseCase ex:CustomerReview ;
        story:playedBy ex:KycAnalyst ;
        story:outcomeContribution [
            a outcome:OutcomeContribution ;
            outcome:targetOutcome ex:OperationalEfficiency ;
            outcome:soThat "we spend less time on manual reviews"@en
        ] .

    ex:FindNextReview a story:Story ;
        rdfs:label "Find the next customer to review"@en ;
        story:partOfUseCase ex:CustomerReview ;
        story:playedBy ex:KycAnalyst ;
        story:contributesTo ex:OperationalEfficiency .
    ```

    The two Stories read:

    > _As a KYC Analyst, I want to see a customer in one view, so that
    > we spend less time on manual reviews (Operational Efficiency)_
    >
    > _As a KYC Analyst, I want to find the next customer to review, so
    > that I can achieve Operational Efficiency_
