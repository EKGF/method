---
description: >-
  A reusable, shared meaning of a piece of data, simple or
  compound, independently of its business or technical
  manifestations.
keywords:
  - data element
  - data element concept
  - ISO/IEC 11179
  - domain data element
  - business data element
  - semantic model
  - EKG method
  - enterprise knowledge graph
schema_type: "Article"
---

# Data Element

<!--summary-start-->

_A reusable, shared meaning of a piece of data, simple or
compound, independently of its particular business
or technical manifestations_

<!--summary-end-->

=== "Business & Management Audience"

    ## What Is a Data Element?

    For every given [Use Case](../use-case/index.md), we want to start with
    capturing the data elements and manifestations that the user or
    "the business" uses or wants to use.

    A **Data Element** identifies a shared meaning. Reuse that Data
    Element wherever the
    same meaning applies, across use cases, languages and systems.
    It can describe a single piece of data, such as a customer
    identifier, or a compound construct, such as a whole customer
    record.

    Users and code encounter it through
    [Data Element Manifestations](../term/index.md): business names,
    synonyms, abbreviations, API parameters, query variables,
    ontology terms, shapes and taxonomy entries. For example,
    "Customer identifier", `?customerId` in SPARQL and `customer_id`
    in Python can express the same Data Element.

    A Data Element is not inherently tied to one context. Separate
    Data Elements can be created where needed, but reuse is the intended
    practice. Independently created Data Elements may later be merged
    when their owners establish that they mean the same thing.

    ## Why Data Elements Matter

    Data Elements ensure that:

    - **Business language is preserved** — We capture terms as the
      business uses them, not as some external standard defines them
    - **Semantic meaning is enabled** — Data Elements link to technical
      manifestations that point at ontologies, shapes, taxonomies,
      code, and data
    - **Consistency is maintained** — The same data element can be
      reused
      across multiple use cases
    - **Interoperability is achieved** — Data Elements can map to
      multiple ontologies, enabling integration across systems

    !!! tip "Start with business language"

        Don't worry about ontologies in the early stages.
        Focus on capturing what the business calls things and what
        those things mean in their context.

    ## Data Element Vocabulary

    Data Elements are organized into **[Data Element
    Vocabularies](concept-vocabulary.md)**---collections of related data
    elements that share a common context or domain.

    Most data elements and manifestations will be pre-defined in all
    kinds of vocabularies. For brand-new use cases in a new domain, data
    elements and their manifestations may have to be created.

    Each Use Case can have its own vocabulary of data elements, but it
    can also inherit or borrow data elements from higher-level or
    related use
    cases in the [Use Case Tree](../use-case-tree.md).
    This enables reuse and consistency across the enterprise.

    For more information about how vocabularies are organized and
    managed, see [Data Element Vocabulary](concept-vocabulary.md).

    ## Evolution and Refinement

    As the use case evolves and the understanding of the domain
    becomes clearer, it may be necessary to:

    - **Adjust data elements** — Better reflect the reality of the
      domain
    - **Map to ontologies** — Link data elements to more appropriate
      ontology terms, shapes, taxonomies, or other technical
      manifestations to ensure consistency and interoperability
      across the enterprise

    In either case, the important thing is to ensure that the
    captured data elements and manifestations accurately reflect the
    reality of the domain and the needs of the stakeholders.

