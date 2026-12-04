# 10. Linked list manipulation

*Linked lists*

**In one line:** Dummy head nodes, splitting and merging: the bread and butter of list problems.

![Linked list manipulation diagram](visuals/dummy_node.svg)

## Spot it when

- Remove nodes, merge lists, split odd/even, add numbers digit by digit
- The head itself might change
- Design a list (insert at index, delete at index)

## How it works

1. Make `dummy = ListNode(0, head)` and work from `dummy`, so the head is not a special case.
2. Merge: compare the two heads, attach the smaller to a tail pointer, advance.
3. Split: keep separate tails for each output list and stitch them at the end.
4. Return `dummy.next`.

## Template (Python)

```python
def remove_elements(head, val):
    dummy = ListNode(0, head)
    curr = dummy
    while curr.next:
        if curr.next.val == val:
            curr.next = curr.next.next
        else:
            curr = curr.next
    return dummy.next

def merge_two(a, b):
    dummy = tail = ListNode()
    while a and b:
        if a.val <= b.val:
            tail.next, a = a, a.next
        else:
            tail.next, b = b, b.next
        tail = tail.next
    tail.next = a or b
    return dummy.next
```

**Cost:** O(n) time, O(1) extra memory.

## Traps

- After deleting, do not advance `curr`: the new `curr.next` may also need deleting.
- Terminate split lists (`tail.next = None`) or you create a cycle.
- Copy List with Random Pointer: map old node to new node first, then wire pointers.

## Problems (10)

0 taught in the course, 4 from the course's bonus list, 6 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 203 | [Remove Linked List Elements](https://leetcode.com/problems/remove-linked-list-elements/) | Course bonus |
| 1290 | [Convert Binary Number in a Linked List to Integer](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/) | Course bonus |
| 328 | [Odd Even Linked List](https://leetcode.com/problems/odd-even-linked-list/) | Course bonus |
| 707 | [Design Linked List](https://leetcode.com/problems/design-linked-list/) | Course bonus |
| 21 | [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/) | Extra practice |
| 2 | [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/) | Extra practice |
| 86 | [Partition List](https://leetcode.com/problems/partition-list/) | Extra practice |
| 138 | [Copy List with Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/) | Extra practice |
| 148 | [Sort List](https://leetcode.com/problems/sort-list/) | Extra practice |
| 23 | [Merge k Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/) | Extra practice |

Previous: [Reversing a linked list](09-list-reversal.md) · Next: [Stacks](11-stack.md)
