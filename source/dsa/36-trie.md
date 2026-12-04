# 36. Tries

*Bonus techniques*

**In one line:** A tree keyed by characters. Shared prefixes share a path, so prefix queries cost O(length).

![Tries diagram](visuals/trie.svg)

## Spot it when

- Autocomplete, prefix search, "starts with"
- Many words searched against one board or stream
- Replace words by their shortest root
- Maximum XOR of two numbers (binary trie)

## How it works

1. Each node: `children` dict and an `end` flag (or a count).
2. Insert: walk/create one node per character; mark the last node as end.
3. Search: walk; fail on a missing child; check `end` for whole words.
4. Store extra data on nodes (top suggestions, prefix counts) when queries need it.

## Template (Python)

```python
class Trie:
    def __init__(self):
        self.root = {}
    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.setdefault(ch, {})
        node["$"] = True                 # end of word
    def _walk(self, s):
        node = self.root
        for ch in s:
            if ch not in node:
                return None
            node = node[ch]
        return node
    def search(self, word):
        node = self._walk(word)
        return node is not None and "$" in node
    def starts_with(self, prefix):
        return self._walk(prefix) is not None
```

**Cost:** O(L) per insert or lookup; memory O(total characters stored).

## Traps

- Mark the end of each word: "app" and "apple" share a path.
- Word Search II: remove found words from the trie to avoid duplicates and speed up.

## Problems (9)

1 taught in the course, 0 from the course's bonus list, 8 extra practice. Work them top to bottom.

| # | Problem | Source |
|---:|---|---|
| 208 | [Implement Trie (Prefix Tree)](https://leetcode.com/problems/implement-trie-prefix-tree/) | Course lesson |
| 211 | [Design Add and Search Words Data Structure](https://leetcode.com/problems/design-add-and-search-words-data-structure/) | Extra practice |
| 1268 | [Search Suggestions System](https://leetcode.com/problems/search-suggestions-system/) | Extra practice |
| 648 | [Replace Words](https://leetcode.com/problems/replace-words/) | Extra practice |
| 14 | [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/) | Extra practice |
| 2416 | [Sum of Prefix Scores of Strings](https://leetcode.com/problems/sum-of-prefix-scores-of-strings/) | Extra practice |
| 421 | [Maximum XOR of Two Numbers in an Array](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/) | Extra practice |
| 212 | [Word Search II](https://leetcode.com/problems/word-search-ii/) | Extra practice |
| 336 | [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/) | Extra practice |

Previous: [Difference array](35-difference-array.md) · Next: [Bit manipulation](37-bit-manipulation.md)
