import cProfile
import pstats
from collections import deque

from graphs.breadth_first_search import Graph as BfsGraph
from graphs.depth_first_search import depth_first_search


def cand_a_bfs(g: dict[str, list[str]], s: str) -> list[str]:
    vis, q, out = {s}, [s], []
    while q:
        v = q.pop(0)
        out.append(v)
        for a in g.get(v, []):
            if a not in vis:
                vis.add(a)
                q.append(a)
    return out


def cand_b_bfs(g: dict[str, list[str]], s: str) -> list[str]:
    vis, q, out = {s}, deque([s]), []
    while q:
        v = q.popleft()
        out.append(v)
        for a in g.get(v, []):
            if a not in vis:
                vis.add(a)
                q.append(a)
    return out


# Wide graph (star topology) so the BFS queue grows large (50,000 items)
dfs_g: dict[str, list[str]] = {"0": [str(i) for i in range(1, 50_000)]}
dfs_g.update({str(i): [] for i in range(1, 50_000)})

bfs_g = BfsGraph()
for i in range(1, 50_000):
    bfs_g.add_edge("0", str(i))

for label, stmt in [
    ("Base DFS", "depth_first_search(dfs_g, '0')"),
    ("Base BFS", "bfs_g.bfs('0')"),
    ("Cand A", "cand_a_bfs(dfs_g, '0')"),
    ("Cand B", "cand_b_bfs(dfs_g, '0')"),
]:
    pr = cProfile.Profile()
    pr.runctx(stmt, globals(), locals())
    print(f"=== {label} ===")
    pstats.Stats(pr).sort_stats("cumtime").print_stats(2)
