"""Keep the Method's definitions, examples and diagrams on the same data element model."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
CONCEPT_DOCS = ROOT / "docs" / "concept" / "concept"
DIAGRAMS = ROOT / "docs" / "diagrams" / "src"


def test_data_element_definition_explains_iso_difference_and_broader_scope() -> None:
    text = (CONCEPT_DOCS / "index.md").read_text()
    assert "# Data Element\n" in text
    assert "ekg-data-element:DataElement" in text
    assert "ISO/IEC 11179" in text
    assert "compound data construct" in text
    assert "| data element concept |" in text
    assert "OWL class" in text
    assert "SHACL shape" in text


@pytest.mark.parametrize("name", ["index.md", "concept-vocabulary.md"])
def test_data_elements_are_not_defined_as_inherently_context_specific(name: str) -> None:
    text = " ".join((CONCEPT_DOCS / name).read_text().split()).lower()
    assert "context-specific linking pin" not in text
    assert "data elements are contextual" not in text
    assert "is specific to the use case's context" not in text


def test_vocabulary_example_uses_the_ekg_classes_and_membership() -> None:
    text = (CONCEPT_DOCS / "concept-vocabulary.md").read_text()
    examples = re.findall(r"```turtle\n(.*?)```", text, re.DOTALL)
    assert examples
    example = "\n".join(examples)
    assert re.search(r"\ba\s+ekg-data-element:DataElement\b", example)
    assert re.search(r"\ba\s+ekg-data-element:DataElementSet\b", example)
    assert "ekg-data-element:inDataElementSet" in example
    assert "ekg-data-element:preferredBusinessTerm" in example
    assert not re.search(r"\ba\s+skos:Concept(?:Scheme)?\b", example)
    assert "skos:inScheme" not in example


@pytest.mark.parametrize(
    "path",
    [path for path in sorted(DIAGRAMS.glob("*.puml")) if "/concept/concept/#" in path.read_text()],
    ids=lambda path: path.name,
)
def test_diagrams_use_the_data_element_class(path: Path) -> None:
    text = path.read_text()
    assert 'class "DataElement" as DataElement' in text
    statements = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith("'"))
    assert not re.search(r"\bConcept\b", statements)


@pytest.mark.parametrize(
    "path",
    [
        path
        for path in sorted(DIAGRAMS.glob("*.puml"))
        if "/concept/concept/concept-vocabulary/#" in path.read_text()
    ],
    ids=lambda path: path.name,
)
def test_diagrams_use_data_element_set_membership_instead_of_skos(path: Path) -> None:
    text = path.read_text()
    assert 'class "DataElementSet" as DataElementSet' in text
    membership = [
        line for line in text.splitlines() if re.search(r"\bDataElement\b.*\bDataElementSet\b", line)
    ]
    assert membership
    assert all("ekg-data-element:inDataElementSet" in line for line in membership)
    assert "DataElementVocabulary" not in text
