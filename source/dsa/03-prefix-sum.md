# 3. Prefix sum

*Arrays and strings*

**In one line:** Precompute running totals once; then the sum of any range is one subtraction.

![Prefix sum diagram](visuals/prefix_sum.svg)

## Spot it when

- Many range-sum queries on a fixed array
- "Sum of subarray" with negative numbers (sliding window fails)
- Split points: left part vs right part
- Running balance or altitude

## How it works

1. Build `prefix` with `prefix[0] = 0` and `prefix[i + 1] = prefix[i] + nums[i]`.
2. Range `i..j` inclusive is `prefix[j + 1] - prefix[i]`.
3. Combine with a hash map to count subarrays with a given sum (see Counting).
4. 2D: `P[r+1][c+1] = grid[r][c] + P[r][c+1] + P[r+1][c] - P[r][c]`.

## Template (Python)

```python
def build_prefix(nums):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return prefix

def range_sum(prefix, i, j):            # inclusive i..j
    return prefix[j + 1] - prefix[i]
```

**Cost:** Build O(n); each query O(1). O(n) extra memory (or O(1) if you only need a running total).

## Traps

- Off-by-one: the leading 0 makes `prefix` length n + 1.
- Prefix products break on zeros; handle them separately.
- Product of array except self: prefix from the left times suffix from the right, no division.

## Problems (15)

3 taught in the course, 3 from the course's bonus list, 9 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1480 | [Running Sum of 1d Array](https://leetcode.com/problems/running-sum-of-1d-array/) | Course lesson |
| 1413 | [Minimum Value to Get Positive Step by Step Sum](https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/) | Course lesson |
| 2090 | [K Radius Subarray Averages](https://leetcode.com/problems/k-radius-subarray-averages/) | Course lesson |
| 1732 | [Find the Highest Altitude](https://leetcode.com/problems/find-the-highest-altitude/) | Course bonus |
| 724 | [Find Pivot Index](https://leetcode.com/problems/find-pivot-index/) | Course bonus |
| 303 | [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Course bonus |
| 2270 | [Number of Ways to Split Array](https://leetcode.com/problems/number-of-ways-to-split-array/) | Extra practice |
| 238 | [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/) | Extra practice |
| 304 | [Range Sum Query 2D - Immutable](https://leetcode.com/problems/range-sum-query-2d-immutable/) | Extra practice |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Extra practice |
| 525 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Extra practice |
| 974 | [Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Extra practice |
| 523 | [Continuous Subarray Sum](https://leetcode.com/problems/continuous-subarray-sum/) | Extra practice |
| 1248 | [Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/) | Extra practice |
| 1074 | [Number of Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/) | Extra practice |

Previous: [Sliding window](02-sliding-window.md) · Next: [Strings, subarrays and subsequences](04-subarrays-and-strings.md)
