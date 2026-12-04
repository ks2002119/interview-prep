# 7. Hashing: grouping and keys

*Hashing*

**In one line:** Pick a canonical key so items that belong together land in the same bucket.

![Hashing: grouping and keys diagram](visuals/hash_existence.svg)

## Spot it when

- Group things that are "the same" under some rule (anagrams, same digit sum, same pattern)
- Bijection checks: each a maps to one b and back
- Design problems needing O(1) lookup plus order (LRU)

## How it works

1. Define the key: sorted string, character-count tuple, digit sum, normalised shape.
2. `groups[key].append(item)` in one pass.
3. Bijection: keep two maps (a to b and b to a) and check both directions.
4. LRU cache: hash map to nodes of a doubly linked list (or OrderedDict).

## Template (Python)

```python
from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups[tuple(sorted(w))].append(w)   # canonical key
    return list(groups.values())

def word_pattern(pattern, words):
    if len(pattern) != len(words):
        return False
    a2b, b2a = {}, {}
    for a, b in zip(pattern, words):
        if a2b.setdefault(a, b) != b or b2a.setdefault(b, a) != a:
            return False
    return True
```

**Cost:** O(n x key cost): sorting each word costs O(L log L); a 26-count tuple costs O(L).

## Traps

- One-directional map passes "abba" vs "dog dog dog dog": you need both directions.
- Mutable keys (lists, sets) cannot be dict keys in Python.

## Problems (11)

0 taught in the course, 4 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 205 | [Isomorphic Strings](https://leetcode.com/problems/isomorphic-strings/) | Course bonus |
| 290 | [Word Pattern](https://leetcode.com/problems/word-pattern/) | Course bonus |
| 791 | [Custom Sort String](https://leetcode.com/problems/custom-sort-string/) | Course bonus |
| 1657 | [Determine if Two Strings Are Close](https://leetcode.com/problems/determine-if-two-strings-are-close/) | Course bonus |
| 49 | [Group Anagrams](https://leetcode.com/problems/group-anagrams/) | Extra practice |
| 2342 | [Max Sum of a Pair With Equal Sum of Digits](https://leetcode.com/problems/max-sum-of-a-pair-with-equal-sum-of-digits/) | Extra practice |
| 2352 | [Equal Row and Column Pairs](https://leetcode.com/problems/equal-row-and-column-pairs/) | Extra practice |
| 2007 | [Find Original Array From Doubled Array](https://leetcode.com/problems/find-original-array-from-doubled-array/) | Extra practice |
| 146 | [LRU Cache](https://leetcode.com/problems/lru-cache/) | Extra practice |
| 981 | [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/) | Extra practice |
| 554 | [Brick Wall](https://leetcode.com/problems/brick-wall/) | Extra practice |

Previous: [Hashing: counting](06-hash-counting.md) · Next: [Fast and slow pointers](08-fast-slow-pointers.md)
