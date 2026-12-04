# 30. Backtracking: generating all candidates

*Backtracking*

**In one line:** Build each candidate one choice at a time; after exploring a choice, undo it and try the next.

![Backtracking: generating all candidates diagram](visuals/backtracking.svg)

## Spot it when

- "Return all" subsets, permutations, combinations, paths
- Input is small (n <= 15 to 20)
- Every arrangement must be listed (so exponential output is expected)

## How it works

1. Write `backtrack(state)` where state is the partial answer (path) plus a position or `used` set.
2. If the path is complete, record a COPY.
3. For each valid next choice: add it, recurse, remove it.
4. Subsets/combinations pass a `start` index so you don't revisit earlier elements.

## Template (Python)

```python
def subsets(nums):
    out, path = [], []
    def backtrack(start):
        out.append(path[:])              # every node is a subset
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()                   # undo
    backtrack(0)
    return out

def permutations(nums):
    out, path, used = [], [], [False] * len(nums)
    def backtrack():
        if len(path) == len(nums):
            out.append(path[:]); return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True; path.append(x)
                backtrack()
                path.pop(); used[i] = False
    backtrack()
    return out
```

**Cost:** Subsets O(n x 2^n), permutations O(n x n!), combinations O(k x C(n, k)).

## Traps

- Append `path[:]`, not `path` (the list keeps changing).
- Duplicates in input: sort, then skip `nums[i] == nums[i-1]` at the same depth (`i > start`).
- Graph paths in a DAG need no visited set; general graphs do.

## Problems (12)

2 taught in the course, 3 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 797 | [All Paths From Source to Target](https://leetcode.com/problems/all-paths-from-source-to-target/) | Course lesson |
| 17 | [Letter Combinations of a Phone Number](https://leetcode.com/problems/letter-combinations-of-a-phone-number/) | Course lesson |
| 47 | [Permutations II](https://leetcode.com/problems/permutations-ii/) | Course bonus |
| 491 | [Non-decreasing Subsequences](https://leetcode.com/problems/non-decreasing-subsequences/) | Course bonus |
| 1415 | [The k-th Lexicographical String of All Happy Strings of Length n](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/) | Course bonus |
| 78 | [Subsets](https://leetcode.com/problems/subsets/) | Extra practice |
| 90 | [Subsets II](https://leetcode.com/problems/subsets-ii/) | Extra practice |
| 46 | [Permutations](https://leetcode.com/problems/permutations/) | Extra practice |
| 77 | [Combinations](https://leetcode.com/problems/combinations/) | Extra practice |
| 784 | [Letter Case Permutation](https://leetcode.com/problems/letter-case-permutation/) | Extra practice |
| 1863 | [Sum of All Subset XOR Totals](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | Extra practice |
| 2597 | [The Number of Beautiful Subsets](https://leetcode.com/problems/the-number-of-beautiful-subsets/) | Extra practice |

Previous: [Binary search on the answer](29-binary-search-answer.md) · Next: [Backtracking: constrained search](31-backtracking-constrained.md)
