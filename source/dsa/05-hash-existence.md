# 5. Hashing: checking for existence

*Hashing*

**In one line:** A set or map answers "have I seen this?" in O(1), turning nested loops into one pass.

![Hashing: checking for existence diagram](visuals/hash_existence.svg)

## Spot it when

- "Does X exist", duplicates, first repeat
- Pairs that combine to a target (complement lookup)
- Fast membership test against a list of banned, valid or visited items

## How it works

1. Walk the input once.
2. For each item, check the set or map for what you need (the item itself, or its complement).
3. Then insert the current item so later items can find it.
4. Store an index or count as the map value when the answer needs more than yes or no.

## Template (Python)

```python
def two_sum(nums, target):
    seen = {}                            # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None

def has_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```

**Cost:** O(n) time on average, O(n) memory. Worst case O(n) per lookup with bad hashing, rarely relevant in interviews.

## Traps

- Check before you insert, or an element pairs with itself.
- Lists are not hashable in Python: use tuples (or a string key) for compound keys.
- For a fixed small alphabet a 26-length array is a faster, clearer "map".

## Problems (15)

3 taught in the course, 3 from the course's bonus list, 9 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1832 | [Check if the Sentence Is Pangram](https://leetcode.com/problems/check-if-the-sentence-is-pangram/) | Course lesson |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Course lesson |
| 1426 | [Counting Elements](https://leetcode.com/problems/counting-elements/) | Course lesson |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Course bonus |
| 1436 | [Destination City](https://leetcode.com/problems/destination-city/) | Course bonus |
| 1496 | [Path Crossing](https://leetcode.com/problems/path-crossing/) | Course bonus |
| 1 | [Two Sum](https://leetcode.com/problems/two-sum/) | Extra practice |
| 2351 | [First Letter to Appear Twice](https://leetcode.com/problems/first-letter-to-appear-twice/) | Extra practice |
| 219 | [Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/) | Extra practice |
| 349 | [Intersection of Two Arrays](https://leetcode.com/problems/intersection-of-two-arrays/) | Extra practice |
| 2248 | [Intersection of Multiple Arrays](https://leetcode.com/problems/intersection-of-multiple-arrays/) | Extra practice |
| 771 | [Jewels and Stones](https://leetcode.com/problems/jewels-and-stones/) | Extra practice |
| 128 | [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Extra practice |
| 36 | [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/) | Extra practice |
| 380 | [Insert Delete GetRandom O(1)](https://leetcode.com/problems/insert-delete-getrandom-o1/) | Extra practice |

Previous: [Strings, subarrays and subsequences](04-subarrays-and-strings.md) · Next: [Hashing: counting](06-hash-counting.md)
