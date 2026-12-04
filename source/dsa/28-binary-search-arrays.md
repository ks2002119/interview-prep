# 28. Binary search on arrays

*Binary search*

**In one line:** On sorted data, compare with the middle and discard half: O(log n).

![Binary search on arrays diagram](visuals/binary_search.svg)

## Spot it when

- The input is sorted (or sorted then rotated)
- Find a target, an insert position, the first or last occurrence
- Many queries against a sorted list (sort once, then binary search each)
- O(log n) is required

## How it works

1. Pick a loop style and stick to it. The lower-bound form below never off-by-ones.
2. `lo = 0`, `hi = n` (one past the end). While `lo < hi`: `mid = (lo + hi) // 2`.
3. If `a[mid] < target`: `lo = mid + 1`, else `hi = mid`.
4. `lo` is the first index with `a[lo] >= target` (insert position). Python: `bisect_left`.

## Template (Python)

```python
def lower_bound(a, target):              # first index with a[i] >= target
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

from bisect import bisect_left, bisect_right
# count of x in sorted a: bisect_right(a, x) - bisect_left(a, x)
```

**Cost:** O(log n) per search. Sorting first costs O(n log n).

## Traps

- Infinite loops come from `lo = mid` with `mid` rounding down; use the template above.
- Rotated arrays: one half is always sorted; check which half and whether the target is in it.
- 2D sorted matrix: treat it as one flat array of length rows x cols.

## Problems (18)

2 taught in the course, 8 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 35 | [Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Course lesson |
| 2389 | [Longest Subsequence With Limited Sum](https://leetcode.com/problems/longest-subsequence-with-limited-sum/) | Course lesson |
| 374 | [Guess Number Higher or Lower](https://leetcode.com/problems/guess-number-higher-or-lower/) | Course bonus |
| 1855 | [Maximum Distance Between a Pair of Values](https://leetcode.com/problems/maximum-distance-between-a-pair-of-values/) | Course bonus |
| 2476 | [Closest Nodes Queries in a Binary Search Tree](https://leetcode.com/problems/closest-nodes-queries-in-a-binary-search-tree/) | Course bonus |
| 2250 | [Count Number of Rectangles Containing Each Point](https://leetcode.com/problems/count-number-of-rectangles-containing-each-point/) | Course bonus |
| 1533 | [Find the Index of the Large Integer](https://leetcode.com/problems/find-the-index-of-the-large-integer/) | Course bonus |
| 540 | [Single Element in a Sorted Array](https://leetcode.com/problems/single-element-in-a-sorted-array/) | Course bonus |
| 33 | [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/) | Course bonus |
| 2251 | [Number of Flowers in Full Bloom](https://leetcode.com/problems/number-of-flowers-in-full-bloom/) | Course bonus |
| 704 | [Binary Search](https://leetcode.com/problems/binary-search/) | Extra practice |
| 74 | [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/) | Extra practice |
| 2300 | [Successful Pairs of Spells and Potions](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/) | Extra practice |
| 34 | [Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Extra practice |
| 153 | [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/) | Extra practice |
| 162 | [Find Peak Element](https://leetcode.com/problems/find-peak-element/) | Extra practice |
| 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Extra practice |
| 4 | [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/) | Extra practice |

Previous: [Intervals](27-intervals.md) · Next: [Binary search on the answer](29-binary-search-answer.md)
