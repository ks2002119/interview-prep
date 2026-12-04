# Study plan

## Order

1. Arrays, hashing, linked lists, stacks: the shapes every other pattern reuses.
2. Trees, then graphs: DFS and BFS are the same idea on different inputs.
3. Heaps, greedy, intervals, binary search: sort-then-sweep and search-the-answer.
4. Backtracking, then DP: DP is backtracking with a memo.
5. Bonus techniques last: tries, bits, difference arrays, modular math.

## Per problem

1. 5 minutes: name the pattern from the picker. Say brute force and its cost.
2. 20 minutes: code from the template. Stop at 25 and read a solution if stuck.
3. Same day: redo it from a blank file without looking.
4. One week later: redo the ones you needed help on.

## Core list (65 problems)

If time is short, do these. One or more per pattern, chosen because they come up a lot.

| Pattern | Problems |
|---|---|
| [Two pointers](../01-two-pointers.md) | 167. [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/), 15. [3Sum](https://leetcode.com/problems/3sum/), 11. [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) |
| [Sliding window](../02-sliding-window.md) | 3. [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/), 424. [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/), 76. [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) |
| [Prefix sum](../03-prefix-sum.md) | 560. [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/), 238. [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) |
| [Hashing: grouping and keys](../07-hash-grouping.md) | 49. [Group Anagrams](https://leetcode.com/problems/group-anagrams/), 146. [LRU Cache](https://leetcode.com/problems/lru-cache/) |
| [Hashing: checking for existence](../05-hash-existence.md) | 1. [Two Sum](https://leetcode.com/problems/two-sum/), 128. [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) |
| [Fast and slow pointers](../08-fast-slow-pointers.md) | 141. [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/), 19. [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) |
| [Reversing a linked list](../09-list-reversal.md) | 206. [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/), 92. [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) |
| [Linked list manipulation](../10-list-manipulation.md) | 21. [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/), 23. [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) |
| [Stacks](../11-stack.md) | 20. [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/), 394. [Decode String](https://leetcode.com/problems/decode-string/) |
| [Monotonic stack and queue](../13-monotonic.md) | 739. [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/), 84. [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) |
| [Binary trees: DFS](../14-tree-dfs.md) | 104. [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/), 236. [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/), 124. [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/) |
| [Binary trees: BFS](../15-tree-bfs.md) | 102. [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/), 199. [Binary Tree Right Side View](https://leetcode.com/problems/binary-tree-right-side-view/) |
| [Binary search trees](../16-bst.md) | 98. [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/), 230. [Kth Smallest Element in a BST](https://leetcode.com/problems/kth-smallest-element-in-a-bst/) |
| [Graphs: DFS](../17-graph-dfs.md) | 200. [Number of Islands](https://leetcode.com/problems/number-of-islands/), 133. [Clone Graph](https://leetcode.com/problems/clone-graph/) |
| [Graphs: BFS and shortest path](../18-graph-bfs.md) | 994. [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/), 1091. [Shortest Path in Binary Matrix](https://leetcode.com/problems/shortest-path-in-binary-matrix/) |
| [Implicit graphs (state space)](../19-implicit-graphs.md) | 127. [Word Ladder](https://leetcode.com/problems/word-ladder/) |
| [Topological sort](../20-topological-sort.md) | 207. [Course Schedule](https://leetcode.com/problems/course-schedule/), 210. [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/) |
| [Union find (disjoint set)](../21-union-find.md) | 684. [Redundant Connection](https://leetcode.com/problems/redundant-connection/) |
| [Dijkstra's shortest path](../22-dijkstra.md) | 743. [Network Delay Time](https://leetcode.com/problems/network-delay-time/) |
| [Heaps: top k](../24-top-k.md) | 215. [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/), 347. [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) |
| [Two heaps and k-way merge](../25-two-heaps-kway.md) | 295. [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) |
| [Intervals](../27-intervals.md) | 56. [Merge Intervals](https://leetcode.com/problems/merge-intervals/), 435. [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) |
| [Greedy](../26-greedy.md) | 55. [Jump Game](https://leetcode.com/problems/jump-game/), 134. [Gas Station](https://leetcode.com/problems/gas-station/) |
| [Binary search on arrays](../28-binary-search-arrays.md) | 33. [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/), 153. [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) |
| [Binary search on the answer](../29-binary-search-answer.md) | 875. [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/), 410. [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) |
| [Backtracking: generating all candidates](../30-backtracking-generation.md) | 78. [Subsets](https://leetcode.com/problems/subsets/), 46. [Permutations](https://leetcode.com/problems/permutations/) |
| [Backtracking: constrained search](../31-backtracking-constrained.md) | 39. [Combination Sum](https://leetcode.com/problems/combination-sum/), 79. [Word Search](https://leetcode.com/problems/word-search/) |
| [Dynamic programming: 1D](../32-dp-1d.md) | 70. [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/), 198. [House Robber](https://leetcode.com/problems/house-robber/), 322. [Coin Change](https://leetcode.com/problems/coin-change/), 300. [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/), 139. [Word Break](https://leetcode.com/problems/word-break/) |
| [Dynamic programming: multiple states](../33-dp-multi-state.md) | 309. [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/), 416. [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) |
| [Dynamic programming: grids and two strings](../34-dp-grid-strings.md) | 62. [Unique Paths](https://leetcode.com/problems/unique-paths/), 1143. [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/), 72. [Edit Distance](https://leetcode.com/problems/edit-distance/) |
| [Tries](../36-trie.md) | 208. [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/), 212. [Word Search II](https://leetcode.com/problems/word-search-ii/) |
