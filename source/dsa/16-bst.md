# 16. Binary search trees

*Trees*

**In one line:** Left < node < right, so you can discard a whole subtree at each step, and inorder is sorted.

![Binary search trees diagram](visuals/bst.svg)

## Spot it when

- The input is a BST (use the ordering)
- k-th smallest, closest value, range sums
- Validate, insert, delete in a BST
- Sorted order needed from a tree

## How it works

1. Search: go left if the target is smaller, right if larger.
2. Inorder traversal (left, node, right) visits values in sorted order.
3. Validate with bounds: every node must be within (low, high) inherited from ancestors.
4. Delete: leaf, one child, or two children (replace with inorder successor).

## Template (Python)

```python
def search(root, target):
    while root and root.val != target:
        root = root.left if target < root.val else root.right
    return root

def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if not root:
        return True
    if not (low < root.val < high):
        return False
    return (is_valid_bst(root.left, low, root.val) and
            is_valid_bst(root.right, root.val, high))
```

**Cost:** O(h) per search/insert/delete: O(log n) balanced, O(n) skewed. Inorder is O(n).

## Traps

- Validating by comparing only with direct children is wrong: use ancestor bounds.
- Range problems: prune whole subtrees outside the range.

## Problems (14)

2 taught in the course, 4 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 701 | [Insert into a Binary Search Tree](https://leetcode.com/problems/insert-into-a-binary-search-tree/) | Course lesson |
| 270 | [Closest Binary Search Tree Value](https://leetcode.com/problems/closest-binary-search-tree-value/) | Course lesson |
| 700 | [Search in a Binary Search Tree](https://leetcode.com/problems/search-in-a-binary-search-tree/) | Course bonus |
| 1305 | [All Elements in Two Binary Search Trees](https://leetcode.com/problems/all-elements-in-two-binary-search-trees/) | Course bonus |
| 235 | [Lowest Common Ancestor of a Binary Search Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/) | Course bonus |
| 450 | [Delete Node in a BST](https://leetcode.com/problems/delete-node-in-a-bst/) | Course bonus |
| 938 | [Range Sum of BST](https://leetcode.com/problems/range-sum-of-bst/) | Extra practice |
| 530 | [Minimum Absolute Difference in BST](https://leetcode.com/problems/minimum-absolute-difference-in-bst/) | Extra practice |
| 98 | [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/) | Extra practice |
| 230 | [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) | Extra practice |
| 108 | [Convert Sorted Array to Binary Search Tree](https://leetcode.com/problems/convert-sorted-array-to-binary-search-tree/) | Extra practice |
| 173 | [Binary Search Tree Iterator](https://leetcode.com/problems/binary-search-tree-iterator/) | Extra practice |
| 653 | [Two Sum IV - Input is a BST](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/) | Extra practice |
| 99 | [Recover Binary Search Tree](https://leetcode.com/problems/recover-binary-search-tree/) | Extra practice |

Previous: [Binary trees: BFS](15-tree-bfs.md) · Next: [Graphs: DFS](17-graph-dfs.md)
