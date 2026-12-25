---
title: Story Stereotype
description: >-
  An optional classification of a story by its primary purpose: Query,
  Update, Transformation Rule, Validation Rule, or one that your
  organization defines itself.
keywords:
  - story stereotype
  - user story
  - query
  - update
  - transformation rule
  - validation rule
  - EKG method
  - enterprise knowledge graph
authors:
  - Jacobus Geluk
date: 2026-12-23
schema_type: "Article"
---

# Story Stereotype

<!--summary-start-->

_An optional classification of a story by its primary purpose, such as
Query, Update, Transformation Rule or Validation Rule_

<!--summary-end-->

## What Is a Story Stereotype?

A **Story Stereotype** says what a [Story](index.md) is mainly for.
Does it look something up, change something, derive something, or check
something?

- **It is optional.** A Story without a stereotype is a perfectly
  valid Story. Nothing is assumed about its purpose.
- **A Story has at most one.** If a Story does several things, choose
  its primary purpose.
- **It is never inferred.** A Story only has the stereotype that
  someone gave it.
- **It is a label, not a kind of Story.** Many Stories can share the
  same stereotype, and each of them remains simply a Story.

## Why Use Stereotypes?

1. **Communication** — Everyone can see at a glance whether a Story
   answers a question, makes a change or applies a rule.

2. **Organization** — You can group and filter the Stories of a
   [Use Case](../use-case/index.md) by purpose, for example to list
   all its validation rules.

3. **Clarity** — Choosing one primary purpose makes you think about
   what the Story is really for.

## Built-In Stereotypes

The EKGF [Story Ontology][story-ontology] defines four stereotypes.

### Query

The Story retrieves or presents information.

> _As a Librarian, I want to see which books are overdue, so that I
> can achieve Operational Efficiency_

### Update

The Story applies a change to data that someone explicitly asked for.

> _As a Member, I want to change my postal address, so that I can
> achieve Customer Satisfaction_

### Transformation Rule

The Story derives or transforms data according to a rule.

> _As a Billing Clerk, I want to calculate the total of each order
> from its order lines, so that I can achieve Customer Trust_

This Story also has to retrieve the order lines, but that is not its
primary purpose. It is a Transformation Rule, not a Query.

### Validation Rule

The Story assesses data against requirements, and reports whether the
data conforms or what is wrong with it.

> _As a Data Steward, I want to find the suppliers without a valid
> country code, so that I can achieve Regulatory Compliance_

## Defining Your Own

The four built-in stereotypes are a starting point, not a closed list.
If none of them fits, define your own. Each stereotype needs:

- **An identifier** — an IRI of your own
- **A label** — the name that people see
- **A definition** — a meaningful description of the purpose, so that
  everyone uses the stereotype in the same way

For example, an organization that often compares sources could define
"Reconciliation": identifies and explains differences between source
records.

Do not use a second stereotype to describe a secondary activity of a
Story. Choose the one that fits best, or leave it out.

## Purpose, Not Implementation

A stereotype says what a Story is **for**. A
[Story Implementation](implementation.md) says how it is
**delivered**. The two are independent:

- A **Validation Rule** can be implemented with a query, an API or
  SHACL constraints.
- A **Transformation Rule** can be implemented with a pipeline, a
  query or a rule engine.

So the word "Query" does not choose a query language, and the word
"Rule" does not choose a rule engine. A Story can also have several
implementations, or none yet, and keep the same stereotype.

It works the same way in the other direction: do not derive the
stereotype from the technology that happens to be used.

## Ontology

--8<-- "fragment/uctm-diagram-story-stereotype.md"

A Story refers to its stereotype with `story:hasStereoType`. The
built-in stereotypes are individuals of the class
`story:StoryStereoType`:

| Stereotype | Individual |
| --- | --- |
| Query | `story:StoryStereoTypeQuery` |
| Update | `story:StoryStereoTypeUpdate` |
| Transformation Rule | `story:StoryStereoTypeTransformationRule` |
| Validation Rule | `story:StoryStereoTypeValidationRule` |

This example has one Story with a built-in stereotype, and one with a
stereotype that the organization defined itself:

```turtle
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix story: <https://ekgf.org/ontology/story#> .
@prefix use-case: <https://ekgf.org/ontology/use-case#> .
@prefix ex: <https://example.org/> .

ex:SupplierManagement a use-case:UseCase ;
    rdfs:label "Supplier Management"@en .

ex:CheckCountryCodes a story:Story ;
    rdfs:label "Check supplier country codes"@en ;
    story:partOfUseCase ex:SupplierManagement ;
    story:hasStereoType story:StoryStereoTypeValidationRule .

ex:Reconciliation a story:StoryStereoType ;
    rdfs:label "Reconciliation"@en ;
    rdfs:comment "Identifies and explains differences between source records."@en .

ex:CompareSupplierLists a story:Story ;
    rdfs:label "Compare supplier lists"@en ;
    story:partOfUseCase ex:SupplierManagement ;
    story:hasStereoType ex:Reconciliation .
```

The ontology also has SHACL shapes. They check that a Story has at
most one stereotype, and that every stereotype has an IRI, a label and
a definition. For all details, see the
[guide to story stereotypes][stereotype-guide] of the EKGF ontologies.

## See Also

- [Story](index.md) — The base concept
- [Story Implementation](implementation.md) — How a story is delivered
- [Use Case Stereotype](../use-case/use-case-stereotype.md) —
  Categorizing use cases
- [Outcome Stereotype](../outcome/outcome-stereotype.md) —
  Categorizing outcomes
- [Story Ontology][story-ontology] — The definitions in the EKGF
  ontologies

[story-ontology]: https://github.com/EKGF/ekg-ontologies/blob/main/ekgf-story.ttl
[stereotype-guide]: https://github.com/EKGF/ekg-ontologies/blob/main/docs/story-stereotypes.md
