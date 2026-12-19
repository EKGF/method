"""Keep the Method's use case relationships on the EKGF ontology names."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
DIAGRAMS = DOCS / "diagrams" / "src"
RETIRED = re.compile(
    r"isPartOf|isUsedIn|is-part-of|is-used-in|use-case:ownsConceptSet|usecase:stereotype"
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


def test_persona_involvement_has_a_page_and_a_diagram() -> None:
    name = "use-case-involvement"
    assert f"{name}.md" in (DOCS / "concept/persona/.pages.yaml").read_text()
    assert "must have an IRI" in words(f"concept/persona/{name}.md")
    assert (DIAGRAMS / f"uctm-{name}.puml").exists()
    project = (ROOT / ".grapharch/project.ttl").read_text()
    assert project.count(f"<urn:method:diagram:uctm-{name}>") == 2
