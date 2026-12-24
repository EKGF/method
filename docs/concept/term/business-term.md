---
description: >-
  A human-facing Data Element Manifestation used in conversations,
  documentation, user interfaces, policies, glossaries, and
  governance.
keywords:
  - business term
  - data element manifestation
  - glossary
  - vocabulary
  - EKG method
schema_type: "Article"
---

# Business term

<!--summary-start-->

_A human-facing Data Element Manifestation used in conversations,
documentation, user interfaces, policies, and governance_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is a business term?

    A **Business Term** is a human-facing [Data Element
    Manifestation](index.md). It is how people speak about a [Data
    Element](../concept/index.md).

    Multiple Business Terms can point to one Data Element wherever their
    meanings agree. For example, "Customer identifier" and "Customer ID"
    can name the same Data Element across sales, service and billing. A
    change of language or use case does not require a new Data Element.
    Matching words alone do not establish that their meanings agree.

    ## Key characteristics

    - **User-facing**: used in documentation, policies, UI, and
      conversation.
    - **Context-specific**: a term may mean different things in
      different contexts.
    - **Governable**: business owners can decide whether two terms
      really mean the same Data Element.
    - **Mergeable**: Data Elements can be merged later when owners agree
      that they mean the same thing.

    ## Examples

    - "Customer"
    - "Counterparty"
    - "Risk Position"
    - "Beneficial Owner"

=== "Data & Tech Audience"

    ## Business terms as manifestations

    A Business Term is a specialization of
    `ekg-data-element:DataElementManifestation`.
    It carries human-readable lexical forms such as:

    - preferred label
    - synonym
    - abbreviation
    - singular form
    - plural form
    - short UI label

    `ekg-data-element:preferredBusinessTerm` links the Data Element
    to the Business Term that supplies its preferred display label.

=== "Ontology"

    --8<-- "fragment/uctm-diagram-business-term.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### BusinessTerm

    - **Subclass of DataElementManifestation**
        - All manifestation facts apply here.
    - **Language**
        - A natural language tag should be used when the form is
          language-specific.
    - **Lexical form**
        - Use a label or value for the exact business-facing text.
    - **Preferred role**
        - A Data Element can mark one Business Term as its preferred
          business-facing manifestation in a given context.
