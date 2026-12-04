# 25. Two heaps and k-way merge

*Heaps*

**In one line:** Two heaps split data into halves (running median); one heap of list heads merges k sorted lists.

![Two heaps and k-way merge diagram](visuals/two_heaps.svg)

## Spot it when

- Running median of a stream
- Merge k sorted lists or arrays
- Smallest range covering k lists
- Sliding window median

## How it works

1. Median: `low` is a max-heap, `high` a min-heap. Push to low, move low's top to high, rebalance sizes.
2. Median is low's top (odd count) or the average of both tops.
3. K-way merge: push (value, list index, element index) for each list's head.
4. Pop the smallest, output it, push the next element from the same list.

## Template (Python)

```python
import heapq

class MedianFinder:
    def __init__(self):
        self.low, self.high = [], []     # low is a max-heap (negated)
    def add(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))
    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2

def merge_k(lists):
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    out = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return out
```

**Cost:** Median: O(log n) per add, O(1) per query. K-way merge: O(N log k) for N total elements.

## Traps

- Always route new values through one heap first, then rebalance, or halves get out of order.
- Linked-list nodes aren't comparable: include the index as a tiebreak.

## Problems (7)

0 taught in the course, 1 from the course's bonus list, 6 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 632 | [Smallest Range Covering Elements from K Lists](https://leetcode.com/problems/smallest-range-covering-elements-from-k-lists/) | Course bonus |
| 295 | [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Extra practice |
| 480 | [Sliding Window Median](https://leetcode.com/problems/sliding-window-median/) | Extra practice |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Extra practice |
| 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Extra practice |
| 373 | [Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | Extra practice |
| 502 | [IPO](https://leetcode.com/problems/ipo/) | Extra practice |

Previous: [Heaps: top k](24-top-k.md) · Next: [Greedy](26-greedy.md)
