---
description: >-
  A relationship object that defines how a Story uses a specific
  Data Element (e.g., as input, output, or dependent). Learn how
  Story Data Element Usages enable precise data traceability in the
  Use Case Tree Method.
keywords:
  - story data element usage
  - data element usage
  - input data element
  - output data element
  - dependent data element
  - EKG method
schema_type: "Article"
---

# Story Data Element Usage

<!--summary-start-->

_Defines how a Story uses a specific Data Element (e.g., as input,
output,
or dependent)_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is a Story Data Element Usage?
    A **Story Data Element Usage** explains how a
    [Story](../story/index.md) interacts with a
    [Data Element](index.md).
    Different Stories can reuse the same Data Element while their
    implementations use different technical manifestations.

    It's not enough to say that a story "uses" a data element; we need
    to know if the data element is something the user *provides*
    (Input), something the system *returns* (Output), or something used
    behind the scenes to filter or calculate data (Dependent).

    ## Why it Matters
    - **Data Requirements**: Clearly identifies what data points are needed to fulfill a business requirement.
    - **Impact Analysis**: If a data element changes, we know exactly
      which stories (and therefore which business capabilities) are
      affected.
    - **Consistency**: Ensures that the same data element is used
      consistently across different stories and use cases.

=== "Data & Tech Audience"

    ## Data Element Usage Types
    The relationship between a Story and a Data Element is modeled via a
    relationship-object to capture the specific nature of the usage:

    - **Input Data Element**: A required or optional input parameter for
      the story (e.g., a filter criteria or a value to be saved).
    - **Output Data Element**: Defines the data returned by the story
      (often a complex object or "shape").
    - **Dependent Data Element**: A data element referenced in the
      implementation (e.g., used in a `WHERE` clause or a join) but not
      directly exposed as input or output.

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

    ### Story Data Element Usage
    - **Ontology term**: `story:StoryDataElementUsage` in the EKGF
      [Story Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-story.ttl).
    - **Opaque universally unique identifier**: A UUID representing this specific usage.
    - **Source Story**: A reference to the [Story](../story/index.md) that owns this usage, via
      `story:dataElementUsage`.
    - **Target Data Element**: A reference to the [Data
      Element](index.md) being used, via `ekg-data-element:dataElement`.
    - **Usage Type**: One of `story:StoryInput`,
      `story:StoryOutput`, or `story:StoryDependent`.

    ### Ownership
    - **Owned by Story**: A Story Data Element Usage is part of one
      Story.
      If the Story is deleted, its usages are deleted too.
