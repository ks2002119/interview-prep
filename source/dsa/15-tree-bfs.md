# 15. Binary trees: BFS

*Trees*

**In one line:** Process the tree level by level with a queue.

![Binary trees: BFS diagram](visuals/tree_bfs.svg)

## Spot it when

- Anything per level: averages, max per row, zigzag order
- Right or left side view
- Minimum depth (first leaf found)
- Nodes at distance k (with a parent map)

## How it works

1. Start the queue with the root.
2. Each loop: `size = len(queue)`; pop exactly `size` nodes; that is one level.
3. Push each popped node's children.
4. Record the level's result before moving on.

## Template (Python)

```python
from collections import deque

def level_order(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):          # exactly one level
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        out.append(level)
    return out
```

**Cost:** O(n) time; O(w) memory where w is the widest level (up to n/2).

## Traps

- Read `len(q)` once before the inner loop; the queue grows while you pop.
- Zigzag: build each level normally, reverse every other level (or appendleft).

## Problems (13)

2 taught in the course, 4 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1302 | [Deepest Leaves Sum](https://leetcode.com/problems/deepest-leaves-sum/) | Course lesson |
| 103 | [Binary Tree Zigzag Level Order Traversal](https://leetcode.com/problems/binary-tree-zigzag-level-order-traversal/) | Course lesson |
| 102 | [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/) | Course bonus |
| 1161 | [Maximum Level Sum of a Binary Tree](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree/) | Course bonus |
| 637 | [Average of Levels in Binary Tree](https://leetcode.com/problems/average-of-levels-in-binary-tree/) | Course bonus |
| 1609 | [Even Odd Tree](https://leetcode.com/problems/even-odd-tree/) | Course bonus |
| 199 | [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) | Extra practice |
| 515 | [Find Largest Value in Each Tree Row](https://leetcode.com/problems/find-largest-value-in-each-tree-row/) | Extra practice |
| 107 | [Binary Tree Level Order Traversal II](https://leetcode.com/problems/binary-tree-level-order-traversal-ii/) | Extra practice |
| 116 | [Populating Next Right Pointers in Each Node](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/) | Extra practice |
| 662 | [Maximum Width of Binary Tree](https://leetcode.com/problems/maximum-width-of-binary-tree/) | Extra practice |
| 863 | [All Nodes Distance K in Binary Tree](https://leetcode.com/problems/all-nodes-distance-k-in-binary-tree/) | Extra practice |
| 958 | [Check Completeness of a Binary Tree](https://leetcode.com/problems/check-completeness-of-a-binary-tree/) | Extra practice |

Previous: [Binary trees: DFS](14-tree-dfs.md) · Next: [Binary search trees](16-bst.md)
