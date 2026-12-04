# 11. Stacks

*Stacks and queues*

**In one line:** Last in, first out. Use when the most recent unmatched item decides what happens next.

![Stacks diagram](visuals/stack.svg)

## Spot it when

- Matching pairs: brackets, tags
- Undo / backspace / remove adjacent duplicates
- Evaluate expressions, decode nested strings
- Simulate a path (`..` goes up a directory)

## How it works

1. Push items you can't resolve yet.
2. When the current item resolves the top, pop and act.
3. At the end, whatever is left is unresolved (often means invalid, or is the answer).

## Template (Python)

```python
def is_valid(s):
    match = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in match:
            if not stack or stack.pop() != match[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
```

**Cost:** O(n) time, O(n) memory.

## Traps

- Popping an empty stack: check first.
- Strings as stacks: use a list and join at the end.
- Min Stack: push (value, current_min) pairs so `getMin` stays O(1).

## Problems (15)

2 taught in the course, 6 from the course's bonus list, 7 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 71 | [Simplify Path](https://leetcode.com/problems/simplify-path/) | Course lesson |
| 1544 | [Make The String Great](https://leetcode.com/problems/make-the-string-great/) | Course lesson |
| 2390 | [Removing Stars From a String](https://leetcode.com/problems/removing-stars-from-a-string/) | Course bonus |
| 232 | [Implement Queue using Stacks](https://leetcode.com/problems/implement-queue-using-stacks/) | Course bonus |
| 2434 | [Using a Robot to Print the Lexicographically Smallest String](https://leetcode.com/problems/using-a-robot-to-print-the-lexicographically-smallest-string/) | Course bonus |
| 946 | [Validate Stack Sequences](https://leetcode.com/problems/validate-stack-sequences/) | Course bonus |
| 735 | [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/) | Course bonus |
| 155 | [Min Stack](https://leetcode.com/problems/min-stack/) | Course bonus |
| 20 | [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/) | Extra practice |
| 1047 | [Remove All Adjacent Duplicates In String](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string/) | Extra practice |
| 844 | [Backspace String Compare](https://leetcode.com/problems/backspace-string-compare/) | Extra practice |
| 150 | [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/) | Extra practice |
| 394 | [Decode String](https://leetcode.com/problems/decode-string/) | Extra practice |
| 1249 | [Minimum Remove to Make Valid Parentheses](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | Extra practice |
| 224 | [Basic Calculator](https://leetcode.com/problems/basic-calculator/) | Extra practice |

Previous: [Linked list manipulation](10-list-manipulation.md) · Next: [Queues and deques](12-queue-deque.md)
