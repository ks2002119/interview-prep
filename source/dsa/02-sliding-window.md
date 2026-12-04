# 2. Sliding window

*Arrays and strings*

**In one line:** A contiguous window grows on the right and shrinks on the left, so every element enters and leaves once.

![Sliding window diagram](visuals/sliding_window.svg)

## Spot it when

- Longest / shortest / count of subarrays or substrings
- A constraint on the window: sum <= k, at most k distinct, no repeats
- Fixed window size k (averages, maximums over every window)
- Brute force would check all O(n^2) subarrays

## How it works

1. Variable size: extend `right` every step and add `nums[right]` to the window state.
2. While the window breaks the rule, remove `nums[left]` and move `left` forward.
3. The window is now valid: update the answer.
4. Fixed size k: build the first k, then add one on the right and remove one on the left each step.
5. Counting: the number of valid windows ending at `right` is `right - left + 1`.

## Template (Python)

```python
def longest_window(nums, k):
    left = curr = best = 0
    for right, x in enumerate(nums):
        curr += x                       # add the new element
        while curr > k:                 # window invalid: shrink
            curr -= nums[left]
            left += 1
        best = max(best, right - left + 1)
    return best

def fixed_window_max_sum(nums, k):
    curr = sum(nums[:k])
    best = curr
    for i in range(k, len(nums)):
        curr += nums[i] - nums[i - k]   # slide by one
        best = max(best, curr)
    return best
```

**Cost:** O(n) time: each index enters and leaves the window once. Memory O(1), or O(alphabet) with a counter.

## Traps

- Shrinking only works if the condition is monotonic: adding elements can only make it worse (fails with negative numbers; use prefix sums instead).
- For "exactly k" counts, compute at_most(k) - at_most(k - 1).
- Update the answer after the while loop, when the window is valid.

## Problems (18)

2 taught in the course, 3 from the course's bonus list, 13 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 643 | [Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/) | Course lesson |
| 1004 | [Max Consecutive Ones III](https://leetcode.com/problems/max-consecutive-ones-iii/) | Course lesson |
| 209 | [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/) | Course bonus |
| 1456 | [Maximum Number of Vowels in a Substring of Given Length](https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/) | Course bonus |
| 1208 | [Get Equal Substrings Within Budget](https://leetcode.com/problems/get-equal-substrings-within-budget/) | Course bonus |
| 3 | [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | Extra practice |
| 713 | [Subarray Product Less Than K](https://leetcode.com/problems/subarray-product-less-than-k/) | Extra practice |
| 1493 | [Longest Subarray of 1's After Deleting One Element](https://leetcode.com/problems/longest-subarray-of-1s-after-deleting-one-element/) | Extra practice |
| 904 | [Fruit Into Baskets](https://leetcode.com/problems/fruit-into-baskets/) | Extra practice |
| 424 | [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/) | Extra practice |
| 438 | [Find All Anagrams in a String](https://leetcode.com/problems/find-all-anagrams-in-a-string/) | Extra practice |
| 567 | [Permutation in String](https://leetcode.com/problems/permutation-in-string/) | Extra practice |
| 1838 | [Frequency of the Most Frequent Element](https://leetcode.com/problems/frequency-of-the-most-frequent-element/) | Extra practice |
| 2024 | [Maximize the Confusion of an Exam](https://leetcode.com/problems/maximize-the-confusion-of-an-exam/) | Extra practice |
| 930 | [Binary Subarrays With Sum](https://leetcode.com/problems/binary-subarrays-with-sum/) | Extra practice |
| 992 | [Subarrays with K Different Integers](https://leetcode.com/problems/subarrays-with-k-different-integers/) | Extra practice |
| 76 | [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/) | Extra practice |
| 239 | [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Extra practice |

Previous: [Two pointers](01-two-pointers.md) · Next: [Prefix sum](03-prefix-sum.md)
