---
description: >-
  A business or technical expression of a Data Element, such
  as a business term, code identifier, query variable, schema
  resource or shape.
keywords:
  - data element manifestation
  - manifestation
  - business term
  - technical manifestation
  - data element term
  - EKG method
  - enterprise knowledge graph
schema_type: "Article"
---

# Data Element manifestation

<!--summary-start-->

_A business or technical expression of a Data Element in
language, code, data, metadata or schemas_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is a data element manifestation?

    A **Data Element Manifestation** is a visible form of a
    [Data Element](../concept/index.md).
    Data Elements are about meaning. Manifestations are how that meaning
    shows up.

    A Data Element can have many manifestations:

    - business names, synonyms, and abbreviations
    - labels used in documentation or user interfaces
    - report column names and spreadsheet headers
    - API field names and parameter names
    - ontology terms and validation shapes

    The same Data Element can be reused across contexts. Its
    manifestations give that shared meaning observable forms in
    different languages and systems.

    ## Business terms and technical manifestations

    Manifestations come in two broad groups:

    - **[Business Terms](business-term.md)** are human-facing
      manifestations used in conversations, documentation, UI, and
      policies.
    - **[Technical Manifestations](technical-term.md)** are
      machine-facing manifestations in code, queries, schemas,
      ontologies, shapes, APIs, and source repositories.

    Treat both as manifestations because both need to be linked back
    to the Data Element.

=== "Data & Tech Audience"

    ## Expressions of a shared meaning

    A manifestation expresses a Data Element in a particular form.
    It can be:

    - a preferred business phrase
    - an abbreviation or synonym
    - a JavaScript, Python, SQL, SPARQL, or Cypher identifier
    - an API path parameter or query parameter
    - an OWL class, OWL property, or OWL axiom
    - a SHACL shape or property shape
    - a SKOS concept or concept scheme

    This lets the Knowledge Graph connect human language and technical
    artifacts back to the same Data Element without putting
    schema-specific claims directly on the Data Element.

    A `ManifestationOccurrence` records evidence that a manifestation
    appears at a particular source location. Several occurrences can
    refer to the same manifestation.

    ## Discovering manifestations

    Manifestations can be created manually, but many can be discovered
    by scanning repositories and data artifacts:

    - source code
    - SQL, SPARQL, Cypher, and GQL statements
    - RDF, OWL, SHACL, and SKOS files
    - API specifications
    - CSV files and database schemas

    Each detected occurrence can point at the manifestation it
    observed, including repository, file path, line, column, commit,
    and language or format.

    ## Preferred manifestation

    Data Elements do not need to carry their own display labels.
    Instead, a Data Element can point at a preferred Business Term.
    Technical roles
    can also have preferred manifestations, such as the preferred API
    parameter or preferred SPARQL placeholder.

=== "Ontology"

    --8<-- "fragment/uctm-diagram-term.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### DataElementManifestation

    - **Opaque universally unique identifier**
        - A manifestation should have an opaque, universally unique
          identifier.
        - Prefer a random identifier such as UUIDv4, represented as
          a URI:
          `urn:uuid:550e8400-e29b-41d4-a716-446655440000`

    - **Belongs to a Data Element**
        - A `DataElement` links to its manifestations through
          `ekg-data-element:manifestation`.
        - A Data Element can have zero or more manifestations.
        - The same real-world token may appear as separate
          manifestations when two Data Elements intentionally do not
          mean
          the same thing.

    - **Manifestation kind**
        - A manifestation should state its kind, such as
          `BusinessTerm`, `TechnicalManifestation`,
          `OWLClassManifestation`, `SHACLShapeManifestation`,
          `SQLColumnManifestation`, or
          `JavaScriptIdentifierManifestation`.

    ### Optional but useful facts

    - **Literal form**: exact string, label, slug, variable, or token.
    - **Resource form**: RDF IRI for an OWL, SHACL, SKOS, SQL, or
      other schema resource.
    - **Language**: natural language tag for business terms.
    - **System or artifact**: where the manifestation appears.
    - **Provenance**: who introduced it, when, and why.

    ### Optional source occurrence facts

    When a manifestation is discovered in code or data, record a
    `ManifestationOccurrence` linked through `occurrenceOf` and
    capture where it came from:

    - **Repository URL**
    - **File path**
    - **Line and column**
    - **Commit, tag, or revision**
    - **Language or format**
    - **Locator URL**
