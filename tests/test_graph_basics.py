import pytest

from graphs.graph_basics import breadth_first_search, build_undirected_graph


def test_build_undirected_graph():
    vertices = ["A", "B", "C", "D"]
    edges = [("A", "B"), ("A", "C")]

    assert build_undirected_graph(vertices, edges) == {
        "A": ["B", "C"],
        "B": ["A"],
        "C": ["A"],
        "D": [],
    }


def test_breadth_first_search_visits_level_by_level():
    graph = build_undirected_graph(
        ["A", "B", "C", "D", "E", "F"],
        [("A", "B"), ("A", "C"), ("B", "D"), ("C", "E")],
    )

    assert breadth_first_search(graph, "A") == ["A", "B", "C", "D", "E"]


def test_breadth_first_search_rejects_unknown_start():
    with pytest.raises(ValueError, match="not in the graph"):
        breadth_first_search({"A": []}, "Z")