=== "Data & Tech Audience"

    ## What Is a Data Element in the Use Case Tree Method?

    The formal class is `ekg-data-element:DataElement` in the [EKGF Data
    Element
    Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-data-element.ttl).

    The Data Element identifies the shared meaning. Its manifestations
    and graph relationships express and describe that meaning.
    Business terms, technical identifiers, ontology resources,
    SHACL shapes and taxonomy entries are represented through
    Data Element Manifestations. A `ManifestationOccurrence` records a
    particular sighting of a manifestation in a source.

    ## Relationship to ISO/IEC 11179

    ISO/IEC 11179 uses the term "data element" differently. If you
    know that standard, this table maps the terms:

    | Use Case Tree Method | ISO/IEC 11179 |
    | --- | --- |
    | Data Element: the shared meaning | data element concept |
    | Data Element Manifestation: one way to write or store it | data element |

    In [ISO/IEC 11179-31:2023](https://www.iso.org/standard/78925.html),
    a data element combines a meaning with one representation, such
    as a datatype and a format. The meaning alone is the data element
    concept (section 3.25). The Method gives the meaning the simple
    name, because that is what people talk about, and calls each
    representation a manifestation.

    Our scope is also broader. The ISO model associates a data element
    concept with an object class and a property, such as Customer and
    Identifier. A Data Element can also be a compound data construct,
    such as a whole customer record, so an entire OWL class or SHACL
    shape can be one of its manifestations. We therefore do not claim
    formal equivalence to the ISO model.

    A Data Element has no `skos:Concept` superclass. SKOS resources
    can be linked through `SKOSConceptManifestation` or
    `SKOSConceptSchemeManifestation` resources.

    ## The Data Element Lifecycle

    ### Initial Capture

    At the initial stages of a use case, the focus should be on
    capturing the language of the users in their domain, which may not
    necessarily involve discussing ontologies.
    The main goal is to gather requirements and understand the
    problem context, as well as the terms and data elements used by the
    users.

    !!! tip "Business-first approach"

        Start with what the business calls things, not what some
        ontology says they should be called.
        The business owns its use cases and should recognize them
        throughout their lifecycle.

    ### Mapping to ontologies and shapes

    Later in the use case's lifecycle, once the problem is well
    understood, the relevant ontologies, shapes, and taxonomies can be
    mapped to manifestations of the data elements captured earlier.
    This allows for better integration of the use case with the
    overall EKG ecosystem.

    !!! note "Implementation Detail"
        The Data Element links to an OWL or SHACL manifestation; the
        manifestation points at the ontology resource or shape. Several
        use cases can reuse the same Data Element while selecting
        the manifestations appropriate to their implementations.

    ### Refinement and Evolution

    As the use case evolves and the understanding of the domain
    becomes clearer, it may be necessary to:

    - **Adjust captured data elements** — Better reflect the reality of
      the domain
    - **Map to appropriate ontologies** — Link to more appropriate
      ontology resources, shapes, taxonomies, or other technical
      manifestations to ensure consistency and interoperability
      across the enterprise

    ## Manifestation types

    Data Elements do not need a class/property/shape subtype hierarchy.
    Their manifestations carry that detail:

    - **Business Terms** represent names, synonyms, and abbreviations.
    - **Technical Manifestations** represent API parameters, code
      identifiers, query variables, tables, and columns.
    - **OWL Manifestations** represent classes, properties,
      individuals, and axioms.
    - **SHACL Manifestations** represent node shapes and property
      shapes.
    - **SKOS Manifestations** represent concepts and concept schemes.

    ## Shared meaning across manifestations

    Data Elements connect Business Terms and Technical Manifestations
    across programs, apps, systems, statements, ontologies and data.

    !!! tip "Reuse across contexts"

        In the distributed EKG architecture, Stories can share a
        Data Element while using different technical manifestations.
        Exploratory and production use cases can reuse the same
        meaning at different stages of implementation.

        See [Distributed EKG Architecture](../../article/distributed-ekg.md)
        for more on this approach.

    **Example:**

    A customer-identifier Data Element can appear in different forms:

    - On forms as "Customer identifier" or "Customer ID"
    - In Python code as `customer_id`
    - In SPARQL statements as `?customerId`
    - In database schemas as `customer_id`
    - In API parameters as `customerId`

    These manifestations can link to the same Data Element wherever that
    meaning is reused. Matching names alone do not establish that
    two manifestations express the same meaning.

    A Data Element for the whole Customer construct can likewise have an
    OWL class and a SHACL shape as technical manifestations. Those
    manifestations link to the class or shape through
    `manifestationResource`.

    ## Relationship to Ontologies

    Data Elements serve as a bridge between:

    - **Local business terminology** — The language used within a
      specific use case or domain
    - **Technical manifestations** — How data elements appear in code,
      databases, APIs, forms, and other systems
    - **Standard ontologies** — Formal semantic models that enable
      interoperability and reasoning

    This multi-faceted nature allows the EKG to:

    - Address "the business" with their language
    - Integrate with technical systems using their terminology
    - Keep backend EKG models generic and linked to appropriate
      ontologies
    - Model semantic conundrums (e.g., different terms for the same
      data element, same term for different data elements)

    ## Reuse and Inheritance

    Data Elements follow the same reuse patterns as other elements in
    the
    Use Case Tree Method:

    - **Reuse first** — Use an existing Data Element wherever its
      meaning fits, even when a different name or technical form is
      needed
    - **Inheritance** — Lower-level use cases inherit data elements from
      parent use cases in the Use Case Tree
    - **Borrowing** — Use cases can reference data elements from related
      use cases
    - **New definitions** — Create a separate Data Element when needed;
      a new context alone does not require one
    - **Reconciliation** — Owners can merge independently created
      Data Elements when they establish that their meanings are the same

    This ensures that data elements are not duplicated unnecessarily and
    that the EKG maintains semantic consistency across the enterprise.

    ## Relationship to Other Concepts

    Data Elements are fundamental building blocks that relate to:

    - **[Use Cases](../use-case/index.md)** — Each use case has a vocabulary
      of data elements
    - **[Personas](../persona/index.md)** — Personas interact with
      Stories using the business manifestations of their Data Elements
    - **[Stories](../story/index.md)** — Stories reference domain data
      elements
      that need to be understood and modeled
    - **[Ontologies](../ontology.md)** — Data Elements link through
      manifestations to ontology classes, properties, axioms, and
      shapes

=== "Ontology"

    <span id="ontology"></span>

    --8<-- "fragment/uctm-diagram-concept.md"

    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### DataElement

    The class IRI is `ekg-data-element:DataElement`, where the
    `ekg-data-element` namespace is
    `https://ekgf.org/ontology/data-element#`.

    - **Opaque universally unique identifier**
        - A Data Element must have an **opaque**, **universally unique**
          identifier.
        - Prefer a random identifier such as **UUIDv4**.
        - Represent it as a URI, for example:
          `urn:uuid:550e8400-e29b-41d4-a716-446655440000`

    - **Slug**
        - A Data Element should have a kebab-cased slug.
        - Slug uniqueness cannot be guaranteed, but it can be used as a convenient alternative
          identifier next to the real identifier (with lookup/search).
        - Do **not** use the slug as a foreign key in the Knowledge Graph itself; use the real
          identifier for references.

    - **Preferred Business Term**
        - A Data Element does not need a traditional label such as
          `skos:prefLabel` or `rdfs:label`.
        - Instead, it can link to a preferred **BusinessTerm**.
        - Learn more in
          [Data Element Manifestation](../term/index.md).

    - **Definition**
        - Describe the shared meaning through business-facing
          manifestations and graph relationships.
        - The meaning can be reused across contexts.

    - **Zero or more manifestations**
        - A Data Element can have zero or more
          `DataElementManifestation` resources.
        - Manifestations may include spellings, abbreviations,
          synonyms, variables, columns, ontology resources, shapes,
          and taxonomy entries.
        - Source sightings are `ManifestationOccurrence` resources
          linked to manifestations through `occurrenceOf`.
        - A Data Element can be identified before its manifestations are
          discovered or curated.
        - Learn more in
          [Data Element Manifestation](../term/index.md).

    - **Contained in a Data Element Vocabulary**
        - A Data Element Vocabulary is represented by `DataElementSet`.
        - `inDataElementSet` links a Data Element to a set. Membership
          does not make its meaning local to that vocabulary.
        - A Use Case can relate to Data Element Vocabularies via
          relationship-objects:
            - it can **reference** an external vocabulary and/or
            - **own** a private vocabulary.

    - **Mapping to ontologies (optional)**
        - A Data Element can link to OWL, SHACL, SKOS, SQL, and source
          artifacts through Technical Manifestations.
        - The manifestation carries the resource or literal value and
          its occurrences record source provenance.

    - **Used by Stories and Workflows**
        - Stories use Data Elements as **input**, **output**, and
          **dependent** data elements.
        - Workflows use Data Elements through the Stories they
          orchestrate
          and the vocabulary of the Use Case.

    ### Renamed terms

    Earlier versions called a Data Element a Data Element Concept, or
    Concept for short. Replace the old names in RDF, queries, shapes
    and code. There are no compatibility aliases.

    | Old name | New name |
    | --- | --- |
    | `https://ekgf.org/ontology/concept#` | `https://ekgf.org/ontology/data-element#` |
    | `DataElementConcept` | `DataElement` |
    | `ConceptManifestation` | `DataElementManifestation` |
    | `ConceptSet` | `DataElementSet` |
    | `hasConcept` | `dataElement` |
    | `hasManifestation` | `manifestation` |
    | `story:hasConceptUsage` | `story:dataElementUsage` |
