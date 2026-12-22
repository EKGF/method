---
author: Jacobus Geluk
title: Why AI agents and organizations fail without shared context
description: >-
  Marcel Fröhlich on why AI agents and organizations fail without
  shared context, and how a use-case-driven enterprise knowledge
  graph fixes it. Key points and link.
date_published: "2026-12-22"
keywords:
  - Marcel Fröhlich
  - AI agents shared context
  - LLM agent failure modes
  - enterprise knowledge graph
  - ontology governance
  - use case driven ontology
  - SHACL validation
  - Use Case Tree Method
schema_type: Article
---

# Why AI agents and organizations fail without shared context

AI agents make changes that look right and break something elsewhere.
Companies have done the same for decades. In _Missing Context, Excess
Process: Two Failure Modes, One Method_, Marcel Fröhlich explains why
both happen, and why an [Enterprise Knowledge Graph](ekg.md) built
from [use cases](../concept/use-case/index.md) is the way out.

**[Read Marcel's full article on LinkedIn][article]**
(published 14 December 2026)

## About Marcel Fröhlich

<!-- markdownlint-disable MD013 -->

| | Director Services at eccenca, co-chair of the EKGF |
| --- | --- |
| ![Portrait of Marcel Fröhlich, Director Services at eccenca and EKGF co-chair](../assets/marcel-froehlich.png)<br>Photo: Sebastian Tramp / eccenca | Marcel has led customer projects and consulting at [eccenca](https://eccenca.com/) since 2013, including knowledge graph work for Nokia, Bosch and Siemens. He co-chairs the [EKGF](https://ekgf.org/team/) and the Enterprise Knowledge Graph Platform Task Force at the Object Management Group.<br><br>Before eccenca he founded the user experience startup relevantive in Berlin and spent ten years in management at T-Systems International. He holds a degree in computer science (Tübingen and VU Amsterdam) and an MBA from ESB Reutlingen.<br><br>[Follow Marcel on LinkedIn](https://www.linkedin.com/in/marcel-fr%C3%B6hlich-648a043/) |

<!-- markdownlint-enable MD013 -->

## Two ways to fail

- **Acting without context** — Each decision makes sense locally, but
  the whole does not fit together. An agent fixes one call and breaks
  the interface. A team builds what another team already has.
- **Process without purpose** — Every step is performed and every
  report is written, but no decision changes.

Together they are worse: the visible process makes a poorly informed
conclusion look sound. More process does not help, and neither does
more speed. What is missing is context that everyone can share and
check:

> Process is what coordination looks like without shared state; a
> knowledge graph provides the shared state itself.
>
> — Marcel Fröhlich

## Marcel's main points

1. **Every part of an ontology needs a use case.** Each element must
   say which use cases it serves. When none are left, it goes.
2. **Share only what a second use case needs.** The common core grows
   out of delivered use cases instead of a big up-front model.
3. **Use checks that can fail.** Changes arrive as proposals. The
   graph shows which use cases are affected, and SHACL shapes block a
   breaking change before it ships.
4. **Ontologies are agreements, not artifacts.** AI can draft one
   faster than any committee, but only stakeholders can commit to it.
5. **AI agents change the economics.** They make a knowledge graph
   much cheaper to keep up to date, which is where many earlier
   initiatives failed.

The test he proposes for any knowledge graph is one question: "does
it change decisions at the boundaries?"

## How this relates to the Use Case Tree Method

Marcel names the Use Case Tree Method as the place where this way of
working is publicly codified. To put his points into practice, start
here:

- **[Use Case Tree](../concept/use-case-tree.md)** — Connect strategic
  objectives to the use cases that justify every part of the model
- **[Avoid boiling the ocean](../objective/avoid-boiling-the-ocean.md)**
  — Deliver one use case at a time instead of modeling everything first
- **[Enable reuse](../objective/enable-reuse.md)** — Let each use case
  build on the ones before it
- **[Ontology](../concept/ontology.md)** — Give demand and supply a
  common language
- **[Continuous testing](../concept/story/continuous-testing.md)** —
  Keep checking that the graph does what its users need

## Read the full article

Marcel's article closes with a disclosed reference to eccenca's own
product. The argument itself does not depend on any vendor.

**[Read "Missing Context, Excess Process" on LinkedIn][article]**

[article]: https://www.linkedin.com/pulse/missing-context-excess-process-two-failure-modes-one-method-fr%C3%B6hlich-fbz5e/
