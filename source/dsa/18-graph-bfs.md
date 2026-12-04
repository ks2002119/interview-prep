# 18. Graphs: BFS and shortest path

*Graphs*

**In one line:** Expand in rings from the start; in an unweighted graph the first time you reach a node is its shortest distance.

![Graphs: BFS and shortest path diagram](visuals/graph_bfs.svg)

## Spot it when

- Shortest path / fewest steps with equal edge costs
- Nearest exit, minimum moves
- Spreading processes: rotting oranges, fire, infection (multi-source)
- Distance from every cell to the nearest X

## How it works

1. Queue the start (or every source for multi-source) with distance 0; mark seen.
2. Pop a node; for each unseen neighbour, mark seen, push with distance + 1.
3. Return when you pop (or push) the target.
4. Extra state (keys held, obstacles left)? Make it part of the node: `(r, c, k)`.

## Template (Python)

```python
from collections import deque

def shortest_path(grid, start, target):
    R, C = len(grid), len(grid[0])
    q = deque([(start, 0)])
    seen = {start}
    while q:
        (r, c), d = q.popleft()
        if (r, c) == target:
            return d
        for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 0 and (nr, nc) not in seen:
                seen.add((nr, nc))       # mark on push
                q.append(((nr, nc), d + 1))
    return -1
```

**Cost:** O(V + E) time and memory. With extra state, multiply by the number of state values.

## Traps

- BFS only gives shortest paths when every edge costs the same; weighted edges need Dijkstra (0/1 weights: 0-1 BFS).
- Mark seen on push, not on pop.
- Multi-source: start with all sources in the queue, not one BFS per source.

## Problems (12)

2 taught in the course, 1 from the course's bonus list, 9 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1926 | [Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | Course lesson |
| 909 | [Snakes and Ladders](https://leetcode.com/problems/snakes-and-ladders/) | Course lesson |
| 994 | [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/) | Course bonus |
| 1091 | [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) | Extra practice |
| 542 | [01 Matrix](https://leetcode.com/problems/01-matrix/) | Extra practice |
| 1129 | [Shortest Path with Alternating Colors](https://leetcode.com/problems/shortest-path-with-alternating-colors/) | Extra practice |
| 1293 | [Shortest Path in a Grid with Obstacles Elimination](https://leetcode.com/problems/shortest-path-in-a-grid-with-obstacles-elimination/) | Extra practice |
| 286 | [Walls and Gates](https://leetcode.com/problems/walls-and-gates/) | Extra practice |
| 934 | [Shortest Bridge](https://leetcode.com/problems/shortest-bridge/) | Extra practice |
| 1162 | [As Far from Land as Possible](https://leetcode.com/problems/as-far-from-land-as-possible/) | Extra practice |
| 815 | [Bus Routes](https://leetcode.com/problems/bus-routes/) | Extra practice |
| 864 | [Shortest Path to Get All Keys](https://leetcode.com/problems/shortest-path-to-get-all-keys/) | Extra practice |

Previous: [Graphs: DFS](17-graph-dfs.md) · Next: [Implicit graphs (state space)](19-implicit-graphs.md)
