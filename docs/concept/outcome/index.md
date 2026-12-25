---
description: >-
  The specific result or benefit that an organization expects to
  achieve from a Use Case, providing the 'why' behind every business
  requirement. Learn how outcomes drive business value in the Use Case
  Tree Method.
keywords:
  - outcome
  - business outcome
  - use case outcome
  - EKG method
  - enterprise knowledge graph
schema_type: "Article"
---

# Outcome

<!--summary-start-->

_The specific result or benefit that an organization expects to
achieve from a Use Case, providing the "why" behind every business
requirement_

<!--summary-end-->

=== "Business & Management Audience"

    ## What Is an Outcome?

    A **business outcome** is the specific result or benefit that an
    organization expects to achieve from a particular [Use
    Case](../use-case/index.md). It is the reason why the use case exists
    and what it aims to accomplish.

    Outcomes answer the fundamental question: **"Why are we doing
    this?"** They provide the business justification for investing
    time, resources, and effort into a use case.

    ## Why Outcomes Matter

    Outcomes ensure that:

    - **Purpose is clear** — Everyone understands why the use case
      exists and what it's trying to achieve
    - **Alignment is maintained** — Use cases contribute to broader
      strategy and objectives
    - **Success can be measured** — Outcomes provide criteria for
      evaluating effectiveness
    - **Value is demonstrated** — Clear outcomes show how use cases
      contribute to organizational success

    !!! tip "Start with outcomes"

        Before defining what a use case does, understand why it
        exists. The outcome defines success and guides all decisions
        about implementation.

    ## Outcome Characteristics

    Business outcomes can vary depending on the use case and the
    organization's goals, but they should always:

    - **Align with strategy** — Support the broader strategy and
      objectives of the enterprise
    - **Be measurable** — Provide clear criteria for success
    - **Be achievable** — Realistic given available resources and
      constraints
    - **Be valuable** — Deliver meaningful benefit to the
      organization

    ## Examples

    Examples of business outcomes include:

    - **Risk Mitigation** — "Find and address risks before they
      become problems"
    - **Operational Efficiency** — "Reduce processing time by 50%"
    - **Regulatory Compliance** — "Meet all reporting requirements"
    - **Customer Trust** — "Show that we handle data with care"
    - **Customer Satisfaction** — "Improve customer experience"

    Notice how outcomes appear in [Stories](../story/index.md) as the "why"
    part: "...so that I can achieve Risk Mitigation" or "...so that
    I can achieve Customer Trust." That part is always an Outcome of
    the Use Case of the Story, or of a Use Case above it.

    ## Measuring Outcomes

    Measuring and tracking business outcomes is essential for:

    - **Evaluating effectiveness** — Understanding whether the use
      case is achieving its intended results
    - **Demonstrating value** — Showing how use cases contribute to
      organizational success
    - **Informing decisions** — Providing data for prioritization
      and resource allocation
    - **Continuous improvement** — Identifying opportunities to
      enhance outcomes

    Outcomes should be defined with measurable criteria from the
    start, enabling ongoing evaluation throughout the use case's
    lifecycle.

