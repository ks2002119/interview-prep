# 21. Union find (disjoint set)

*Graphs*

**In one line:** Track which items are connected as edges arrive; find the root, link roots.

![Union find (disjoint set) diagram](visuals/union_find.svg)

## Spot it when

- Connectivity that grows edge by edge
- Detect a redundant edge (cycle) in an undirected graph
- Group by equivalence (accounts with shared emails, equal variables)
- Kruskal's minimum spanning tree

## How it works

1. `parent[i] = i` initially.
2. `find(x)`: follow parents to the root, compressing the path.
3. `union(a, b)`: find both roots; if different, attach the smaller tree under the larger.
4. Components = n minus the number of successful unions.

## Template (Python)

```python
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path halving
            x = self.parent[x]
        return x
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                 # already connected: a cycle edge
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True
```

**Cost:** Near O(1) amortised per operation (inverse Ackermann) with both optimisations.

## Traps

- Compare roots, never raw parents.
- Union find can't easily delete edges; process offline in reverse if needed.

## Problems (9)

0 taught in the course, 1 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 990 | [Satisfiability of Equality Equations](https://leetcode.com/problems/satisfiability-of-equality-equations/) | Course bonus |
| 547 | [Number of Provinces](https://leetcode.com/problems/number-of-provinces/) | Extra practice |
| 684 | [Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Extra practice |
| 721 | [Accounts Merge](https://leetcode.com/problems/accounts-merge/) | Extra practice |
| 1971 | [Find if Path Exists in Graph](https://leetcode.com/problems/find-if-path-exists-in-graph/) | Extra practice |
| 1319 | [Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Extra practice |
| 839 | [Similar String Groups](https://leetcode.com/problems/similar-string-groups/) | Extra practice |
| 1584 | [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/) | Extra practice |
| 952 | [Largest Component Size by Common Factor](https://leetcode.com/problems/largest-component-size-by-common-factor/) | Extra practice |

Previous: [Topological sort](20-topological-sort.md) · Next: [Dijkstra's shortest path](22-dijkstra.md)
