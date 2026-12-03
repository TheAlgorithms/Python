from collections.abc import Hashable

import pytest

from graphs.breadth_first_search import Graph as BfsGraph
from graphs.depth_first_search import depth_first_search


@pytest.mark.parametrize(
    ("g", "s", "exp"),
    [
        ({"root": ["leaf"], "leaf": []}, "root", {"root", "leaf"}),
        ({10: [20], 20: []}, 10, {10, 20}),
    ],
)
def test_dfs[Vertex: Hashable](
    g: dict[Vertex, list[Vertex]], s: Vertex, exp: set[Vertex]
) -> None:
    assert depth_first_search(g, s) == exp


def test_bfs_50k() -> None:
    bfs_graph: BfsGraph[int] = BfsGraph()
    for i in range(49_999):
        bfs_graph.add_edge(i, i + 1)
    assert len(bfs_graph.bfs(0)) == 50_000
