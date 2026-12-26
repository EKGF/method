---
description: >-
  The rules and vocabularies that the data of a Use Case, and of every
  Use Case beneath it, is held to.
keywords:
  - application profile
  - use case
  - data quality
  - inheritance
  - EKG method
schema_type: "Article"
---

# Application Profile

<!--summary-start-->

_The rules and vocabularies that the data of a Use Case, and of every
Use Case beneath it, is held to_

<!--summary-end-->

=== "Business & Management Audience"

    ## What is an Application Profile?

    An **Application Profile** says what good data looks like for one
    purpose: which terms to use, and which facts must be there. For
    example, a profile can say that every dataset needs a title and an
    owner.

    You link a profile to a [Use Case](index.md). It then applies to
    that Use Case and to every Use Case beneath it in the
    [Use Case Tree](../use-case-tree.md).

    ## Example

    Banking contains Lending, and Lending contains Loan Approval:

    | Use Case | States | Inherits |
    | --- | --- | --- |
    | Banking | Data Catalog Profile | |
    | Lending | Credit Data Profile | Data Catalog Profile |
    | Loan Approval | | Data Catalog Profile, Credit Data Profile |

    Nobody has to tell the Loan Approval team about the Data Catalog
    Profile. It applies because Loan Approval is a part of Banking.

    ## Why it Matters

    - **State a rule once**: A rule for all of Banking is in one place,
      not in every Use Case.
    - **Nothing is forgotten**: A new Use Case follows the profiles of
      its place in the tree from the first day.
    - **Clear ownership**: You can see which Use Case asks for a rule.

    ## Where to State a Profile

    - **State it on the highest Use Case that it is true for**, and do
      not repeat it beneath.
    - **Choose a business area**, such as Banking. A company is not a
      Use Case.
    - **Do not try to replace a profile from above.** Profiles add up.
      If a rule does not fit every Use Case beneath, state the profile
      lower in the tree.

=== "Data & Tech Audience"

    ## How Inheritance Works

    The profiles of a Use Case are those that it states and those that
    any Use Case above it states, at any depth.

    - Only `partOf` passes profiles on. A Use Case that is `usedIn`
      another keeps the profiles of its own place in the tree.
    - The inherited profiles are not stored. A query finds them, so a
      Use Case that moves in the tree has the right profiles at once.
    - A profile says what the data is held to. It does not prove that
      the data passes. Check that with the rules of the profile, for
      example in SHACL.

    ## Profiles and Standards

    | Link | Says | Inherited |
    | --- | --- | --- |
    | Application Profile | The data of the Use Case is held to this profile | Yes |
    | Conforms to | The Use Case itself conforms to a standard | No |

    A profile is often based on a standard. For example, a Data Catalog
    Profile adds rules to
    [DCAT](https://www.w3.org/TR/vocab-dcat-3/). The profile itself
    names that standard, so the Use Case does not have to.

=== "Ontology"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        The link is in the EKGF
        [Artifact Governance Ontology](https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-artifact-governance.ttl).
        A profile is described with the W3C
        [Profiles Vocabulary](https://www.w3.org/TR/dx-prof/).

    | Term | Meaning |
    | --- | --- |
    | `artgov:applicationProfile` | from a Use Case to a profile that applies to it and to every Use Case beneath it |
    | `prof:Profile` | the class of the profile |
    | `prof:isProfileOf` | what the profile is based on |
    | `prof:hasResource` | the files of the profile, such as its SHACL shapes |
    | `dcterms:conformsTo` | a standard that the Use Case itself conforms to; not inherited |

    ## Example

    ```turtle
    @prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
    @prefix artgov: <https://ekgf.org/ontology/artifact-governance#> .
    @prefix prof: <http://www.w3.org/ns/dx/prof/> .
    @prefix use-case: <https://ekgf.org/ontology/use-case#> .
    @prefix ex: <https://example.org/> .

    ex:DataCatalogProfile a prof:Profile ;
        rdfs:label "Data Catalog Profile"@en ;
        prof:isProfileOf <https://www.w3.org/TR/vocab-dcat-3/> .

    ex:CreditDataProfile a prof:Profile ;
        rdfs:label "Credit Data Profile"@en .

    ex:Banking a use-case:UseCase ;
        rdfs:label "Banking"@en ;
        artgov:applicationProfile ex:DataCatalogProfile .

    ex:Lending a use-case:UseCase ;
        rdfs:label "Lending"@en ;
        use-case:partOf ex:Banking ;
        artgov:applicationProfile ex:CreditDataProfile .

    ex:LoanApproval a use-case:UseCase ;
        rdfs:label "Loan Approval"@en ;
        use-case:partOf ex:Lending .
    ```

    This query finds the profiles of every Use Case, and the Use Case
    that states each one:

    ```sparql
    PREFIX artgov: <https://ekgf.org/ontology/artifact-governance#>
    PREFIX use-case: <https://ekgf.org/ontology/use-case#>

    SELECT DISTINCT ?useCase ?profile ?statedBy WHERE {
        ?useCase a use-case:UseCase ;
            use-case:partOf* ?statedBy .
        ?statedBy artgov:applicationProfile ?profile .
    }
    ```

    For Loan Approval it finds the Data Catalog Profile, stated by
    Banking, and the Credit Data Profile, stated by Lending.
