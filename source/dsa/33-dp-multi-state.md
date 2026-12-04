# 33. Dynamic programming: multiple states

*Dynamic programming*

**In one line:** When the future depends on more than the index, add that extra fact to the state.

![Dynamic programming: multiple states diagram](visuals/dp_states.svg)

## Spot it when

- Stock problems with holding / cooldown / fee / transaction limits
- Game theory: whose turn, what's left
- Knapsack: index plus remaining capacity
- Choosing from both ends (index i and count used)

## How it works

1. List everything the next decision depends on: that tuple is the state.
2. Write `dp(i, holding)` or `dp(i, k_left)` and its transitions.
3. Base cases on the boundary (past the last day: profit 0).
4. Estimate states x transitions to be sure it fits the limits.

## Template (Python)

```python
def max_profit_with_fee(prices, fee):
    free, hold = 0, float("-inf")        # best profit, not holding / holding
    for p in prices:
        free, hold = max(free, hold + p - fee), max(hold, free - p)
    return free

from functools import cache
def max_profit_k(k, prices):             # at most k transactions
    @cache
    def dp(i, holding, left):
        if i == len(prices) or left == 0:
            return 0
        skip = dp(i + 1, holding, left)
        if holding:
            act = prices[i] + dp(i + 1, False, left - 1)   # sell
        else:
            act = -prices[i] + dp(i + 1, True, left)       # buy
        return max(skip, act)
    return dp(0, False, k)
```

**Cost:** Number of states x work per state, e.g. O(n x k x 2) for stock with k transactions.

## Traps

- Updating `free` and `hold` in place: use simultaneous assignment or temporaries.
- 0/1 knapsack in one dimension: loop capacity downwards so each item is used once.

## Problems (14)

2 taught in the course, 2 from the course's bonus list, 10 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 714 | [Best Time to Buy and Sell Stock with Transaction Fee](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-transaction-fee/) | Course lesson |
| 309 | [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/) | Course lesson |
| 474 | [Ones and Zeroes](https://leetcode.com/problems/ones-and-zeroes/) | Course bonus |
| 1406 | [Stone Game III](https://leetcode.com/problems/stone-game-iii/) | Course bonus |
| 121 | [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/) | Extra practice |
| 122 | [Best Time to Buy and Sell Stock II](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-ii/) | Extra practice |
| 123 | [Best Time to Buy and Sell Stock III](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iii/) | Extra practice |
| 188 | [Best Time to Buy and Sell Stock IV](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-iv/) | Extra practice |
| 416 | [Partition Equal Subset Sum](https://leetcode.com/problems/partition-equal-subset-sum/) | Extra practice |
| 877 | [Stone Game](https://leetcode.com/problems/stone-game/) | Extra practice |
| 1770 | [Maximum Score from Performing Multiplication Operations](https://leetcode.com/problems/maximum-score-from-performing-multiplication-operations/) | Extra practice |
| 2218 | [Maximum Value of K Coins From Piles](https://leetcode.com/problems/maximum-value-of-k-coins-from-piles/) | Extra practice |
| 1473 | [Paint House III](https://leetcode.com/problems/paint-house-iii/) | Extra practice |
| 256 | [Paint House](https://leetcode.com/problems/paint-house/) | Extra practice |

Previous: [Dynamic programming: 1D](32-dp-1d.md) · Next: [Dynamic programming: grids and two strings](34-dp-grid-strings.md)
