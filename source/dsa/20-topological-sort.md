# 20. Topological sort

*Graphs*

**In one line:** Order the nodes of a directed graph so every edge points forward. Detects cycles too.

![Topological sort diagram](visuals/topo.svg)

## Spot it when

- Prerequisites, build order, task scheduling
- "Is it possible to finish?" (cycle detection)
- Derive an ordering from pairwise rules (alien dictionary)

## How it works

1. Compute the in-degree of every node.
2. Queue every node with in-degree 0.
3. Pop a node, add it to the order, decrement each neighbour; queue neighbours that reach 0.
4. If the order has fewer than n nodes, there is a cycle.

## Template (Python)

```python
from collections import deque, defaultdict

def topo_order(n, edges):                # edge (a, b): a before b
    graph, indeg = defaultdict(list), [0] * n
    for a, b in edges:
        graph[a].append(b)
        indeg[b] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []   # [] means a cycle
```

**Cost:** O(V + E) time and memory.

## Traps

- Edge direction: [course, prereq] means prereq -> course.
- DFS version needs three colours (unvisited, visiting, done) to detect cycles.

## Problems (9)

0 taught in the course, 1 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 2192 | [All Ancestors of a Node in a Directed Acyclic Graph](https://leetcode.com/problems/all-ancestors-of-a-node-in-a-directed-acyclic-graph/) | Course bonus |
| 207 | [Course Schedule](https://leetcode.com/problems/course-schedule/) | Extra practice |
| 210 | [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) | Extra practice |
| 1136 | [Parallel Courses](https://leetcode.com/problems/parallel-courses/) | Extra practice |
| 802 | [Find Eventual Safe States](https://leetcode.com/problems/find-eventual-safe-states/) | Extra practice |
| 310 | [Minimum Height Trees](https://leetcode.com/problems/minimum-height-trees/) | Extra practice |
| 2115 | [Find All Possible Recipes from Given Supplies](https://leetcode.com/problems/find-all-possible-recipes-from-given-supplies/) | Extra practice |
| 269 | [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/) | Extra practice |
| 329 | [Longest Increasing Path in a Matrix](https://leetcode.com/problems/longest-increasing-path-in-a-matrix/) | Extra practice |

Previous: [Implicit graphs (state space)](19-implicit-graphs.md) · Next: [Union find (disjoint set)](21-union-find.md)
