"""Included fragments remain source inputs, not independent public pages."""

from pathlib import Path

from rdflib import Graph, Namespace, URIRef


def test_grapharch_does_not_publish_include_only_fragments() -> None:
    graph = Graph().parse(Path(".grapharch/grapharch.ttl"), format="turtle")
    ga = Namespace("https://ekgf.org/ontology/grapharch#")
    excluded = {str(path) for path in graph.objects(URIRef("urn:method"), ga.excludeSourcePath)}
    assert "fragment" in excluded
    assert Path("docs/fragment/uctm-diagram-story.md").exists()
    source = Path("docs/concept/story/index.md").read_text()
    assert '--8<-- "fragment/uctm-diagram-story.md"' in source
