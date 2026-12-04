# 14. Binary trees: DFS

*Trees*

**In one line:** Recurse into the left and right subtrees and combine their answers.

![Binary trees: DFS diagram](visuals/tree_dfs.svg)

## Spot it when

- Depth, height, diameter, path sums
- Compare two trees, mirror, invert
- Anything where a node's answer depends on its children's answers
- Pass information down (max so far on the path) or up (subtree result)

## How it works

1. Base case: `if not node: return` a neutral value.
2. Recurse left and right.
3. Combine: compute this node's answer from the children's results.
4. Global answers (diameter, max path sum): update a variable at every node, return the single-branch value.

## Template (Python)

```python
def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

def diameter(root):
    best = 0
    def height(node):
        nonlocal best
        if not node:
            return 0
        l, r = height(node.left), height(node.right)
        best = max(best, l + r)          # path through this node
        return 1 + max(l, r)             # longest single branch
    height(root)
    return best

def dfs_iterative(root):                 # preorder with a stack
    stack, out = [root] if root else [], []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right: stack.append(node.right)
        if node.left:  stack.append(node.left)
    return out
```

**Cost:** O(n) time; O(h) memory for recursion, where h is the height (O(n) worst case for a skewed tree).

## Traps

- Minimum depth: a node with one child is not a leaf; don't take min with the empty side.
- Deep trees can overflow Python's recursion limit; use an explicit stack.
- Decide what the function returns before coding: the answer for the subtree, or a helper value.

## Problems (21)

3 taught in the course, 8 from the course's bonus list, 10 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 111 | [Minimum Depth of Binary Tree](https://leetcode.com/problems/minimum-depth-of-binary-tree/) | Course lesson |
| 1026 | [Maximum Difference Between Node and Ancestor](https://leetcode.com/problems/maximum-difference-between-node-and-ancestor/) | Course lesson |
| 543 | [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/) | Course lesson |
| 100 | [Same Tree](https://leetcode.com/problems/same-tree/) | Course bonus |
| 872 | [Leaf-Similar Trees](https://leetcode.com/problems/leaf-similar-trees/) | Course bonus |
| 226 | [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/) | Course bonus |
| 101 | [Symmetric Tree](https://leetcode.com/problems/symmetric-tree/) | Course bonus |
| 113 | [Path Sum II](https://leetcode.com/problems/path-sum-ii/) | Course bonus |
| 1325 | [Delete Leaves With a Given Value](https://leetcode.com/problems/delete-leaves-with-a-given-value/) | Course bonus |
| 437 | [Path Sum III](https://leetcode.com/problems/path-sum-iii/) | Course bonus |
| 1372 | [Longest ZigZag Path in a Binary Tree](https://leetcode.com/problems/longest-zigzag-path-in-a-binary-tree/) | Course bonus |
| 104 | [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/) | Extra practice |
| 112 | [Path Sum](https://leetcode.com/problems/path-sum/) | Extra practice |
| 1448 | [Count Good Nodes in Binary Tree](https://leetcode.com/problems/count-good-nodes-in-binary-tree/) | Extra practice |
| 236 | [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/) | Extra practice |
| 110 | [Balanced Binary Tree](https://leetcode.com/problems/balanced-binary-tree/) | Extra practice |
| 572 | [Subtree of Another Tree](https://leetcode.com/problems/subtree-of-another-tree/) | Extra practice |
| 105 | [Construct Binary Tree from Preorder and Inorder Traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/) | Extra practice |
| 114 | [Flatten Binary Tree to Linked List](https://leetcode.com/problems/flatten-binary-tree-to-linked-list/) | Extra practice |
| 124 | [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) | Extra practice |
| 297 | [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/) | Extra practice |

Previous: [Monotonic stack and queue](13-monotonic.md) · Next: [Binary trees: BFS](15-tree-bfs.md)
