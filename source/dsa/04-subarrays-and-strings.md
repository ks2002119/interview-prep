# 4. Strings, subarrays and subsequences

*Arrays and strings*

**In one line:** Know which kind of piece the problem asks for: it decides between a window, a map, DP or greedy.

![Strings, subarrays and subsequences diagram](visuals/subarray_types.svg)

## Spot it when

- The words substring / subarray (contiguous) vs subsequence (order kept, gaps allowed)
- Building a string step by step
- Counting how many pieces satisfy a rule

## How it works

1. Strings are immutable in Python and Java: collect parts in a list and `''.join` once at the end.
2. Subarray or substring: think sliding window, prefix sums, or a hash map of prefix states.
3. Subsequence: think two pointers (is it a subsequence?), greedy, or DP (longest / count).
4. Count subarrays: add the number ending at each index rather than enumerating them.

## Template (Python)

```python
# string building: O(n), not O(n^2)
parts = []
for ch in s:
    if keep(ch):
        parts.append(ch)
result = "".join(parts)

# is t a subsequence of s?  two pointers
def is_subsequence(t, s):
    i = 0
    for ch in s:
        if i < len(t) and t[i] == ch:
            i += 1
    return i == len(t)
```

**Cost:** Concatenating in a loop is O(n^2) in total; join is O(n). Enumerating all subarrays is O(n^2), all subsequences O(2^n).

## Traps

- "Subsequence" in a problem title almost never means a sliding window.
- Sorting is allowed when only counts matter (anagrams), not when order matters.
- Check the character set: 26 lowercase letters means a fixed-size array beats a hash map.

## Problems (12)

0 taught in the course, 0 from the course's bonus list, 12 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1768 | [Merge Strings Alternately](https://leetcode.com/problems/merge-strings-alternately/) | Extra practice |
| 1431 | [Kids With the Greatest Number of Candies](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies/) | Extra practice |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | Extra practice |
| 443 | [String Compression](https://leetcode.com/problems/string-compression/) | Extra practice |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Extra practice |
| 1143 | [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/) | Extra practice |
| 300 | [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Extra practice |
| 53 | [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/) | Extra practice |
| 152 | [Maximum Product Subarray](https://leetcode.com/problems/maximum-product-subarray/) | Extra practice |
| 5 | [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/) | Extra practice |
| 647 | [Palindromic Substrings](https://leetcode.com/problems/palindromic-substrings/) | Extra practice |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Extra practice |

Previous: [Prefix sum](03-prefix-sum.md) · Next: [Hashing: checking for existence](05-hash-existence.md)
