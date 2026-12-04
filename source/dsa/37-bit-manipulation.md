# 37. Bit manipulation

*Bonus techniques*

**In one line:** Use the binary form directly: XOR to cancel pairs, masks to test and set bits, integers as subsets.

![Bit manipulation diagram](visuals/bits.svg)

## Spot it when

- "Every element appears twice except one"
- Count set bits, power of two, Hamming distance
- Enumerate subsets of a small set (n <= 20) as bitmasks
- No extra memory allowed

## How it works

1. XOR everything: pairs cancel, the single number remains.
2. Test bit k: `(x >> k) & 1`. Set: `x | (1 << k)`. Clear: `x & ~(1 << k)`.
3. Count bits: `n &= n - 1` drops the lowest set bit per loop.
4. Subsets: loop `mask` from 0 to `2^n - 1`, include item i when bit i is set.

## Template (Python)

```python
def single_number(nums):
    x = 0
    for n in nums:
        x ^= n
    return x

def count_bits(n):
    c = 0
    while n:
        n &= n - 1                       # drop lowest set bit
        c += 1
    return c

def hamming(a, b):
    return bin(a ^ b).count("1")
```

**Cost:** O(number of bits) per number, usually treated as O(1).

## Traps

- Python ints are unbounded: mask with `& 0xFFFFFFFF` to emulate 32-bit behaviour.
- Operator precedence: wrap shifts and masks in parentheses.

## Problems (12)

1 taught in the course, 0 from the course's bonus list, 11 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 461 | [Hamming Distance](https://leetcode.com/problems/hamming-distance/) | Course lesson |
| 136 | [Single Number](https://leetcode.com/problems/single-number/) | Extra practice |
| 191 | [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/) | Extra practice |
| 338 | [Counting Bits](https://leetcode.com/problems/counting-bits/) | Extra practice |
| 231 | [Power of Two](https://leetcode.com/problems/power-of-two/) | Extra practice |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Extra practice |
| 190 | [Reverse Bits](https://leetcode.com/problems/reverse-bits/) | Extra practice |
| 371 | [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/) | Extra practice |
| 137 | [Single Number II](https://leetcode.com/problems/single-number-ii/) | Extra practice |
| 260 | [Single Number III](https://leetcode.com/problems/single-number-iii/) | Extra practice |
| 1318 | [Minimum Flips to Make a OR b Equal to c](https://leetcode.com/problems/minimum-flips-to-make-a-or-b-equal-to-c/) | Extra practice |
| 201 | [Bitwise AND of Numbers Range](https://leetcode.com/problems/bitwise-and-of-numbers-range/) | Extra practice |

Previous: [Tries](36-trie.md) · Next: [Modular arithmetic](38-modular-arithmetic.md)
