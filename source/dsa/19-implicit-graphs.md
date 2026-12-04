# 19. Implicit graphs (state space)

*Graphs*

**In one line:** No edge list is given: each state is a node and each legal move is an edge. BFS for fewest moves.

![Implicit graphs (state space) diagram](visuals/implicit_graph.svg)

## Spot it when

- "Minimum number of moves/mutations/turns" from a start state to a target
- States are strings, numbers or tuples you can change one step at a time
- Jumps in an array (index i reaches i + a[i] and i - a[i])

## How it works

1. Define the state (a string, an int, a tuple).
2. Write `neighbours(state)` that yields every state one move away.
3. BFS from the start; skip dead or invalid states; stop at the target.
4. Very large spaces: bidirectional BFS meets in the middle.

## Template (Python)

```python
from collections import deque

def min_moves(start, target, neighbours, banned=()):
    if start in banned:
        return -1
    q, seen = deque([(start, 0)]), {start, *banned}
    while q:
        state, d = q.popleft()
        if state == target:
            return d
        for nxt in neighbours(state):
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, d + 1))
    return -1
```

**Cost:** O(number of states x moves per state).

## Traps

- Count the state space first: 4-digit lock = 10^4 states, fine; 10^9 states, find another idea.
- Put banned states in `seen` at the start.

## Problems (9)

4 taught in the course, 0 from the course's bonus list, 5 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 433 | [Minimum Genetic Mutation](https://leetcode.com/problems/minimum-genetic-mutation/) | Course lesson |
| 1306 | [Jump Game III](https://leetcode.com/problems/jump-game-iii/) | Course lesson |
| 2101 | [Detonate the Maximum Bombs](https://leetcode.com/problems/detonate-the-maximum-bombs/) | Course lesson |
| 127 | [Word Ladder](https://leetcode.com/problems/word-ladder/) | Course lesson |
| 752 | [Open the Lock](https://leetcode.com/problems/open-the-lock/) | Extra practice |
| 1345 | [Jump Game IV](https://leetcode.com/problems/jump-game-iv/) | Extra practice |
| 773 | [Sliding Puzzle](https://leetcode.com/problems/sliding-puzzle/) | Extra practice |
| 279 | [Perfect Squares](https://leetcode.com/problems/perfect-squares/) | Extra practice |
| 2059 | [Minimum Operations to Convert Number](https://leetcode.com/problems/minimum-operations-to-convert-number/) | Extra practice |

Previous: [Graphs: BFS and shortest path](18-graph-bfs.md) · Next: [Topological sort](20-topological-sort.md)
