# 35. Difference array

*Bonus techniques*

**In one line:** Apply many range updates in O(1) each, then recover the final array with one prefix sum.

![Difference array diagram](visuals/difference_array.svg)

## Spot it when

- Many "add v to every element in [l, r]" updates, read the result at the end
- Counting how many intervals cover each point
- Capacity checks along a route (car pooling)

## How it works

1. `diff = [0] * (n + 1)`.
2. For each update (l, r, v): `diff[l] += v`, `diff[r + 1] -= v`.
3. Prefix-sum `diff` to get the final values.
4. Huge coordinate range? Use a sorted map of change points (sweep line) instead.

## Template (Python)

```python
def apply_ranges(n, updates):          # updates: (l, r, v), inclusive
    diff = [0] * (n + 1)
    for l, r, v in updates:
        diff[l] += v
        diff[r + 1] -= v
    out, run = [], 0
    for i in range(n):
        run += diff[i]
        out.append(run)
    return out
```

**Cost:** O(1) per update, O(n) to materialise.

## Traps

- Size n + 1 so `r + 1` never overflows.
- Half-open vs closed ranges: car pooling drop-offs happen at `to`, so subtract at `to`, not `to + 1`.

## Problems (7)

0 taught in the course, 0 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 370 | [Range Addition](https://leetcode.com/problems/range-addition/) | Extra practice |
| 1094 | [Car Pooling](https://leetcode.com/problems/car-pooling/) | Extra practice |
| 1109 | [Corporate Flight Bookings](https://leetcode.com/problems/corporate-flight-bookings/) | Extra practice |
| 2381 | [Shifting Letters II](https://leetcode.com/problems/shifting-letters-ii/) | Extra practice |
| 2251 | [Number of Flowers in Full Bloom](https://leetcode.com/problems/number-of-flowers-in-full-bloom/) | Extra practice |
| 1854 | [Maximum Population Year](https://leetcode.com/problems/maximum-population-year/) | Extra practice |
| 732 | [My Calendar III](https://leetcode.com/problems/my-calendar-iii/) | Extra practice |

Previous: [Dynamic programming: grids and two strings](34-dp-grid-strings.md) · Next: [Tries](36-trie.md)
