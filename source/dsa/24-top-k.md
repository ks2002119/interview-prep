# 24. Heaps: top k

*Heaps*

**In one line:** Keep a heap of size k: the k largest so far, with the k-th largest at the root.

![Heaps: top k diagram](visuals/top_k.svg)

## Spot it when

- k largest / smallest / most frequent / closest
- k-th largest in an array or a stream
- k is much smaller than n

## How it works

1. For the k largest, use a min-heap of size k.
2. Push each item; if the heap grows beyond k, pop the smallest.
3. At the end the heap holds the answer; its root is the k-th largest.
4. Alternatives: sort (O(n log n)), quickselect (O(n) average), bucket sort for frequencies.

## Template (Python)

```python
import heapq
from collections import Counter

def top_k_frequent(nums, k):
    heap = []
    for val, freq in Counter(nums).items():
        heapq.heappush(heap, (freq, val))
        if len(heap) > k:
            heapq.heappop(heap)          # drop the least frequent
    return [v for _, v in heap]

def kth_largest(nums, k):
    return heapq.nlargest(k, nums)[-1]
```

**Cost:** O(n log k) time, O(k) memory.

## Traps

- k largest needs a MIN-heap (to evict the smallest of the kept set), and the reverse for k smallest.
- Closest points: compare squared distances, no square roots.

## Problems (10)

3 taught in the course, 2 from the course's bonus list, 5 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 215 | [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Course lesson |
| 973 | [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/) | Course lesson |
| 703 | [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/) | Course lesson |
| 692 | [Top K Frequent Words](https://leetcode.com/problems/top-k-frequent-words/) | Course bonus |
| 373 | [Find K Pairs with Smallest Sums](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | Course bonus |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Extra practice |
| 658 | [Find K Closest Elements](https://leetcode.com/problems/find-k-closest-elements/) | Extra practice |
| 1481 | [Least Number of Unique Integers after K Removals](https://leetcode.com/problems/least-number-of-unique-integers-after-k-removals/) | Extra practice |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Extra practice |
| 378 | [Kth Smallest Element in a Sorted Matrix](https://leetcode.com/problems/kth-smallest-element-in-a-sorted-matrix/) | Extra practice |

Previous: [Heaps: repeated min or max](23-heap-basics.md) · Next: [Two heaps and k-way merge](25-two-heaps-kway.md)
