# 9. Reversing a linked list

*Linked lists*

**In one line:** Flip one `next` pointer per step with `prev`, `curr` and a saved `next`.

![Reversing a linked list diagram](visuals/reversal.svg)

## Spot it when

- Reverse all or part of a list
- Palindrome list
- Pairwise or k-group swaps
- Compare the first half with the reversed second half (twin sums)

## How it works

1. `prev = None`, `curr = head`.
2. Save `nxt = curr.next`, point `curr.next = prev`, then advance `prev = curr`, `curr = nxt`.
3. When `curr` is None, `prev` is the new head.
4. Partial reversal: walk to the node before the section, reverse it, then reconnect both ends.

## Template (Python)

```python
def reverse(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev
```

**Cost:** O(n) time, O(1) memory iteratively (recursion uses O(n) stack).

## Traps

- Losing the rest of the list: save `curr.next` before overwriting it.
- Partial reversal: keep a pointer to the node before the section and to the section's first node (it becomes the tail).
- Draw the pointers on paper for k-group problems; they are easy to tangle.

## Problems (9)

1 taught in the course, 3 from the course's bonus list, 5 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 92 | [Reverse Linked List II](https://leetcode.com/problems/reverse-linked-list-ii/) | Course lesson |
| 234 | [Palindrome Linked List](https://leetcode.com/problems/palindrome-linked-list/) | Course bonus |
| 2074 | [Reverse Nodes in Even Length Groups](https://leetcode.com/problems/reverse-nodes-in-even-length-groups/) | Course bonus |
| 2130 | [Maximum Twin Sum of a Linked List](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | Course bonus |
| 206 | [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/) | Extra practice |
| 24 | [Swap Nodes in Pairs](https://leetcode.com/problems/swap-nodes-in-pairs/) | Extra practice |
| 143 | [Reorder List](https://leetcode.com/problems/reorder-list/) | Extra practice |
| 61 | [Rotate List](https://leetcode.com/problems/rotate-list/) | Extra practice |
| 25 | [Reverse Nodes in k-Group](https://leetcode.com/problems/reverse-nodes-in-k-group/) | Extra practice |

Previous: [Fast and slow pointers](08-fast-slow-pointers.md) · Next: [Linked list manipulation](10-list-manipulation.md)
