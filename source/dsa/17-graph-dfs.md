# 17. Graphs: DFS

*Graphs*

**In one line:** Visit a node, mark it, recurse into unvisited neighbours. Counts components and explores regions.

![Graphs: DFS diagram](visuals/graph_dfs.svg)

## Spot it when

- Number of islands / provinces / connected components
- Can I reach X from Y?
- Area or size of regions in a grid
- Explore everything reachable (keys and rooms)

## How it works

1. Build an adjacency list from the edge list (or use grid neighbours directly).
2. Keep a `seen` set. Mark a node before recursing into it.
3. Loop over all nodes; every time you start a DFS from an unseen node, that is a new component.
4. Grids: neighbours are the 4 directions inside the bounds and not walls.

## Template (Python)

```python
from collections import defaultdict

def count_components(n, edges):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    seen = set()
    def dfs(u):
        for v in graph[u]:
            if v not in seen:
                seen.add(v)
                dfs(v)
    count = 0
    for u in range(n):
        if u not in seen:
            seen.add(u); dfs(u); count += 1
    return count

def num_islands(grid):
    R, C = len(grid), len(grid[0])
    def dfs(r, c):
        if not (0 <= r < R and 0 <= c < C) or grid[r][c] != "1":
            return
        grid[r][c] = "0"                 # mark visited
        for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
            dfs(r + dr, c + dc)
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "1":
                dfs(r, c); count += 1
    return count
```

**Cost:** O(V + E) time and memory. Grids: O(rows x cols).

## Traps

- Mark visited before (or immediately on) entering, or cycles loop forever.
- Directed vs undirected: add both directions for undirected edges.
- Recursion depth on a 10^5-cell grid: switch to an explicit stack.

## Problems (21)

4 taught in the course, 7 from the course's bonus list, 10 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Course lesson |
| 323 | [Number of Connected Components in an Undirected Graph](https://leetcode.com/problems/number-of-connected-components-in-an-undirected-graph/) | Course lesson |
| 695 | [Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Course lesson |
| 2368 | [Reachable Nodes With Restrictions](https://leetcode.com/problems/reachable-nodes-with-restrictions/) | Course lesson |
| 997 | [Find the Town Judge](https://leetcode.com/problems/find-the-town-judge/) | Course bonus |
| 1615 | [Maximal Network Rank](https://leetcode.com/problems/maximal-network-rank/) | Course bonus |
| 463 | [Island Perimeter](https://leetcode.com/problems/island-perimeter/) | Course bonus |
| 1020 | [Number of Enclaves](https://leetcode.com/problems/number-of-enclaves/) | Course bonus |
| 1376 | [Time Needed to Inform All Employees](https://leetcode.com/problems/time-needed-to-inform-all-employees/) | Course bonus |
| 2192 | [All Ancestors of a Node in a Directed Acyclic Graph](https://leetcode.com/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph/) | Course bonus |
| 990 | [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Course bonus |
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Extra practice |
| 200 | [Number of Islands](https://leetcode.com/problems/number-of-islands/) | Extra practice |
| 1466 | [Reorder Routes to Make All Paths Lead to the City Zero](https://leetcode.com/problems/reorder-routes-to-make-all-paths-lead-to-the-city-zero/) | Extra practice |
| 841 | [Keys and Rooms](https://leetcode.com/problems/keys-and-rooms/) | Extra practice |
| 1557 | [Minimum Number of Vertices to Reach All Nodes](https://leetcode.com/problems/minimum-number-of-vertices-to-reach-all-nodes/) | Extra practice |
| 133 | [Clone Graph](https://leetcode.com/problems/clone-graph/) | Extra practice |
| 130 | [Surrounded Regions](https://leetcode.com/problems/surrounded-regions/) | Extra practice |
| 417 | [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/) | Extra practice |
| 785 | [Is Graph Bipartite?](https://leetcode.com/problems/is-graph-bipartite/) | Extra practice |
| 399 | [Evaluate Division](https://leetcode.com/problems/evaluate-division/) | Extra practice |

Previous: [Binary search trees](16-bst.md) · Next: [Graphs: BFS and shortest path](18-graph-bfs.md)
