# 29. Binary search on the answer

*Binary search*

**In one line:** When checking "can it be done with value x?" is easy and monotonic, binary search over x.

![Binary search on the answer diagram](visuals/binary_search_answer.svg)

## Spot it when

- "Minimum maximum" or "maximum minimum" wording
- Smallest speed / capacity / days that works
- A check(x) that is false, false, ..., true, true (or the reverse)
- Answer range is huge (up to 10^9)

## How it works

1. Find the range of possible answers [lo, hi].
2. Write `check(x)`: can we succeed with x? Usually a greedy O(n) pass.
3. Binary search for the first x where check is true (or last where it is true).
4. Total cost: O(n log(range)).

## Template (Python)

```python
def min_feasible(lo, hi, check):        # first x in [lo, hi] with check(x) True
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

import math
def min_eating_speed(piles, h):
    return min_feasible(1, max(piles),
                        lambda k: sum(math.ceil(p / k) for p in piles) <= h)
```

**Cost:** O(log(range) x cost of check).

## Traps

- Make sure check is monotonic, or binary search returns garbage.
- For "maximise the minimum", search for the last true: flip the comparisons (or negate).
- Use integer ceil `(p + k - 1) // k` to avoid float issues.

## Problems (18)

3 taught in the course, 8 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1283 | [Find the Smallest Divisor Given a Threshold](https://leetcode.com/problems/find-the-smallest-divisor-given-a-threshold/) | Course lesson |
| 1231 | [Divide Chocolate](https://leetcode.com/problems/divide-chocolate/) | Course lesson |
| 410 | [Split Array Largest Sum](https://leetcode.com/problems/split-array-largest-sum/) | Course lesson |
| 2187 | [Minimum Time to Complete Trips](https://leetcode.com/problems/minimum-time-to-complete-trips/) | Course bonus |
| 2226 | [Maximum Candies Allocated to K Children](https://leetcode.com/problems/maximum-candies-allocated-to-k-children/) | Course bonus |
| 2517 | [Maximum Tastiness of Candy Basket](https://leetcode.com/problems/maximum-tastiness-of-candy-basket/) | Course bonus |
| 2141 | [Maximum Running Time of N Computers](https://leetcode.com/problems/maximum-running-time-of-n-computers/) | Course bonus |
| 1482 | [Minimum Number of Days to Make m Bouquets](https://leetcode.com/problems/minimum-number-of-days-to-make-m-bouquets/) | Course bonus |
| 778 | [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/) | Course bonus |
| 1970 | [Last Day Where You Can Still Cross](https://leetcode.com/problems/last-day-where-you-can-still-cross/) | Course bonus |
| 2258 | [Escape the Spreading Fire](https://leetcode.com/problems/escape-the-spreading-fire/) | Course bonus |
| 875 | [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/) | Extra practice |
| 1011 | [Capacity To Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/) | Extra practice |
| 1631 | [Path With Minimum Effort](https://leetcode.com/problems/path-with-minimum-effort/) | Extra practice |
| 1870 | [Minimum Speed to Arrive on Time](https://leetcode.com/problems/minimum-speed-to-arrive-on-time/) | Extra practice |
| 2064 | [Minimized Maximum of Products Distributed to Any Store](https://leetcode.com/problems/minimized-maximum-of-products-distributed-to-any-store/) | Extra practice |
| 1552 | [Magnetic Force Between Two Balls](https://leetcode.com/problems/magnetic-force-between-two-balls/) | Extra practice |
| 774 | [Minimize Max Distance to Gas Station](https://leetcode.com/problems/minimize-max-distance-to-gas-station/) | Extra practice |

Previous: [Binary search on arrays](28-binary-search-arrays.md) · Next: [Backtracking: generating all candidates](30-backtracking-generation.md)
