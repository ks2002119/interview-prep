# 27. Intervals

*Greedy*

**In one line:** Sort by start (or end), then sweep once, merging or counting overlaps.

![Intervals diagram](visuals/intervals.svg)

## Spot it when

- Merge overlapping ranges, insert a new range
- Meeting rooms: can one person attend all? how many rooms?
- Remove the fewest intervals to stop overlaps
- Intersections of two interval lists

## How it works

1. Merge / insert: sort by start; extend the last merged interval when the next one overlaps.
2. Max non-overlapping (or fewest removals): sort by END and greedily keep the earliest finishing.
3. Rooms needed: sort starts and ends separately (or sweep +1/-1 events), track the running maximum.
4. Two lists: two pointers; the intersection is [max(starts), min(ends)] when valid.

## Template (Python)

```python
def merge(intervals):
    intervals.sort()
    out = []
    for s, e in intervals:
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out

def erase_overlap(intervals):          # fewest removals
    intervals.sort(key=lambda x: x[1])
    removed, end = 0, float("-inf")
    for s, e in intervals:
        if s >= end:
            end = e
        else:
            removed += 1
    return removed
```

**Cost:** O(n log n) for the sort, O(n) for the sweep.

## Traps

- Decide whether touching endpoints ([1,2] and [2,3]) overlap: problems differ.
- Sorting by start vs end is the whole trick; pick based on the goal (merge vs keep max).

## Problems (11)

1 taught in the course, 0 from the course's bonus list, 10 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 57 | [Insert Interval](https://leetcode.com/problems/insert-interval/) | Course lesson |
| 56 | [Merge Intervals](https://leetcode.com/problems/merge-intervals/) | Extra practice |
| 252 | [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/) | Extra practice |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Extra practice |
| 435 | [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Extra practice |
| 452 | [Minimum Number of Arrows to Burst Balloons](https://leetcode.com/problems/minimum-number-of-arrows-to-burst-balloons/) | Extra practice |
| 986 | [Interval List Intersections](https://leetcode.com/problems/interval-list-intersections/) | Extra practice |
| 1288 | [Remove Covered Intervals](https://leetcode.com/problems/remove-covered-intervals/) | Extra practice |
| 759 | [Employee Free Time](https://leetcode.com/problems/employee-free-time/) | Extra practice |
| 2402 | [Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii/) | Extra practice |
| 1851 | [Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/) | Extra practice |

Previous: [Greedy](26-greedy.md) · Next: [Binary search on arrays](28-binary-search-arrays.md)
