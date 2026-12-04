# Pattern picker

Read the problem, find the signal, open the pattern.

| If you see | Try |
|---|---|
| Sorted array, find a pair / triple | [Two pointers](../01-two-pointers.md) |
| Longest / shortest contiguous piece under a rule | [Sliding window](../02-sliding-window.md) |
| Many range sums, or subarray sums with negatives | [Prefix sum](../03-prefix-sum.md) |
| Count subarrays with sum (or balance) k | [Hashing: counting](../06-hash-counting.md) |
| "Have I seen it?", complements, duplicates | [Hashing: checking for existence](../05-hash-existence.md) |
| Group items that are "the same" | [Hashing: grouping and keys](../07-hash-grouping.md) |
| Middle, cycle, k-th from end of a list | [Fast and slow pointers](../08-fast-slow-pointers.md) |
| Reverse all or part of a list | [Reversing a linked list](../09-list-reversal.md) |
| Matching brackets, undo, nested decode | [Stacks](../11-stack.md) |
| Next greater / smaller, spans, window max | [Monotonic stack and queue](../13-monotonic.md) |
| Answer for a node depends on its children | [Binary trees: DFS](../14-tree-dfs.md) |
| Anything per level of a tree | [Binary trees: BFS](../15-tree-bfs.md) |
| Input is a BST | [Binary search trees](../16-bst.md) |
| Components, islands, reachability | [Graphs: DFS](../17-graph-dfs.md) |
| Fewest steps, equal edge costs | [Graphs: BFS and shortest path](../18-graph-bfs.md) |
| Fewest moves between states (words, locks) | [Implicit graphs (state space)](../19-implicit-graphs.md) |
| Prerequisites, ordering, cycle in a directed graph | [Topological sort](../20-topological-sort.md) |
| Connectivity growing edge by edge, redundant edge | [Union find (disjoint set)](../21-union-find.md) |
| Shortest path with different weights | [Dijkstra's shortest path](../22-dijkstra.md) |
| Repeatedly take the max / min and put it back | [Heaps: repeated min or max](../23-heap-basics.md) |
| k largest / smallest / most frequent | [Heaps: top k](../24-top-k.md) |
| Running median, merge k sorted lists | [Two heaps and k-way merge](../25-two-heaps-kway.md) |
| Obvious best local choice after sorting | [Greedy](../26-greedy.md) |
| Overlapping ranges, meeting rooms | [Intervals](../27-intervals.md) |
| Sorted data, O(log n) required | [Binary search on arrays](../28-binary-search-arrays.md) |
| "Minimum maximum", smallest speed / capacity that works | [Binary search on the answer](../29-binary-search-answer.md) |
| Return ALL subsets / permutations / combinations | [Backtracking: generating all candidates](../30-backtracking-generation.md) |
| Board puzzles, sums to target with limits | [Backtracking: constrained search](../31-backtracking-constrained.md) |
| Count ways / min cost to reach i, greedy fails | [Dynamic programming: 1D](../32-dp-1d.md) |
| Future depends on more than the index (holding, turns) | [Dynamic programming: multiple states](../33-dp-multi-state.md) |
| Grid paths, two strings, palindromes | [Dynamic programming: grids and two strings](../34-dp-grid-strings.md) |
| Many range add updates, read at the end | [Difference array](../35-difference-array.md) |
| Prefix queries over many words | [Tries](../36-trie.md) |
| Appears twice except one, subsets as masks | [Bit manipulation](../37-bit-manipulation.md) |
| Answer modulo 10^9 + 7 | [Modular arithmetic](../38-modular-arithmetic.md) |

## When stuck

1. Brute force first, out loud. Name its cost.
2. Ask what work it repeats. A map, prefix or memo usually removes it.
3. Check the constraints table for the target complexity.
4. Sorting is allowed unless the original order matters.
