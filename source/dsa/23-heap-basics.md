# 23. Heaps: repeated min or max

*Heaps*

**In one line:** A heap gives the smallest (or largest) item in O(1) and removes it in O(log n), even as items change.

![Heaps: repeated min or max diagram](visuals/heap.svg)

## Spot it when

- Repeatedly take the largest or smallest, change it, put it back
- Schedule by earliest finish or highest priority
- Merge or combine the two cheapest items
- Simulations where the best choice changes after every step

## How it works

1. Python `heapq` is a min-heap. For a max-heap push negatives.
2. `heapify(list)` in O(n), then pop and push as the process runs.
3. Push tuples `(priority, tiebreak, item)` to order by priority.

## Template (Python)

```python
import heapq

def last_stone_weight(stones):
    heap = [-s for s in stones]          # max-heap via negation
    heapq.heapify(heap)
    while len(heap) > 1:
        a = -heapq.heappop(heap)
        b = -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0
```

**Cost:** push / pop O(log n), peek O(1), heapify O(n).

## Traps

- Tuples compare element by element: add a counter tiebreak when items aren't comparable.
- Python has no decrease-key; push a new entry and skip stale ones on pop.

## Problems (15)

2 taught in the course, 5 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1962 | [Remove Stones to Minimize the Total](https://leetcode.com/problems/remove-stones-to-minimize-the-total/) | Course lesson |
| 1167 | [Minimum Cost to Connect Sticks](https://leetcode.com/problems/minimum-cost-to-connect-sticks/) | Course lesson |
| 1845 | [Seat Reservation Manager](https://leetcode.com/problems/seat-reservation-manager/) | Course bonus |
| 2336 | [Smallest Number in Infinite Set](https://leetcode.com/problems/smallest-number-in-infinite-set/) | Course bonus |
| 2182 | [Construct String With Repeat Limit](https://leetcode.com/problems/construct-string-with-repeat-limit/) | Course bonus |
| 2462 | [Total Cost to Hire K Workers](https://leetcode.com/problems/total-cost-to-hire-k-workers/) | Course bonus |
| 2402 | [Meeting Rooms III](https://leetcode.com/problems/meeting-rooms-iii/) | Course bonus |
| 1046 | [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/) | Extra practice |
| 2208 | [Minimum Operations to Halve Array Sum](https://leetcode.com/problems/minimum-operations-to-halve-array-sum/) | Extra practice |
| 621 | [Task Scheduler](https://leetcode.com/problems/task-scheduler/) | Extra practice |
| 767 | [Reorganize String](https://leetcode.com/problems/reorganize-string/) | Extra practice |
| 253 | [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/) | Extra practice |
| 1834 | [Single-Threaded CPU](https://leetcode.com/problems/single-threaded-cpu/) | Extra practice |
| 502 | [IPO](https://leetcode.com/problems/ipo/) | Extra practice |
| 871 | [Minimum Number of Refueling Stops](https://leetcode.com/problems/minimum-number-of-refueling-stops/) | Extra practice |

Previous: [Dijkstra's shortest path](22-dijkstra.md) · Next: [Heaps: top k](24-top-k.md)
