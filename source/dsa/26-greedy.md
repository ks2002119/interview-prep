# 26. Greedy

*Greedy*

**In one line:** Make the locally best choice at each step and never revisit it. Usually sort first.

![Greedy diagram](visuals/greedy.svg)

## Spot it when

- Maximise or minimise a count or total with a simple obvious choice
- Sorting by one key makes the choice clear
- Assign / match / pair items (cookies to children, boats for people)
- Reach the end with the fewest jumps

## How it works

1. Find the greedy choice: biggest first, smallest first, earliest finish, best ratio.
2. Sort (or use a heap) so that choice is always at hand.
3. Take it, update the state, repeat.
4. Sanity-check with an exchange argument or a small counterexample before coding.

## Template (Python)

```python
def max_units(boxes, truck_size):     # boxes: [count, units_per_box]
    boxes.sort(key=lambda b: -b[1])      # densest first
    total = 0
    for count, units in boxes:
        take = min(count, truck_size)
        total += take * units
        truck_size -= take
        if truck_size == 0:
            break
    return total

def assign_cookies(greed, sizes):
    greed.sort(); sizes.sort()
    child = 0
    for s in sizes:
        if child < len(greed) and s >= greed[child]:
            child += 1
    return child
```

**Cost:** Usually O(n log n) for the sort, then O(n).

## Traps

- Greedy is easy to believe and often wrong (coin change with arbitrary coins needs DP). Test a counterexample.
- Two pointers after sorting is the typical shape for pairing problems.

## Problems (30)

4 taught in the course, 16 from the course's bonus list, 10 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1323 | [Maximum 69 Number](https://leetcode.com/problems/maximum-69-number/) | Course lesson |
| 1710 | [Maximum Units on a Truck](https://leetcode.com/problems/maximum-units-on-a-truck/) | Course lesson |
| 1196 | [How Many Apples Can You Put into the Basket](https://leetcode.com/problems/how-many-apples-can-you-put-into-the-basket/) | Course lesson |
| 1338 | [Reduce Array Size to The Half](https://leetcode.com/problems/reduce-array-size-to-the-half/) | Course lesson |
| 1833 | [Maximum Ice Cream Bars](https://leetcode.com/problems/maximum-ice-cream-bars/) | Course bonus |
| 409 | [Longest Palindrome](https://leetcode.com/problems/longest-palindrome/) | Course bonus |
| 455 | [Assign Cookies](https://leetcode.com/problems/assign-cookies/) | Course bonus |
| 1005 | [Maximize Sum Of Array After K Negations](https://leetcode.com/problems/maximize-sum-of-array-after-k-negations/) | Course bonus |
| 2410 | [Maximum Matching of Players With Trainers](https://leetcode.com/problems/maximum-matching-of-players-with-trainers/) | Course bonus |
| 1663 | [Smallest String With A Given Numeric Value](https://leetcode.com/problems/smallest-string-with-a-given-numeric-value/) | Course bonus |
| 2486 | [Append Characters to String to Make Subsequence](https://leetcode.com/problems/append-characters-to-string-to-make-subsequence/) | Course bonus |
| 2405 | [Optimal Partition of String](https://leetcode.com/problems/optimal-partition-of-string/) | Course bonus |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Course bonus |
| 2384 | [Largest Palindromic Number](https://leetcode.com/problems/largest-palindromic-number/) | Course bonus |
| 2178 | [Maximum Split of Positive Even Integers](https://leetcode.com/problems/maximum-split-of-positive-even-integers/) | Course bonus |
| 2139 | [Minimum Moves to Reach Target Score](https://leetcode.com/problems/minimum-moves-to-reach-target-score/) | Course bonus |
| 2457 | [Minimum Addition to Make Integer Beautiful](https://leetcode.com/problems/minimum-addition-to-make-integer-beautiful/) | Course bonus |
| 1024 | [Video Stitching](https://leetcode.com/problems/video-stitching/) | Course bonus |
| 2136 | [Earliest Possible Day of Full Bloom](https://leetcode.com/problems/earliest-possible-day-of-full-bloom/) | Course bonus |
| 1326 | [Minimum Number of Taps to Open to Water a Garden](https://leetcode.com/problems/minimum-number-of-taps-to-open-to-water-a-garden/) | Course bonus |
| 2294 | [Partition Array Such That Maximum Difference Is K](https://leetcode.com/problems/partition-array-such-that-maximum-difference-is-k/) | Extra practice |
| 881 | [Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Extra practice |
| 1029 | [Two City Scheduling](https://leetcode.com/problems/two-city-scheduling/) | Extra practice |
| 55 | [Jump Game](https://leetcode.com/problems/jump-game/) | Extra practice |
| 45 | [Jump Game II](https://leetcode.com/problems/jump-game-ii/) | Extra practice |
| 134 | [Gas Station](https://leetcode.com/problems/gas-station/) | Extra practice |
| 763 | [Partition Labels](https://leetcode.com/problems/partition-labels/) | Extra practice |
| 846 | [Hand of Straights](https://leetcode.com/problems/hand-of-straights/) | Extra practice |
| 135 | [Candy](https://leetcode.com/problems/candy/) | Extra practice |
| 402 | [Remove K Digits](https://leetcode.com/problems/remove-k-digits/) | Extra practice |

Previous: [Two heaps and k-way merge](25-two-heaps-kway.md) · Next: [Intervals](27-intervals.md)
