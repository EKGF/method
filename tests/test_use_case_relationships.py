"""Keep the Method's use case relationships on the EKGF ontology names."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DIAGRAMS = DOCS / "diagrams" / "src"
RETIRED = re.compile(
    r"isPartOf|isUsedIn|is-part-of|is-used-in|use-case:ownsDataElementSet|usecase:stereotype"
)

# The EKGF ontology terms that the diagrams use. Check a term in
# https://github.com/EKGF/ekg-ontologies before adding it.
ONTOLOGY_TERMS = {
    "ekg-data-element:dataElement",
    "ekg-data-element:manifestation",
    "ekg-data-element:inDataElementSet",
    "ekg-data-element:ownsDataElementSet",
    "ekg-data-element:preferredBusinessTerm",
    "outcome:stereotype",
    "outcome:targetOutcome",
    "outcome:useCase",
    "owl:imports",
    "persona:involvedPersona",
    "persona:isSubPersonaOf",
    "persona:partOfUseCase",
    "persona:useCase",
    "sbe:given",
    "sbe:hasScenario",
    "sbe:then",
    "sbe:when",
    "story:contributesTo",
    "story:dataElementUsage",
    "story:hasStereoType",
    "story:implementedBy",
    "story:partOfUseCase",
    "story:playedBy",
    "use-case:hasStereoType",
    "use-case:partOf",
    "use-case:usedIn",
}
REPLACED_CLASSES = re.compile(
    r"StoryConceptRelationship|Story/Concept Relationship|story-concept-relationship"
    r"|StoryTestScenario|\*\*Expectation\*\*|class .Expectation|(?:Outcome|UseCase)Stereotype"
)


def words(page: str) -> str:
    return " ".join((DOCS / page).read_text().split())


@pytest.mark.parametrize(
    "path",
    [*sorted(DOCS.rglob("*.md")), *sorted(DIAGRAMS.glob("*.puml"))],
    ids=lambda path: str(path.relative_to(DOCS)),
)
def test_retired_relationship_names_are_gone(path: Path) -> None:
    assert not RETIRED.findall(path.read_text())


@pytest.mark.parametrize("path", sorted(DOCS.rglob("*.md")), ids=lambda p: p.name)
def test_ontology_links_have_one_direction(path: Path) -> None:
    text = path.read_text()
    assert not re.search(
        r"outcome:outcomeLink|implementationOf|sbe:validates|concept:concept\b"
        r"|the inverse of",
        " ".join(text.split()),
    )


def test_diagram_links_are_ontology_terms_or_plain_words() -> None:
    used = set()
    for path in sorted(DIAGRAMS.glob("*.puml")):
        for line in path.read_text().splitlines():
            link = re.match(r".*(?:--|<\|-).* : (.+)$", line)
            if link:
                used.update(re.findall(r"[\w-]*:\w+", link[1]))
    assert used == ONTOLOGY_TERMS


@pytest.mark.parametrize(
    "path",
    [*sorted(DOCS.rglob("*.md")), *sorted(DIAGRAMS.glob("*.puml"))],
    ids=lambda path: str(path.relative_to(DOCS)),
)
def test_replaced_class_names_are_gone(path: Path) -> None:
    assert not REPLACED_CLASSES.findall(path.read_text())


def test_diagrams_show_exclusive_parts_as_composition() -> None:
    parts = 0
    for path in sorted(DIAGRAMS.glob("*.puml")):
        for line in path.read_text().splitlines():
            if "partOf" in line:
                parts += 1
                assert "*--" in line or "--*" in line, f"{path.name}: {line}"
            if "usedIn" in line:
                assert "*" not in line.replace('"0..*"', ""), f"{path.name}: {line}"
            if re.match(r'Story\b.*[->*]\s*("\S+"\s+)?UseCase\b', line):
                assert "story:partOfUseCase" in line, f"{path.name}: {line}"
    assert parts


def test_story_page_explains_why_a_story_has_one_use_case() -> None:
    text = words("concept/story/relationships.md")
    assert "exactly one Use Case" in text
    assert "Do not clone" in text
    assert "new Use Case" in text


def test_stereotype_page_documents_each_option() -> None:
    text = words("concept/use-case/use-case-stereotype.md")
    for option in (
        "use-case:allowedChildStereoType",
        "use-case:allowedParentStereoType",
        "use-case:canBeRoot",
        "story:canHaveStories",
    ):
        assert option in text


def test_personas_are_owned_and_inherited_without_a_container() -> None:
    for path in [*DOCS.rglob("*.md"), *DIAGRAMS.glob("*.puml")]:
        text = path.read_text()
        assert not re.search(r"persona[- ]?taxonom", text, re.IGNORECASE), path
        if path.parent.name == "persona":
            assert "skos:" not in text, path
    text = words("concept/persona/persona-hierarchy.md")
    assert "plug its own Personas into any part of the tree" in text
    assert "persona:partOfUseCase" in text
    assert "put together at run time" in text


def test_persona_hierarchy_leads_with_stories() -> None:
    text = words("concept/persona/persona-hierarchy.md")
    assert text.index("by playing its [Stories]") < text.index("defined in")
    assert "at least" in text
    diagram = (DIAGRAMS / "uctm-persona-hierarchy.puml").read_text()
    assert "story:playedBy" in diagram
    assert "story:partOfUseCase" in diagram


def test_an_agent_sees_stories_as_tools() -> None:
    for path in (
        "concept/story/index.md",
        "concept/persona/index.md",
        "concept/persona/persona-hierarchy.md",
    ):
        assert "Stories as the Tools it can use" in words(path), path


def test_persona_involvement_has_a_page_and_a_diagram() -> None:
    name = "use-case-involvement"
    assert f"{name}.md" in (DOCS / "concept/persona/.pages.yaml").read_text()
    assert "must have an IRI" in words(f"concept/persona/{name}.md")
    assert (DIAGRAMS / f"uctm-{name}.puml").exists()
    project = (ROOT / ".grapharch/grapharch.ttl").read_text()
    assert project.count(f"<urn:method:diagram:uctm-{name}>") == 2


def test_involvement_is_the_main_link_between_persona_and_use_case() -> None:
    for page in (
        "concept/persona/index.md",
        "concept/persona/use-case-involvement.md",
        "concept/story/relationships.md",
    ):
        assert "main link between" in words(page), page
    text = words("concept/persona/use-case-involvement.md")
    for phrase in (
        "Stakeholders in the Background",
        "asked for an approval",
        "Ownership Is a Different Matter",
        "Each environment can have its own dataset",
        "The data is accepted",
        "each organization decides when they must be resolved".capitalize(),
    ):
        assert phrase in text, phrase
