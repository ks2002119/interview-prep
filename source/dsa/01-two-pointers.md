# 1. Two pointers

*Arrays and strings*

**In one line:** Two indexes walk the input so each step rules out work. One pass, O(1) extra memory.

![Two pointers diagram](visuals/two_pointers.svg)

## Spot it when

- Input is sorted, or you can sort it
- Pair or triple that meets a target (sum, difference)
- Compare from both ends: palindromes, reversing in place
- Two sorted inputs to merge or intersect
- Remove or move elements in place

## How it works

1. Opposite ends: `left = 0`, `right = n - 1`. Move the pointer whose move can improve the answer.
2. Two inputs: one pointer per input. Each step consumes the smaller head.
3. Same direction (read/write): `write` marks where the next kept element goes; `read` scans.
4. Stop when the pointers cross or one input runs out.

## Template (Python)

```python
def pair_with_sum(nums, target):       # nums is sorted
    left, right = 0, len(nums) - 1
    while left < right:
        s = nums[left] + nums[right]
        if s == target:
            return left, right
        if s < target:
            left += 1        # need a bigger sum
        else:
            right -= 1       # need a smaller sum
    return None

def merge(a, b):                         # two sorted inputs
    i = j = 0
    out = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            out.append(a[i]); i += 1
        else:
            out.append(b[j]); j += 1
    return out + a[i:] + b[j:]
```

**Cost:** O(n) time, O(1) extra memory (O(n log n) if you sort first).

## Traps

- Sorting loses original indexes: store (value, index) pairs if the answer needs indexes.
- 3Sum: skip duplicate values after moving a pointer, or you emit duplicate triples.
- Use `left < right` for pairs; `<=` only when a single middle element is meaningful.

## Problems (20)

2 taught in the course, 5 from the course's bonus list, 13 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | Course lesson |
| 977 | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) | Course lesson |
| 557 | [Reverse Words in a String III](https://leetcode.com/problems/reverse-words-in-a-string-iii/) | Course bonus |
| 917 | [Reverse Only Letters](https://leetcode.com/problems/reverse-only-letters/) | Course bonus |
| 2540 | [Minimum Common Value](https://leetcode.com/problems/minimum-common-value/) | Course bonus |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Course bonus |
| 2000 | [Reverse Prefix of Word](https://leetcode.com/problems/reverse-prefix-of-word/) | Course bonus |
| 125 | [Valid Palindrome](https://leetcode.com/problems/valid-palindrome/) | Extra practice |
| 167 | [Two Sum II - Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Extra practice |
| 392 | [Is Subsequence](https://leetcode.com/problems/is-subsequence/) | Extra practice |
| 88 | [Merge Sorted Array](https://leetcode.com/problems/merge-sorted-array/) | Extra practice |
| 26 | [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/) | Extra practice |
| 27 | [Remove Element](https://leetcode.com/problems/remove-element/) | Extra practice |
| 75 | [Sort Colors](https://leetcode.com/problems/sort-colors/) | Extra practice |
| 11 | [Container With Most Water](https://leetcode.com/problems/container-with-most-water/) | Extra practice |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Extra practice |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Extra practice |
| 18 | [4Sum](https://leetcode.com/problems/4sum/) | Extra practice |
| 680 | [Valid Palindrome II](https://leetcode.com/problems/valid-palindrome-ii/) | Extra practice |
| 42 | [Trapping Rain Water](https://leetcode.com/problems/trapping-rain-water/) | Extra practice |

Next: [Sliding window](02-sliding-window.md)
