"""
Stoer-Wagner algorithm: the global minimum cut of an undirected weighted graph,
i.e. the lightest set of edges whose removal disconnects the graph.

Each phase grows a set of vertices by repeatedly adding the vertex most tightly
connected to it. The last vertex added gives a "cut of the phase", and it is then
merged with the vertex added just before it. The lightest cut of all n - 1 phases
is a global minimum cut. Runs in O(V^3) with an adjacency matrix.

https://en.wikipedia.org/wiki/Stoer%E2%80%93Wagner_algorithm
"""


def stoer_wagner(weights: list[list[int]]) -> tuple[int, list[int]]:
    """
    Return the weight of a global minimum cut and the vertices on one side of it.

    ``weights`` is the symmetric adjacency matrix of the graph, where
    ``weights[u][v]`` is the non-negative weight of the edge ``u - v`` and 0 means
    there is no edge.

    >>> stoer_wagner([[0, 3], [3, 0]])
    (3, [1])
    >>> graph = [
    ...     [0, 2, 0, 0, 3, 0, 0, 0],
    ...     [2, 0, 3, 0, 2, 2, 0, 0],
    ...     [0, 3, 0, 4, 0, 0, 2, 0],
    ...     [0, 0, 4, 0, 0, 0, 2, 2],
    ...     [3, 2, 0, 0, 0, 3, 0, 0],
    ...     [0, 2, 0, 0, 3, 0, 1, 0],
    ...     [0, 0, 2, 2, 0, 1, 0, 3],
    ...     [0, 0, 0, 2, 0, 0, 3, 0],
    ... ]
    >>> stoer_wagner(graph)
    (4, [2, 3, 6, 7])
    >>> stoer_wagner([[0, 1, 0], [1, 0, 0], [0, 0, 0]])[0]
    0
    >>> stoer_wagner([[0, 5, 5], [5, 0, 5], [5, 5, 0]])[0]
    10
    >>> stoer_wagner([[0]])
    Traceback (most recent call last):
        ...
    ValueError: the graph must have at least two vertices
    >>> stoer_wagner([[0, 1], [1, 0, 0]])
    Traceback (most recent call last):
        ...
    ValueError: weights must be a square matrix
    >>> stoer_wagner([[0, 1], [2, 0]])
    Traceback (most recent call last):
        ...
    ValueError: weights must be symmetric and non-negative
    """
    vertex_count = len(weights)
    if vertex_count < 2:
        raise ValueError("the graph must have at least two vertices")
    if any(len(row) != vertex_count for row in weights):
        raise ValueError("weights must be a square matrix")
    if any(
        weights[u][v] != weights[v][u] or weights[u][v] < 0
        for u in range(vertex_count)
        for v in range(vertex_count)
    ):
        raise ValueError("weights must be symmetric and non-negative")

    merged = [row[:] for row in weights]
    # members[v] lists the original vertices that were merged into vertex v
    members = [[vertex] for vertex in range(vertex_count)]
    active = list(range(vertex_count))
    best_weight = -1
    best_side: list[int] = []

    while len(active) > 1:
        # Maximum adjacency ordering: always add the most tightly connected vertex
        connection = dict.fromkeys(active, 0)
        remaining = active[:]
        previous = last = remaining[0]
        while remaining:
            previous = last
            last = max(remaining, key=lambda vertex: connection[vertex])
            remaining.remove(last)
            for vertex in remaining:
                connection[vertex] += merged[last][vertex]

        if best_weight < 0 or connection[last] < best_weight:
            best_weight = connection[last]
            best_side = sorted(members[last])

        # Merge the last vertex into the one added before it
        members[previous].extend(members[last])
        for vertex in active:
            merged[previous][vertex] += merged[last][vertex]
            merged[vertex][previous] = merged[previous][vertex]
        merged[previous][previous] = 0
        active.remove(last)

    return best_weight, best_side


if __name__ == "__main__":
    import doctest

    doctest.testmod()
