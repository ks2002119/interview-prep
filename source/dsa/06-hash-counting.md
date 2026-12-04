# 6. Hashing: counting

*Hashing*

**In one line:** Count frequencies with a map; count subarrays by storing how often each prefix state has appeared.

![Hashing: counting diagram](visuals/hash_counting.svg)

## Spot it when

- Frequencies, "most common", "appears exactly k times"
- Anagrams and permutations of a string
- Number of subarrays with sum k (works with negatives)
- Balanced counts: equal 0s and 1s

## How it works

1. Frequency: `counts[x] += 1` in one pass (Counter in Python).
2. Subarray count: keep `curr` prefix sum and a map `prefix_count`, seeded with `{0: 1}`.
3. At each index add `prefix_count[curr - k]` to the answer, then record `curr`.
4. Window + counts: a sliding window whose state is a frequency map.

## Template (Python)

```python
from collections import Counter, defaultdict

def subarray_sum_equals_k(nums, k):
    counts = defaultdict(int)
    counts[0] = 1                        # empty prefix
    curr = answer = 0
    for x in nums:
        curr += x
        answer += counts[curr - k]
        counts[curr] += 1
    return answer

def longest_with_at_most_k_distinct(s, k):
    counts = defaultdict(int)
    left = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        while len(counts) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best
```

**Cost:** O(n) time, O(n) memory (O(alphabet) for character counts).

## Traps

- Forgetting `counts[0] = 1` misses subarrays that start at index 0.
- Delete keys that drop to zero if you use `len(counts)` as "distinct".
- Equal 0s and 1s: map 0 to -1, then it is "subarray sum equals 0".

## Problems (23)

7 taught in the course, 10 from the course's bonus list, 6 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 2225 | [Find Players With Zero or One Losses](https://leetcode.com/problems/find-players-with-zero-or-one-losses/) | Course lesson |
| 1133 | [Largest Unique Number](https://leetcode.com/problems/largest-unique-number/) | Course lesson |
| 1189 | [Maximum Number of Balloons](https://leetcode.com/problems/maximum-number-of-balloons/) | Course lesson |
| 525 | [Contiguous Array](https://leetcode.com/problems/contiguous-array/) | Course lesson |
| 383 | [Ransom Note](https://leetcode.com/problems/ransom-note/) | Course lesson |
| 771 | [Jewels and Stones](https://leetcode.com/problems/jewels-and-stones/) | Course lesson |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Course lesson |
| 1748 | [Sum of Unique Elements](https://leetcode.com/problems/sum-of-unique-elements/) | Course bonus |
| 3005 | [Count Elements With Maximum Frequency](https://leetcode.com/problems/count-elements-with-maximum-frequency/) | Course bonus |
| 1394 | [Find Lucky Integer in an Array](https://leetcode.com/problems/find-lucky-integer-in-an-array/) | Course bonus |
| 1207 | [Unique Number of Occurrences](https://leetcode.com/problems/unique-number-of-occurrences/) | Course bonus |
| 451 | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) | Course bonus |
| 2958 | [Length of Longest Subarray With at Most K Frequency](https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/) | Course bonus |
| 1512 | [Number of Good Pairs](https://leetcode.com/problems/number-of-good-pairs/) | Course bonus |
| 930 | [Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum/) | Course bonus |
| 1695 | [Maximum Erasure Value](https://leetcode.com/problems/maximum-erasure-value/) | Course bonus |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Course bonus |
| 1941 | [Check if All Characters Have Equal Number of Occurrences](https://leetcode.com/problems/check-if-all-characters-have-equal-number-of-occurrences/) | Extra practice |
| 560 | [Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Extra practice |
| 1248 | [Count Number of Nice Subarrays](https://leetcode.com/problems/count-number-of-nice-subarrays/) | Extra practice |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Extra practice |
| 347 | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Extra practice |
| 2352 | [Equal Row and Column Pairs](https://leetcode.com/problems/equal-row-and-column-pairs/) | Extra practice |

Previous: [Hashing: checking for existence](05-hash-existence.md) · Next: [Hashing: grouping and keys](07-hash-grouping.md)
