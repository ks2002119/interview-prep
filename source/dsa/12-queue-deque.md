# 12. Queues and deques

*Stacks and queues*

**In one line:** First in, first out. A deque adds O(1) pushes and pops at both ends.

![Queues and deques diagram](visuals/queue.svg)

## Spot it when

- Process in arrival order
- Sliding time windows ("calls in the last 3000 ms")
- Moving averages over a stream
- Round-robin simulation
- BFS (see Graphs)

## How it works

1. Append new items on the right.
2. Pop expired or processed items from the left.
3. Keep a running aggregate (sum, count) updated on every push and pop.

## Template (Python)

```python
from collections import deque

class MovingAverage:
    def __init__(self, size):
        self.q, self.size, self.total = deque(), size, 0
    def next(self, val):
        self.q.append(val)
        self.total += val
        if len(self.q) > self.size:
            self.total -= self.q.popleft()
        return self.total / len(self.q)
```

**Cost:** O(1) per push and pop with a deque.

## Traps

- `list.pop(0)` is O(n) in Python; use `collections.deque`.
- Circular queue design: track head index and size, not head and tail, to avoid full/empty ambiguity.

## Problems (8)

1 taught in the course, 2 from the course's bonus list, 5 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 346 | [Moving Average from Data Stream](https://leetcode.com/problems/moving-average-from-data-stream/) | Course lesson |
| 225 | [Implement Stack using Queues](https://leetcode.com/problems/implement-stack-using-queues/) | Course bonus |
| 649 | [Dota2 Senate](https://leetcode.com/problems/dota2-senate/) | Course bonus |
| 933 | [Number of Recent Calls](https://leetcode.com/problems/number-of-recent-calls/) | Extra practice |
| 622 | [Design Circular Queue](https://leetcode.com/problems/design-circular-queue/) | Extra practice |
| 641 | [Design Circular Deque](https://leetcode.com/problems/design-circular-deque/) | Extra practice |
| 950 | [Reveal Cards In Increasing Order](https://leetcode.com/problems/reveal-cards-in-increasing-order/) | Extra practice |
| 1823 | [Find the Winner of the Circular Game](https://leetcode.com/problems/find-the-winner-of-the-circular-game/) | Extra practice |

Previous: [Stacks](11-stack.md) · Next: [Monotonic stack and queue](13-monotonic.md)
