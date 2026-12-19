---
description: >-
  A relationship object that defines how a Story uses a specific
  Concept (e.g., as input, output, or dependent). Learn how
  Story Concept Usages enable precise data traceability in the
  Use Case Tree Method.
keywords:
  - story concept usage
  - concept usage
  - input concept
  - output concept
  - dependent concept
  - EKG method
schema_type: "Article"
---

# Story Concept Usage

<!--summary-start-->

_Defines how a Story uses a specific Concept (e.g., as input, output,
or dependent)_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is a Story Concept Usage?
    A **Story Concept Usage** explains how a
    [Story](../story/index.md) interacts with a
    [Data Element Concept](index.md), or Concept for short.
    Different Stories can reuse the same Concept while their
    implementations use different technical manifestations.

    It's not enough to say that a story "uses" a concept; we need to know if the concept is something the user *provides* (Input), something the system *returns* (Output), or something used behind the scenes to filter or calculate data (Dependent).

    ## Why it Matters
    - **Data Requirements**: Clearly identifies what data points are needed to fulfill a business requirement.
    - **Impact Analysis**: If a concept changes, we know exactly which stories (and therefore which business capabilities) are affected.
    - **Consistency**: Ensures that the same concept is used consistently across different stories and use cases.

=== "Data & Tech Audience"

    ## Concept Usage Types
    The relationship between a Story and a Concept is modeled via a relationship-object to capture the specific nature of the usage:

    - **Input Concept**: A required or optional input parameter for the story (e.g., a filter criteria or a value to be saved).
    - **Output Concept**: Defines the data returned by the story (often a complex object or "shape").
    - **Dependent Concept**: A concept referenced in the implementation (e.g., used in a `WHERE` clause or a join) but not directly exposed as input or output.

    ## Traceability
    By modeling these relationships explicitly, the EKG can automatically generate data lineage and requirement maps, showing exactly how business logic translates into data consumption and production.

=== "Ontology"

    <span id="ontology"></span>

    --8<-- "fragment/uctm-diagram-story-concept-usage.md"

    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Story Concept Usage
    - **Ontology term**: `story:StoryConceptUsage` in the EKGF
      [Story Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-story.ttl).
    - **Opaque universally unique identifier**: A UUID representing this specific usage.
    - **Source Story**: A reference to the [Story](../story/index.md) that owns this usage, via
      `story:hasConceptUsage`.
    - **Target Concept**: A reference to the [Concept](index.md) being
      used, via `ekg-concept:hasConcept`.
    - **Usage Type**: One of `story:StoryInput`,
      `story:StoryOutput`, or `story:StoryDependent`.

    ### Ownership
    - **Owned by Story**: A Story Concept Usage is part of one Story.
      If the Story is deleted, its usages are deleted too.