=== "Data & Tech Audience"

    ## What Is an Outcome in the Use Case Tree Method?

    An **Outcome** represents the business value or benefit that a
    [Use Case](../use-case/index.md) is designed to deliver. It is the "why"
    part of the [Story](../story/index.md) structure: "As a
    [Persona](../persona/index.md), I want to [label of the Story], so
    that I can achieve [Outcome]."

    Outcomes provide the business justification and success criteria
    for use cases, enabling alignment between business needs and
    technical implementation.

    ## Outcome Structure

    Outcomes are expressed in business language and typically follow
    patterns like:

    - **Action-oriented** — "Assess risks early", "Verify every
      stakeholder"
    - **Benefit-focused** — "Reduce processing time", "Improve
      accuracy"
    - **Value-driven** — "Increase revenue", "Ensure compliance"

    The key is that outcomes are expressed in terms the business
    understands and values, not in technical terms.

    ## Outcome Stereotypes

    Outcomes can be categorized using **[Outcome
    Stereotypes](outcome-stereotype.md)** based on their nature or
    purpose. If you want to call an outcome a "Goal", "Objective", or
    "Definition of Done", that's just a stereotype of Outcome.

    Common outcome stereotypes include Goals, Objectives, KPIs,
    Success Criteria, and Key Results.

    For detailed information about outcome stereotypes, see the
    [Outcome Stereotype](outcome-stereotype.md) page.

    ## Relationship to Stories

    Outcomes are the "why" component of Stories. Each Story specifies:

    - **Who** — The Persona who needs the capability
    - **What** — The capability or action needed
    - **Why** — The Outcome (the business benefit or purpose), which
      belongs to the Use Case of the Story or to one above it

    This structure ensures that every requirement is tied to a clear
    business outcome, preventing the implementation of features that
    don't deliver value.

    ## Alignment with Strategy

    Outcomes should align with the broader strategy and objectives of
    the enterprise. This alignment ensures that:

    - **Use cases contribute to strategic goals** — Each use case
      delivers outcomes that support enterprise objectives
    - **Resources are prioritized** — Use cases with outcomes that
      align with strategy receive appropriate priority
    - **Value is maximized** — The EKG delivers capabilities that
      matter to the business

    ## Measuring and Tracking

    Outcomes should be defined with measurable criteria, enabling:

    - **Quantitative measurement** — Metrics that can be tracked
      and reported (e.g., "reduce processing time by 50%")
    - **Qualitative assessment** — Evaluation of quality or
      satisfaction (e.g., "improve customer experience")
    - **Continuous monitoring** — Ongoing evaluation throughout the
      use case lifecycle
    - **Value demonstration** — Clear evidence of contribution to
      organizational success

    The EKG can track outcomes by linking them to metrics, KPIs, and
    other measurement mechanisms, enabling automated reporting and
    analysis.

    ## Relationship to Other Concepts

    Outcomes relate to other core concepts:

    - **[Use Cases](../use-case/index.md)** — Each use case has one or more
      outcomes that define its purpose
    - **[Stories](../story/index.md)** — Stories specify outcomes as the
      "why" component
    - **[Personas](../persona/index.md)** — Outcomes are achieved by
      Personas through Stories
    - **Strategy** — Outcomes align with enterprise strategy and
      objectives

    This integration ensures that outcomes are not abstract goals but
    concrete, measurable results that drive the EKG's value
    proposition.

=== "Ontology"

    --8<-- "fragment/uctm-diagram-outcome.md"

    <span id="ontology"></span>
    ## Facts

    !!! info "About these facts"

        We're not prescribing a full OWL ontology here. These are
        minimal facts you can use to build your own ontology, schema,
        or graph model.

    ### Outcome

    - **Opaque universally unique identifier**
        - An Outcome should have an **opaque**, **universally unique**
          identifier.
        - Prefer a random identifier such as **UUIDv4**, represented
          as a URI:
          `urn:uuid:550e8400-e29b-41d4-a716-446655440000`

    - **Business-friendly name**
        - An Outcome must have a human-readable name expressed in
          business language.

    - **Definition**
        - An Outcome must have a definition explaining the expected
          benefit/result.

    - **Stereotype**
        - An Outcome can have an **[Outcome Stereotype](outcome-stereotype.md)**
          (e.g. KPI, Goal, Objective, Success Criteria, Definition of Done).
        - Stereotypes categorize outcomes without changing the
          underlying “Outcome” concept.

    - **Time horizon (optional)**
        - Outcomes often imply a time horizon (short/mid/long term).
          Capture it explicitly if
          it matters.

    - **Measurability (optional but recommended)**
        - Outcomes should have measurable success criteria where
          possible (metrics, thresholds,
          targets, baselines).

    - **Owned by a Use Case (optional)**
        - Outcomes are often defined/owned by a Use Case, but can be
          referenced by other Use
          Cases (e.g., children).

    - **Use Case ↔ Outcome relationship-object (recommended)**
        - Model the connection between a Use Case and an Outcome via
          an
          **[Outcome Relationship](outcome-relationship.md)** (not
          just a direct link).
        - This supports:
            - **Inheritance**: a child Use Case referencing an Outcome
              defined on a parent Use Case
            - **Contribution mapping**: describing *how* the child
              contributes to that desired Outcome
            - **Local outcomes**: linking to Outcomes owned by the
              current Use Case as well
