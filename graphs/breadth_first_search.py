#!/usr/bin/python

"""Author: OMKAR PATHAK"""

from __future__ import annotations

from collections import deque
from collections.abc import Hashable


class Graph[Vertex: Hashable]:
    def __init__(self) -> None:
        self.vertices: dict[Vertex, list[Vertex]] = {}

    def add_edge(self, from_vertex: Vertex, to_vertex: Vertex) -> None:
        if from_vertex in self.vertices:
            self.vertices[from_vertex].append(to_vertex)
        else:
            self.vertices[from_vertex] = [to_vertex]

    def print_graph(self) -> None:
        for vertex, edges in self.vertices.items():
            print(f"{vertex}  :  {' -> '.join(map(str, edges))}")

    def bfs(self, start_vertex: Vertex) -> set[Vertex]:
        visited: set[Vertex] = {start_vertex}
        queue: deque[Vertex] = deque([start_vertex])
        while queue:
            vertex = queue.popleft()
            for adjacent in self.vertices.get(vertex, []):
                if adjacent not in visited:
                    visited.add(adjacent)
                    queue.append(adjacent)
        return visited


if __name__ == "__main__":
    from doctest import testmod

    testmod(verbose=True)

    g: Graph[int] = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 2)
    g.add_edge(2, 0)
    g.add_edge(2, 3)
    g.add_edge(3, 3)

    g.print_graph()
    # 0  :  1 -> 2
    # 1  :  2
    # 2  :  0 -> 3
    # 3  :  3

    assert sorted(g.bfs(2)) == [0, 1, 2, 3]
