# 34. Dynamic programming: grids and two strings

*Dynamic programming*

**In one line:** A 2D table: grid cells, or prefixes of two strings. Each cell combines its neighbours above and to the left.

![Dynamic programming: grids and two strings diagram](visuals/dp_grid.svg)

## Spot it when

- Count paths or min path sum in a grid moving right/down
- Two strings: LCS, edit distance, interleaving
- Palindromic substrings or subsequences (interval DP over i..j)
- Largest square of 1s

## How it works

1. Grid: `dp[r][c]` from `dp[r-1][c]` and `dp[r][c-1]` (and diagonal if allowed).
2. Strings: `dp[i][j]` over prefixes `a[:i]`, `b[:j]`; match moves diagonally, mismatch takes the best neighbour.
3. Initialise row 0 and column 0 carefully (empty prefix, first row of the grid).
4. Roll to one row when only the previous row is needed.

## Template (Python)

```python
def unique_paths_with_obstacles(grid):
    R, C = len(grid), len(grid[0])
    dp = [0] * C
    dp[0] = 1
    for r in range(R):
        for c in range(C):
            if grid[r][c] == 1:
                dp[c] = 0
            elif c > 0:
                dp[c] += dp[c - 1]       # above (old dp[c]) + left
    return dp[-1]

def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]
```

**Cost:** O(rows x cols) or O(len(a) x len(b)) time; memory reducible to one row.

## Traps

- Off-by-one between string index i-1 and table index i.
- Interval DP (palindromes): fill by increasing length, not by row.

## Problems (16)

2 taught in the course, 2 from the course's bonus list, 12 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 63 | [Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Course lesson |
| 931 | [Minimum Falling Path Sum](https://leetcode.com/problems/minimum-falling-path-sum/) | Course lesson |
| 1035 | [Uncrossed Lines](https://leetcode.com/problems/uncrossed-lines/) | Course bonus |
| 221 | [Maximal Square](https://leetcode.com/problems/maximal-square/) | Course bonus |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Extra practice |
| 64 | [Minimum Path Sum](https://leetcode.com/problems/minimum-path-sum/) | Extra practice |
| 120 | [Triangle](https://leetcode.com/problems/triangle/) | Extra practice |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Extra practice |
| 72 | [Edit Distance](https://leetcode.com/problems/edit-distance/) | Extra practice |
| 583 | [Delete Operation for Two Strings](https://leetcode.com/problems/delete-operation-for-two-strings/) | Extra practice |
| 97 | [Interleaving String](https://leetcode.com/problems/interleaving-string/) | Extra practice |
| 516 | [Longest Palindromic Subsequence](https://leetcode.com/problems/longest-palindromic-subsequence/) | Extra practice |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Extra practice |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Extra practice |
| 174 | [Dungeon Game](https://leetcode.com/problems/dungeon-game/) | Extra practice |
| 10 | [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/) | Extra practice |

Previous: [Dynamic programming: multiple states](33-dp-multi-state.md) · Next: [Difference array](35-difference-array.md)
