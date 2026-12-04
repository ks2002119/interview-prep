# 38. Modular arithmetic

*Bonus techniques*

**In one line:** "Return the answer modulo 10^9 + 7": reduce after every operation so numbers stay small.

![Modular arithmetic diagram](visuals/modular.svg)

## Spot it when

- The statement asks for the answer mod 10^9 + 7
- Counting problems whose answers explode (DP counts, combinatorics)
- Fast power: x^n for huge n

## How it works

1. Apply `% MOD` after every addition and multiplication inside loops.
2. Subtraction: add MOD before taking the remainder to stay non-negative.
3. Powers: `pow(base, exp, MOD)` (fast exponentiation by squaring).
4. Division: multiply by the modular inverse `pow(b, MOD - 2, MOD)` (MOD prime).

## Template (Python)

```python
MOD = 10**9 + 7

def fast_pow(base, exp, mod=MOD):       # what pow(base, exp, mod) does
    result = 1
    base %= mod
    while exp:
        if exp & 1:
            result = result * base % mod
        base = base * base % mod
        exp >>= 1
    return result

def count_good_numbers(n):
    even, odd = (n + 1) // 2, n // 2
    return pow(5, even, MOD) * pow(4, odd, MOD) % MOD
```

**Cost:** O(log exp) for fast power; O(1) per reduced operation.

## Traps

- Reducing only at the end is wrong in fixed-width languages (overflow) and slow in Python.
- Don't take max/min of values after reducing mod: the order is lost.

## Problems (5)

0 taught in the course, 0 from the course's bonus list, 5 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 1922 | [Count Good Numbers](https://leetcode.com/problems/count-good-numbers/) | Extra practice |
| 50 | [Pow(x, n)](https://leetcode.com/problems/powx-n/) | Extra practice |
| 372 | [Super Pow](https://leetcode.com/problems/super-pow/) | Extra practice |
| 62 | [Unique Paths](https://leetcode.com/problems/unique-paths/) | Extra practice |
| 1569 | [Number of Ways to Reorder Array to Get Same BST](https://leetcode.com/problems/number-of-ways-to-reorder-array-to-get-same-bst/) | Extra practice |

Previous: [Bit manipulation](37-bit-manipulation.md)
