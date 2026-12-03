"""Non recursive implementation of a DFS algorithm."""

from __future__ import annotations

from collections.abc import Hashable


def depth_first_search[Vertex: Hashable](
    graph: dict[Vertex, list[Vertex]], start: Vertex
) -> set[Vertex]:
    """...keep existing docstring and doctests..."""
    explored: set[Vertex] = {start}
    stack: list[Vertex] = [start]
    while stack:
        v = stack.pop()
        for adj in reversed(graph[v]):
            if adj not in explored:
                explored.add(adj)
                stack.append(adj)
    return explored


G = {
    "A": ["B", "C", "D"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B", "D"],
    "E": ["B", "F"],
    "F": ["C", "E", "G"],
    "G": ["F"],
}

if __name__ == "__main__":
    import doctest

    doctest.testmod()
    print(depth_first_search(G, "A"))
