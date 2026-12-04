# 8. Fast and slow pointers

*Linked lists*

**In one line:** Two pointers move through a linked list at different speeds or with a fixed gap.

![Fast and slow pointers diagram](visuals/fast_slow.svg)

## Spot it when

- Middle of a list
- Cycle detection or cycle start
- k-th node from the end in one pass
- Palindrome list (find middle, reverse second half)

## How it works

1. Middle: `slow` moves 1, `fast` moves 2. When `fast` hits the end, `slow` is the middle.
2. Cycle: if `fast` ever equals `slow`, there is a cycle.
3. Cycle start: reset one pointer to head; move both 1 step; they meet at the start.
4. Gap of k: move `fast` k steps first, then move both until `fast` reaches the end.

## Template (Python)

```python
def middle(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False
```

**Cost:** O(n) time, O(1) memory (a visited set also works but costs O(n) memory).

## Traps

- Check `fast and fast.next` before `fast.next.next`.
- Even length: this template returns the second middle; start `fast = head.next` for the first.
- To delete the k-th from the end you need the node before it: use a dummy head.

## Problems (11)

2 taught in the course, 4 from the course's bonus list, 5 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 876 | [Middle of the Linked List](https://leetcode.com/problems/middle-of-the-linked-list/) | Course lesson |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Course lesson |
| 2095 | [Delete the Middle Node of a Linked List](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | Course bonus |
| 19 | [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/) | Course bonus |
| 82 | [Remove Duplicates from Sorted List II](https://leetcode.com/problems/remove-duplicates-from-sorted-list-ii/) | Course bonus |
| 1721 | [Swapping Nodes in a Linked List](https://leetcode.com/problems/swapping-nodes-in-a-linked-list/) | Course bonus |
| 141 | [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/) | Extra practice |
| 142 | [Linked List Cycle II](https://leetcode.com/problems/linked-list-cycle-ii/) | Extra practice |
| 202 | [Happy Number](https://leetcode.com/problems/happy-number/) | Extra practice |
| 287 | [Find the Duplicate Number](https://leetcode.com/problems/find-the-duplicate-number/) | Extra practice |
| 160 | [Intersection of Two Linked Lists](https://leetcode.com/problems/intersection-of-two-linked-lists/) | Extra practice |

Previous: [Hashing: grouping and keys](07-hash-grouping.md) · Next: [Reversing a linked list](09-list-reversal.md)
