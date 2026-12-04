# Big-O and constraints

The input size usually tells you the intended complexity (about 10^8 simple operations per second).

| n up to | Target | Usually means |
|---|---|---|
| 10 to 12 | O(n!) | Permutations, brute force |
| 20 to 25 | O(2^n) | Subsets, bitmask DP, backtracking |
| 100 to 500 | O(n^3) | Triple loop, interval DP, Floyd-Warshall |
| 1,000 to 5,000 | O(n^2) | Pairwise DP, nested loops |
| 10^5 to 10^6 | O(n log n) or O(n) | Sort, heap, binary search, two pointers, window, hashing |
| 10^9 and beyond | O(log n) or O(1) | Binary search on the answer, math |

## Data structure costs

| Structure | Access | Search | Insert | Delete | Notes |
|---|---|---|---|---|---|
| Array / list | O(1) | O(n) | O(n), append O(1) | O(n), pop end O(1) | Slicing copies |
| Hash map / set | n/a | O(1) avg | O(1) avg | O(1) avg | No order |
| Linked list | O(n) | O(n) | O(1) at a node | O(1) at a node | Needs the node |
| Stack / deque | O(1) ends | O(n) | O(1) ends | O(1) ends | `collections.deque` |
| Heap | O(1) top | O(n) | O(log n) | O(log n) top | `heapq` is a min-heap |
| Balanced BST | O(log n) | O(log n) | O(log n) | O(log n) | `sortedcontainers` outside interviews |
| Trie | n/a | O(L) | O(L) | O(L) | L = word length |

## Algorithm costs

| Algorithm | Time | Space |
|---|---|---|
| Sorting | O(n log n) | O(n) (Timsort) |
| Binary search | O(log n) | O(1) |
| BFS / DFS | O(V + E) | O(V) |
| Dijkstra (heap) | O((V + E) log V) | O(V) |
| Topological sort | O(V + E) | O(V) |
| Union find | about O(1) per op | O(n) |
| Subsets / permutations | O(n 2^n) / O(n n!) | O(n) recursion |

## Say it out loud

1. Time, then space, then which input made it worst.
2. Count the output when it dominates (all subsets is 2^n no matter what).
3. Recursion depth is space too.
