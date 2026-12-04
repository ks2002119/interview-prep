# 31. Backtracking: constrained search

*Backtracking*

**In one line:** Same choose / explore / undo loop, but prune hard: stop any branch that already breaks a rule.

![Backtracking: constrained search diagram](visuals/constrained_bt.svg)

## Spot it when

- Sum to a target with limits (combination sums)
- Board puzzles: N-Queens, Sudoku, word search
- Valid strings: parentheses, IP addresses, palindrome partitions
- Fair distribution with a small n

## How it works

1. Carry the remaining budget (target left, open brackets left) in the call.
2. Prune: return as soon as the remainder goes negative or a rule is broken.
3. Grids: mark the cell before recursing, restore it after.
4. Order choices (sort) so pruning kicks in early.

## Template (Python)

```python
def combination_sum(candidates, target):
    candidates.sort()
    out, path = [], []
    def backtrack(start, remaining):
        if remaining == 0:
            out.append(path[:]); return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break                    # sorted: no later c fits
            path.append(c)
            backtrack(i, remaining - c)  # i: reuse allowed
            path.pop()
    backtrack(0, target)
    return out

def generate_parentheses(n):
    out = []
    def bt(s, open_, close):
        if len(s) == 2 * n:
            out.append(s); return
        if open_ < n:     bt(s + "(", open_ + 1, close)
        if close < open_: bt(s + ")", open_, close + 1)
    bt("", 0, 0)
    return out
```

**Cost:** Exponential in the worst case; pruning is what makes it pass.

## Traps

- Restore grid cells on every return path.
- Word Search II: put the words in a trie and walk the board once, not once per word.

## Problems (16)

3 taught in the course, 5 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 22 | [Generate Parentheses](https://leetcode.com/problems/generate-parentheses/) | Course lesson |
| 967 | [Numbers With Same Consecutive Differences](https://leetcode.com/problems/numbers-with-same-consecutive-differences/) | Course lesson |
| 216 | [Combination Sum III](https://leetcode.com/problems/combination-sum-iii/) | Course lesson |
| 40 | [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/) | Course bonus |
| 2305 | [Fair Distribution of Cookies](https://leetcode.com/problems/fair-distribution-of-cookies/) | Course bonus |
| 93 | [Restore IP Addresses](https://leetcode.com/problems/restore-ip-addresses/) | Course bonus |
| 131 | [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/) | Course bonus |
| 980 | [Unique Paths III](https://leetcode.com/problems/unique-paths-iii/) | Course bonus |
| 39 | [Combination Sum](https://leetcode.com/problems/combination-sum/) | Extra practice |
| 79 | [Word Search](https://leetcode.com/problems/word-search/) | Extra practice |
| 51 | [N-Queens](https://leetcode.com/problems/n-queens/) | Extra practice |
| 52 | [N-Queens II](https://leetcode.com/problems/n-queens-ii/) | Extra practice |
| 37 | [Sudoku Solver](https://leetcode.com/problems/sudoku-solver/) | Extra practice |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Extra practice |
| 698 | [Partition to K Equal Sum Subsets](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/) | Extra practice |
| 473 | [Matchsticks to Square](https://leetcode.com/problems/matchsticks-to-square/) | Extra practice |

Previous: [Backtracking: generating all candidates](30-backtracking-generation.md) · Next: [Dynamic programming: 1D](32-dp-1d.md)
