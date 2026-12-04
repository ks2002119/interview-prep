# 13. Monotonic stack and queue

*Stacks and queues*

**In one line:** Keep a stack or deque sorted; each pop answers "next greater / smaller" for the popped item.

![Monotonic stack and queue diagram](visuals/monotonic.svg)

## Spot it when

- Next greater or next smaller element
- Span: how many days until warmer, since lower
- Maximum or minimum of every sliding window
- Sum of subarray minimums, largest rectangle

## How it works

1. Decide the order: for next greater keep the stack decreasing.
2. For each new item, pop while it breaks the order; the new item is the answer for each popped one.
3. Push the new item (store indexes so you can compute distances).
4. Window max: deque of indexes in decreasing value; drop the front when it leaves the window.

## Template (Python)

```python
def next_greater(nums):
    ans = [-1] * len(nums)
    stack = []                           # indexes, values decreasing
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        stack.append(i)
    return ans

from collections import deque
def window_max(nums, k):
    dq, out = deque(), []                # indexes, values decreasing
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out
```

**Cost:** O(n): each index is pushed once and popped at most once.

## Traps

- Store indexes, not values, when you need distances or window expiry.
- Strict vs non-strict comparison matters with duplicates (sum of subarray minimums).
- Circular arrays: loop twice over the indexes (i % n).

## Problems (17)

2 taught in the course, 7 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 496 | [Next Greater Element I](https://leetcode.com/problems/next-greater-element-i/) | Course lesson |
| 901 | [Online Stock Span](https://leetcode.com/problems/online-stock-span/) | Course lesson |
| 1475 | [Final Prices With a Special Discount in a Shop](https://leetcode.com/problems/final-prices-with-a-special-discount-in-a-shop/) | Course bonus |
| 1063 | [Number of Valid Subarrays](https://leetcode.com/problems/number-of-valid-subarrays/) | Course bonus |
| 1673 | [Find the Most Competitive Subsequence](https://leetcode.com/problems/find-the-most-competitive-subsequence/) | Course bonus |
| 1944 | [Number of Visible People in a Queue](https://leetcode.com/problems/number-of-visible-people-in-a-queue/) | Course bonus |
| 907 | [Sum of Subarray Minimums](https://leetcode.com/problems/sum-of-subarray-minimums/) | Course bonus |
| 2104 | [Sum of Subarray Ranges](https://leetcode.com/problems/sum-of-subarray-ranges/) | Course bonus |
| 2398 | [Maximum Number of Robots Within Budget](https://leetcode.com/problems/maximum-number-of-robots-within-budget/) | Course bonus |
| 739 | [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/) | Extra practice |
| 503 | [Next Greater Element II](https://leetcode.com/problems/next-greater-element-ii/) | Extra practice |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Extra practice |
| 1438 | [Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | Extra practice |
| 402 | [Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Extra practice |
| 84 | [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/) | Extra practice |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Extra practice |
| 862 | [Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Extra practice |

Previous: [Queues and deques](12-queue-deque.md) · Next: [Binary trees: DFS](14-tree-dfs.md)
