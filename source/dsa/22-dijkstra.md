# 22. Dijkstra's shortest path

*Graphs*

**In one line:** Weighted shortest paths with non-negative weights: always settle the closest unsettled node next.

![Dijkstra's shortest path diagram](visuals/dijkstra.svg)

## Spot it when

- Shortest path where edges have different non-negative costs
- Network delay, cheapest route, minimum effort
- Grid where moving costs vary per cell

## How it works

1. `dist[start] = 0`; heap = [(0, start)].
2. Pop the smallest (d, u). If d > dist[u], it is stale: skip.
3. Relax each edge (u, v, w): if d + w < dist[v], update and push.
4. Extra limits (at most k stops)? Add them to the state or use Bellman-Ford.

## Template (Python)

```python
import heapq
from collections import defaultdict

def dijkstra(n, edges, src):
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float("inf")] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                     # stale entry
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist
```

**Cost:** O((V + E) log V) with a binary heap.

## Traps

- Negative weights break Dijkstra: use Bellman-Ford.
- Cheapest Flights Within K Stops: plain Dijkstra on cost alone is wrong; track stops in the state or use Bellman-Ford with k + 1 rounds.

## Problems (8)

0 taught in the course, 1 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 787 | [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/) | Course bonus |
| 743 | [Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Extra practice |
| 1514 | [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/) | Extra practice |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Extra practice |
| 1976 | [Number of Ways to Arrive at Destination](https://leetcode.com/problems/number-of-ways-to-arrive-at-destination/) | Extra practice |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Extra practice |
| 1368 | [Minimum Cost to Make at Least One Valid Path in a Grid](https://leetcode.com/problems/minimum-cost-to-make-at-least-one-valid-path-in-a-grid/) | Extra practice |
| 882 | [Reachable Nodes In Subdivided Graph](https://leetcode.com/problems/reachable-nodes-in-subdivided-graph/) | Extra practice |

Previous: [Union find (disjoint set)](21-union-find.md) · Next: [Heaps: repeated min or max](23-heap-basics.md)
