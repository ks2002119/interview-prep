"""Pattern pages for the DSA guide.

Problem source tags:
  L = taught as a lesson problem in the LeetCode Interview Crash Course (DSA)
  B = listed in that chapter's "Bonus problems" article
  X = extra practice, a well-known problem for the pattern from common interview lists
"""

GROUPS = [
    ("Arrays and strings", ["two-pointers", "sliding-window", "prefix-sum", "subarrays-and-strings"]),
    ("Hashing", ["hash-existence", "hash-counting", "hash-grouping"]),
    ("Linked lists", ["fast-slow-pointers", "list-reversal", "list-manipulation"]),
    ("Stacks and queues", ["stack", "queue-deque", "monotonic"]),
    ("Trees", ["tree-dfs", "tree-bfs", "bst"]),
    ("Graphs", ["graph-dfs", "graph-bfs", "implicit-graphs", "topological-sort", "union-find", "dijkstra"]),
    ("Heaps", ["heap-basics", "top-k", "two-heaps-kway"]),
    ("Greedy", ["greedy", "intervals"]),
    ("Binary search", ["binary-search-arrays", "binary-search-answer"]),
    ("Backtracking", ["backtracking-generation", "backtracking-constrained"]),
    ("Dynamic programming", ["dp-1d", "dp-multi-state", "dp-grid-strings"]),
    ("Bonus techniques", ["difference-array", "trie", "bit-manipulation", "modular-arithmetic"]),
]

P = {}

P["two-pointers"] = dict(
    title="Two pointers", visual="two_pointers",
    summary="Two indexes walk the input so each step rules out work. One pass, O(1) extra memory.",
    spot=["Input is sorted, or you can sort it", "Pair or triple that meets a target (sum, difference)",
          "Compare from both ends: palindromes, reversing in place",
          "Two sorted inputs to merge or intersect", "Remove or move elements in place"],
    steps=["Opposite ends: `left = 0`, `right = n - 1`. Move the pointer whose move can improve the answer.",
           "Two inputs: one pointer per input. Each step consumes the smaller head.",
           "Same direction (read/write): `write` marks where the next kept element goes; `read` scans.",
           "Stop when the pointers cross or one input runs out."],
    template='''def pair_with_sum(nums, target):       # nums is sorted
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
    return out + a[i:] + b[j:]''',
    complexity="O(n) time, O(1) extra memory (O(n log n) if you sort first).",
    traps=["Sorting loses original indexes: store (value, index) pairs if the answer needs indexes.",
           "3Sum: skip duplicate values after moving a pointer, or you emit duplicate triples.",
           "Use `left < right` for pairs; `<=` only when a single middle element is meaningful."],
    problems=[(344, "Reverse String", "L"), (977, "Squares of a Sorted Array", "L"),
              (557, "Reverse Words in a String III", "B"), (917, "Reverse Only Letters", "B"),
              (2540, "Minimum Common Value", "B"), (283, "Move Zeroes", "B"), (2000, "Reverse Prefix of Word", "B"),
              (125, "Valid Palindrome", "X"), (167, "Two Sum II - Input Array Is Sorted", "X"),
              (392, "Is Subsequence", "X"), (88, "Merge Sorted Array", "X"),
              (26, "Remove Duplicates from Sorted Array", "X"), (27, "Remove Element", "X"),
              (75, "Sort Colors", "X"), (11, "Container With Most Water", "X"), (15, "3Sum", "X"),
              (16, "3Sum Closest", "X"), (18, "4Sum", "X"), (680, "Valid Palindrome II", "X"),
              (42, "Trapping Rain Water", "X")])

P["sliding-window"] = dict(
    title="Sliding window", visual="sliding_window",
    summary="A contiguous window grows on the right and shrinks on the left, so every element enters and leaves once.",
    spot=["Longest / shortest / count of subarrays or substrings", "A constraint on the window: sum <= k, at most k distinct, no repeats",
          "Fixed window size k (averages, maximums over every window)",
          "Brute force would check all O(n^2) subarrays"],
    steps=["Variable size: extend `right` every step and add `nums[right]` to the window state.",
           "While the window breaks the rule, remove `nums[left]` and move `left` forward.",
           "The window is now valid: update the answer.",
           "Fixed size k: build the first k, then add one on the right and remove one on the left each step.",
           "Counting: the number of valid windows ending at `right` is `right - left + 1`."],
    template='''def longest_window(nums, k):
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
    return best''',
    complexity="O(n) time: each index enters and leaves the window once. Memory O(1), or O(alphabet) with a counter.",
    traps=["Shrinking only works if the condition is monotonic: adding elements can only make it worse (fails with negative numbers; use prefix sums instead).",
           "For \"exactly k\" counts, compute at_most(k) - at_most(k - 1).",
           "Update the answer after the while loop, when the window is valid."],
    problems=[(643, "Maximum Average Subarray I", "L"), (1004, "Max Consecutive Ones III", "L"),
              (209, "Minimum Size Subarray Sum", "B"), (1456, "Maximum Number of Vowels in a Substring of Given Length", "B"),
              (1208, "Get Equal Substrings Within Budget", "B"),
              (3, "Longest Substring Without Repeating Characters", "X"), (713, "Subarray Product Less Than K", "X"),
              (1493, "Longest Subarray of 1's After Deleting One Element", "X"), (904, "Fruit Into Baskets", "X"),
              (424, "Longest Repeating Character Replacement", "X"), (438, "Find All Anagrams in a String", "X"),
              (567, "Permutation in String", "X"), (1838, "Frequency of the Most Frequent Element", "X"),
              (2024, "Maximize the Confusion of an Exam", "X"), (930, "Binary Subarrays With Sum", "X"),
              (992, "Subarrays with K Different Integers", "X"), (76, "Minimum Window Substring", "X"),
              (239, "Sliding Window Maximum", "X")])

P["prefix-sum"] = dict(
    title="Prefix sum", visual="prefix_sum",
    summary="Precompute running totals once; then the sum of any range is one subtraction.",
    spot=["Many range-sum queries on a fixed array", "\"Sum of subarray\" with negative numbers (sliding window fails)",
          "Split points: left part vs right part", "Running balance or altitude"],
    steps=["Build `prefix` with `prefix[0] = 0` and `prefix[i + 1] = prefix[i] + nums[i]`.",
           "Range `i..j` inclusive is `prefix[j + 1] - prefix[i]`.",
           "Combine with a hash map to count subarrays with a given sum (see Counting).",
           "2D: `P[r+1][c+1] = grid[r][c] + P[r][c+1] + P[r+1][c] - P[r][c]`."],
    template='''def build_prefix(nums):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return prefix

def range_sum(prefix, i, j):            # inclusive i..j
    return prefix[j + 1] - prefix[i]''',
    complexity="Build O(n); each query O(1). O(n) extra memory (or O(1) if you only need a running total).",
    traps=["Off-by-one: the leading 0 makes `prefix` length n + 1.",
           "Prefix products break on zeros; handle them separately.",
           "Product of array except self: prefix from the left times suffix from the right, no division."],
    problems=[(1480, "Running Sum of 1d Array", "L"), (1413, "Minimum Value to Get Positive Step by Step Sum", "L"),
              (2090, "K Radius Subarray Averages", "L"),
              (1732, "Find the Highest Altitude", "B"), (724, "Find Pivot Index", "B"), (303, "Range Sum Query - Immutable", "B"),
              (2270, "Number of Ways to Split Array", "X"), (238, "Product of Array Except Self", "X"),
              (304, "Range Sum Query 2D - Immutable", "X"), (560, "Subarray Sum Equals K", "X"),
              (525, "Contiguous Array", "X"), (974, "Subarray Sums Divisible by K", "X"),
              (523, "Continuous Subarray Sum", "X"), (1248, "Count Number of Nice Subarrays", "X"),
              (1074, "Number of Submatrices That Sum to Target", "X")])

P["subarrays-and-strings"] = dict(
    title="Strings, subarrays and subsequences", visual="subarray_types",
    summary="Know which kind of piece the problem asks for: it decides between a window, a map, DP or greedy.",
    spot=["The words substring / subarray (contiguous) vs subsequence (order kept, gaps allowed)",
          "Building a string step by step", "Counting how many pieces satisfy a rule"],
    steps=["Strings are immutable in Python and Java: collect parts in a list and `''.join` once at the end.",
           "Subarray or substring: think sliding window, prefix sums, or a hash map of prefix states.",
           "Subsequence: think two pointers (is it a subsequence?), greedy, or DP (longest / count).",
           "Count subarrays: add the number ending at each index rather than enumerating them."],
    template='''# string building: O(n), not O(n^2)
parts = []
for ch in s:
    if keep(ch):
        parts.append(ch)
result = "".join(parts)

# is t a subsequence of s?  two pointers
def is_subsequence(t, s):
    i = 0
    for ch in s:
        if i < len(t) and t[i] == ch:
            i += 1
    return i == len(t)''',
    complexity="Concatenating in a loop is O(n^2) in total; join is O(n). Enumerating all subarrays is O(n^2), all subsequences O(2^n).",
    traps=["\"Subsequence\" in a problem title almost never means a sliding window.",
           "Sorting is allowed when only counts matter (anagrams), not when order matters.",
           "Check the character set: 26 lowercase letters means a fixed-size array beats a hash map."],
    problems=[(1768, "Merge Strings Alternately", "X"), (1431, "Kids With the Greatest Number of Candies", "X"),
              (151, "Reverse Words in a String", "X"), (443, "String Compression", "X"),
              (392, "Is Subsequence", "X"), (1143, "Longest Common Subsequence", "X"),
              (300, "Longest Increasing Subsequence", "X"), (53, "Maximum Subarray", "X"),
              (152, "Maximum Product Subarray", "X"), (5, "Longest Palindromic Substring", "X"),
              (647, "Palindromic Substrings", "X"), (14, "Longest Common Prefix", "X")])

P["hash-existence"] = dict(
    title="Hashing: checking for existence", visual="hash_existence",
    summary="A set or map answers \"have I seen this?\" in O(1), turning nested loops into one pass.",
    spot=["\"Does X exist\", duplicates, first repeat", "Pairs that combine to a target (complement lookup)",
          "Fast membership test against a list of banned, valid or visited items"],
    steps=["Walk the input once.",
           "For each item, check the set or map for what you need (the item itself, or its complement).",
           "Then insert the current item so later items can find it.",
           "Store an index or count as the map value when the answer needs more than yes or no."],
    template='''def two_sum(nums, target):
    seen = {}                            # value -> index
    for i, x in enumerate(nums):
        if target - x in seen:
            return seen[target - x], i
        seen[x] = i
    return None

def has_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False''',
    complexity="O(n) time on average, O(n) memory. Worst case O(n) per lookup with bad hashing, rarely relevant in interviews.",
    traps=["Check before you insert, or an element pairs with itself.",
           "Lists are not hashable in Python: use tuples (or a string key) for compound keys.",
           "For a fixed small alphabet a 26-length array is a faster, clearer \"map\"."],
    problems=[(1832, "Check if the Sentence Is Pangram", "L"), (268, "Missing Number", "L"), (1426, "Counting Elements", "L"),
              (217, "Contains Duplicate", "B"), (1436, "Destination City", "B"), (1496, "Path Crossing", "B"),
              (1, "Two Sum", "X"), (2351, "First Letter to Appear Twice", "X"), (219, "Contains Duplicate II", "X"),
              (349, "Intersection of Two Arrays", "X"), (2248, "Intersection of Multiple Arrays", "X"),
              (771, "Jewels and Stones", "X"), (128, "Longest Consecutive Sequence", "X"),
              (36, "Valid Sudoku", "X"), (380, "Insert Delete GetRandom O(1)", "X")])

P["hash-counting"] = dict(
    title="Hashing: counting", visual="hash_counting",
    summary="Count frequencies with a map; count subarrays by storing how often each prefix state has appeared.",
    spot=["Frequencies, \"most common\", \"appears exactly k times\"", "Anagrams and permutations of a string",
          "Number of subarrays with sum k (works with negatives)", "Balanced counts: equal 0s and 1s"],
    steps=["Frequency: `counts[x] += 1` in one pass (Counter in Python).",
           "Subarray count: keep `curr` prefix sum and a map `prefix_count`, seeded with `{0: 1}`.",
           "At each index add `prefix_count[curr - k]` to the answer, then record `curr`.",
           "Window + counts: a sliding window whose state is a frequency map."],
    template='''from collections import Counter, defaultdict

def subarray_sum_equals_k(nums, k):
    counts = defaultdict(int)
    counts[0] = 1                        # empty prefix
    curr = answer = 0
    for x in nums:
        curr += x
        answer += counts[curr - k]
        counts[curr] += 1
    return answer

def longest_with_at_most_k_distinct(s, k):
    counts = defaultdict(int)
    left = best = 0
    for right, ch in enumerate(s):
        counts[ch] += 1
        while len(counts) > k:
            counts[s[left]] -= 1
            if counts[s[left]] == 0:
                del counts[s[left]]
            left += 1
        best = max(best, right - left + 1)
    return best''',
    complexity="O(n) time, O(n) memory (O(alphabet) for character counts).",
    traps=["Forgetting `counts[0] = 1` misses subarrays that start at index 0.",
           "Delete keys that drop to zero if you use `len(counts)` as \"distinct\".",
           "Equal 0s and 1s: map 0 to -1, then it is \"subarray sum equals 0\"."],
    problems=[(2225, "Find Players With Zero or One Losses", "L"), (1133, "Largest Unique Number", "L"),
              (1189, "Maximum Number of Balloons", "L"), (525, "Contiguous Array", "L"),
              (383, "Ransom Note", "L"), (771, "Jewels and Stones", "L"),
              (3, "Longest Substring Without Repeating Characters", "L"),
              (1748, "Sum of Unique Elements", "B"), (3005, "Count Elements With Maximum Frequency", "B"),
              (1394, "Find Lucky Integer in an Array", "B"), (1207, "Unique Number of Occurrences", "B"),
              (451, "Sort Characters By Frequency", "B"), (2958, "Length of Longest Subarray With at Most K Frequency", "B"),
              (1512, "Number of Good Pairs", "B"), (930, "Binary Subarrays With Sum", "B"),
              (1695, "Maximum Erasure Value", "B"), (567, "Permutation in String", "B"),
              (1941, "Check if All Characters Have Equal Number of Occurrences", "X"), (560, "Subarray Sum Equals K", "X"),
              (1248, "Count Number of Nice Subarrays", "X"), (242, "Valid Anagram", "X"),
              (347, "Top K Frequent Elements", "X"), (2352, "Equal Row and Column Pairs", "X")])

P["hash-grouping"] = dict(
    title="Hashing: grouping and keys", visual="hash_existence",
    summary="Pick a canonical key so items that belong together land in the same bucket.",
    spot=["Group things that are \"the same\" under some rule (anagrams, same digit sum, same pattern)",
          "Bijection checks: each a maps to one b and back", "Design problems needing O(1) lookup plus order (LRU)"],
    steps=["Define the key: sorted string, character-count tuple, digit sum, normalised shape.",
           "`groups[key].append(item)` in one pass.",
           "Bijection: keep two maps (a to b and b to a) and check both directions.",
           "LRU cache: hash map to nodes of a doubly linked list (or OrderedDict)."],
    template='''from collections import defaultdict

def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        groups[tuple(sorted(w))].append(w)   # canonical key
    return list(groups.values())

def word_pattern(pattern, words):
    if len(pattern) != len(words):
        return False
    a2b, b2a = {}, {}
    for a, b in zip(pattern, words):
        if a2b.setdefault(a, b) != b or b2a.setdefault(b, a) != a:
            return False
    return True''',
    complexity="O(n x key cost): sorting each word costs O(L log L); a 26-count tuple costs O(L).",
    traps=["One-directional map passes \"abba\" vs \"dog dog dog dog\": you need both directions.",
           "Mutable keys (lists, sets) cannot be dict keys in Python."],
    problems=[(205, "Isomorphic Strings", "B"), (290, "Word Pattern", "B"), (791, "Custom Sort String", "B"),
              (1657, "Determine if Two Strings Are Close", "B"),
              (49, "Group Anagrams", "X"), (2342, "Max Sum of a Pair With Equal Sum of Digits", "X"),
              (2352, "Equal Row and Column Pairs", "X"), (2007, "Find Original Array From Doubled Array", "X"),
              (146, "LRU Cache", "X"), (981, "Time Based Key-Value Store", "X"), (554, "Brick Wall", "X")])

P["fast-slow-pointers"] = dict(
    title="Fast and slow pointers", visual="fast_slow",
    summary="Two pointers move through a linked list at different speeds or with a fixed gap.",
    spot=["Middle of a list", "Cycle detection or cycle start", "k-th node from the end in one pass",
          "Palindrome list (find middle, reverse second half)"],
    steps=["Middle: `slow` moves 1, `fast` moves 2. When `fast` hits the end, `slow` is the middle.",
           "Cycle: if `fast` ever equals `slow`, there is a cycle.",
           "Cycle start: reset one pointer to head; move both 1 step; they meet at the start.",
           "Gap of k: move `fast` k steps first, then move both until `fast` reaches the end."],
    template='''def middle(head):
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
    return False''',
    complexity="O(n) time, O(1) memory (a visited set also works but costs O(n) memory).",
    traps=["Check `fast and fast.next` before `fast.next.next`.",
           "Even length: this template returns the second middle; start `fast = head.next` for the first.",
           "To delete the k-th from the end you need the node before it: use a dummy head."],
    problems=[(876, "Middle of the Linked List", "L"), (83, "Remove Duplicates from Sorted List", "L"),
              (2095, "Delete the Middle Node of a Linked List", "B"), (19, "Remove Nth Node From End of List", "B"),
              (82, "Remove Duplicates from Sorted List II", "B"), (1721, "Swapping Nodes in a Linked List", "B"),
              (141, "Linked List Cycle", "X"), (142, "Linked List Cycle II", "X"), (202, "Happy Number", "X"),
              (287, "Find the Duplicate Number", "X"), (160, "Intersection of Two Linked Lists", "X")])

P["list-reversal"] = dict(
    title="Reversing a linked list", visual="reversal",
    summary="Flip one `next` pointer per step with `prev`, `curr` and a saved `next`.",
    spot=["Reverse all or part of a list", "Palindrome list", "Pairwise or k-group swaps",
          "Compare the first half with the reversed second half (twin sums)"],
    steps=["`prev = None`, `curr = head`.",
           "Save `nxt = curr.next`, point `curr.next = prev`, then advance `prev = curr`, `curr = nxt`.",
           "When `curr` is None, `prev` is the new head.",
           "Partial reversal: walk to the node before the section, reverse it, then reconnect both ends."],
    template='''def reverse(head):
    prev, curr = None, head
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev''',
    complexity="O(n) time, O(1) memory iteratively (recursion uses O(n) stack).",
    traps=["Losing the rest of the list: save `curr.next` before overwriting it.",
           "Partial reversal: keep a pointer to the node before the section and to the section's first node (it becomes the tail).",
           "Draw the pointers on paper for k-group problems; they are easy to tangle."],
    problems=[(206, "Reverse Linked List", "X"), (92, "Reverse Linked List II", "L"),
              (234, "Palindrome Linked List", "B"), (2074, "Reverse Nodes in Even Length Groups", "B"),
              (2130, "Maximum Twin Sum of a Linked List", "B"),
              (24, "Swap Nodes in Pairs", "X"), (143, "Reorder List", "X"), (61, "Rotate List", "X"),
              (25, "Reverse Nodes in k-Group", "X")])

P["list-manipulation"] = dict(
    title="Linked list manipulation", visual="dummy_node",
    summary="Dummy head nodes, splitting and merging: the bread and butter of list problems.",
    spot=["Remove nodes, merge lists, split odd/even, add numbers digit by digit",
          "The head itself might change", "Design a list (insert at index, delete at index)"],
    steps=["Make `dummy = ListNode(0, head)` and work from `dummy`, so the head is not a special case.",
           "Merge: compare the two heads, attach the smaller to a tail pointer, advance.",
           "Split: keep separate tails for each output list and stitch them at the end.",
           "Return `dummy.next`."],
    template='''def remove_elements(head, val):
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
    return dummy.next''',
    complexity="O(n) time, O(1) extra memory.",
    traps=["After deleting, do not advance `curr`: the new `curr.next` may also need deleting.",
           "Terminate split lists (`tail.next = None`) or you create a cycle.",
           "Copy List with Random Pointer: map old node to new node first, then wire pointers."],
    problems=[(203, "Remove Linked List Elements", "B"), (1290, "Convert Binary Number in a Linked List to Integer", "B"),
              (328, "Odd Even Linked List", "B"), (707, "Design Linked List", "B"),
              (21, "Merge Two Sorted Lists", "X"), (2, "Add Two Numbers", "X"), (86, "Partition List", "X"),
              (138, "Copy List with Random Pointer", "X"), (148, "Sort List", "X"), (23, "Merge k Sorted Lists", "X")])

P["stack"] = dict(
    title="Stacks", visual="stack",
    summary="Last in, first out. Use when the most recent unmatched item decides what happens next.",
    spot=["Matching pairs: brackets, tags", "Undo / backspace / remove adjacent duplicates",
          "Evaluate expressions, decode nested strings", "Simulate a path (`..` goes up a directory)"],
    steps=["Push items you can't resolve yet.",
           "When the current item resolves the top, pop and act.",
           "At the end, whatever is left is unresolved (often means invalid, or is the answer)."],
    template='''def is_valid(s):
    match = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in match:
            if not stack or stack.pop() != match[ch]:
                return False
        else:
            stack.append(ch)
    return not stack''',
    complexity="O(n) time, O(n) memory.",
    traps=["Popping an empty stack: check first.",
           "Strings as stacks: use a list and join at the end.",
           "Min Stack: push (value, current_min) pairs so `getMin` stays O(1)."],
    problems=[(71, "Simplify Path", "L"), (1544, "Make The String Great", "L"),
              (2390, "Removing Stars From a String", "B"), (232, "Implement Queue using Stacks", "B"),
              (2434, "Using a Robot to Print the Lexicographically Smallest String", "B"),
              (946, "Validate Stack Sequences", "B"), (735, "Asteroid Collision", "B"), (155, "Min Stack", "B"),
              (20, "Valid Parentheses", "X"), (1047, "Remove All Adjacent Duplicates In String", "X"),
              (844, "Backspace String Compare", "X"), (150, "Evaluate Reverse Polish Notation", "X"),
              (394, "Decode String", "X"), (1249, "Minimum Remove to Make Valid Parentheses", "X"),
              (224, "Basic Calculator", "X")])

P["queue-deque"] = dict(
    title="Queues and deques", visual="queue",
    summary="First in, first out. A deque adds O(1) pushes and pops at both ends.",
    spot=["Process in arrival order", "Sliding time windows (\"calls in the last 3000 ms\")",
          "Moving averages over a stream", "Round-robin simulation", "BFS (see Graphs)"],
    steps=["Append new items on the right.",
           "Pop expired or processed items from the left.",
           "Keep a running aggregate (sum, count) updated on every push and pop."],
    template='''from collections import deque

class MovingAverage:
    def __init__(self, size):
        self.q, self.size, self.total = deque(), size, 0
    def next(self, val):
        self.q.append(val)
        self.total += val
        if len(self.q) > self.size:
            self.total -= self.q.popleft()
        return self.total / len(self.q)''',
    complexity="O(1) per push and pop with a deque.",
    traps=["`list.pop(0)` is O(n) in Python; use `collections.deque`.",
           "Circular queue design: track head index and size, not head and tail, to avoid full/empty ambiguity."],
    problems=[(346, "Moving Average from Data Stream", "L"), (225, "Implement Stack using Queues", "B"),
              (649, "Dota2 Senate", "B"), (933, "Number of Recent Calls", "X"), (622, "Design Circular Queue", "X"),
              (641, "Design Circular Deque", "X"), (950, "Reveal Cards In Increasing Order", "X"),
              (1823, "Find the Winner of the Circular Game", "X")])

P["monotonic"] = dict(
    title="Monotonic stack and queue", visual="monotonic",
    summary="Keep a stack or deque sorted; each pop answers \"next greater / smaller\" for the popped item.",
    spot=["Next greater or next smaller element", "Span: how many days until warmer, since lower",
          "Maximum or minimum of every sliding window", "Sum of subarray minimums, largest rectangle"],
    steps=["Decide the order: for next greater keep the stack decreasing.",
           "For each new item, pop while it breaks the order; the new item is the answer for each popped one.",
           "Push the new item (store indexes so you can compute distances).",
           "Window max: deque of indexes in decreasing value; drop the front when it leaves the window."],
    template='''def next_greater(nums):
    ans = [-1] * len(nums)
    stack = []                           # indexes, values decreasing
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            ans[stack.pop()] = x
        stack.append(i)
    return ans

from collections import deque
def window_max(nums, k):
    dq, out = deque(), []                # indexes, values decreasing
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x:
            dq.pop()
        dq.append(i)
        if dq[0] <= i - k:
            dq.popleft()
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out''',
    complexity="O(n): each index is pushed once and popped at most once.",
    traps=["Store indexes, not values, when you need distances or window expiry.",
           "Strict vs non-strict comparison matters with duplicates (sum of subarray minimums).",
           "Circular arrays: loop twice over the indexes (i % n)."],
    problems=[(496, "Next Greater Element I", "L"), (901, "Online Stock Span", "L"),
              (1475, "Final Prices With a Special Discount in a Shop", "B"), (1063, "Number of Valid Subarrays", "B"),
              (1673, "Find the Most Competitive Subsequence", "B"), (1944, "Number of Visible People in a Queue", "B"),
              (907, "Sum of Subarray Minimums", "B"), (2104, "Sum of Subarray Ranges", "B"),
              (2398, "Maximum Number of Robots Within Budget", "B"),
              (739, "Daily Temperatures", "X"), (503, "Next Greater Element II", "X"), (239, "Sliding Window Maximum", "X"),
              (1438, "Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit", "X"),
              (402, "Remove K Digits", "X"), (84, "Largest Rectangle in Histogram", "X"),
              (42, "Trapping Rain Water", "X"), (862, "Shortest Subarray with Sum at Least K", "X")])

P["tree-dfs"] = dict(
    title="Binary trees: DFS", visual="tree_dfs",
    summary="Recurse into the left and right subtrees and combine their answers.",
    spot=["Depth, height, diameter, path sums", "Compare two trees, mirror, invert",
          "Anything where a node's answer depends on its children's answers",
          "Pass information down (max so far on the path) or up (subtree result)"],
    steps=["Base case: `if not node: return` a neutral value.",
           "Recurse left and right.",
           "Combine: compute this node's answer from the children's results.",
           "Global answers (diameter, max path sum): update a variable at every node, return the single-branch value."],
    template='''def max_depth(root):
    if not root:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))

def diameter(root):
    best = 0
    def height(node):
        nonlocal best
        if not node:
            return 0
        l, r = height(node.left), height(node.right)
        best = max(best, l + r)          # path through this node
        return 1 + max(l, r)             # longest single branch
    height(root)
    return best

def dfs_iterative(root):                 # preorder with a stack
    stack, out = [root] if root else [], []
    while stack:
        node = stack.pop()
        out.append(node.val)
        if node.right: stack.append(node.right)
        if node.left:  stack.append(node.left)
    return out''',
    complexity="O(n) time; O(h) memory for recursion, where h is the height (O(n) worst case for a skewed tree).",
    traps=["Minimum depth: a node with one child is not a leaf; don't take min with the empty side.",
           "Deep trees can overflow Python's recursion limit; use an explicit stack.",
           "Decide what the function returns before coding: the answer for the subtree, or a helper value."],
    problems=[(111, "Minimum Depth of Binary Tree", "L"), (1026, "Maximum Difference Between Node and Ancestor", "L"),
              (543, "Diameter of Binary Tree", "L"),
              (100, "Same Tree", "B"), (872, "Leaf-Similar Trees", "B"), (226, "Invert Binary Tree", "B"),
              (101, "Symmetric Tree", "B"), (113, "Path Sum II", "B"), (1325, "Delete Leaves With a Given Value", "B"),
              (437, "Path Sum III", "B"), (1372, "Longest ZigZag Path in a Binary Tree", "B"),
              (104, "Maximum Depth of Binary Tree", "X"), (112, "Path Sum", "X"), (1448, "Count Good Nodes in Binary Tree", "X"),
              (236, "Lowest Common Ancestor of a Binary Tree", "X"), (110, "Balanced Binary Tree", "X"),
              (572, "Subtree of Another Tree", "X"), (105, "Construct Binary Tree from Preorder and Inorder Traversal", "X"),
              (114, "Flatten Binary Tree to Linked List", "X"), (124, "Binary Tree Maximum Path Sum", "X"),
              (297, "Serialize and Deserialize Binary Tree", "X")])

P["tree-bfs"] = dict(
    title="Binary trees: BFS", visual="tree_bfs",
    summary="Process the tree level by level with a queue.",
    spot=["Anything per level: averages, max per row, zigzag order", "Right or left side view",
          "Minimum depth (first leaf found)", "Nodes at distance k (with a parent map)"],
    steps=["Start the queue with the root.",
           "Each loop: `size = len(queue)`; pop exactly `size` nodes; that is one level.",
           "Push each popped node's children.",
           "Record the level's result before moving on."],
    template='''from collections import deque

def level_order(root):
    if not root:
        return []
    out, q = [], deque([root])
    while q:
        level = []
        for _ in range(len(q)):          # exactly one level
            node = q.popleft()
            level.append(node.val)
            if node.left:  q.append(node.left)
            if node.right: q.append(node.right)
        out.append(level)
    return out''',
    complexity="O(n) time; O(w) memory where w is the widest level (up to n/2).",
    traps=["Read `len(q)` once before the inner loop; the queue grows while you pop.",
           "Zigzag: build each level normally, reverse every other level (or appendleft)."],
    problems=[(1302, "Deepest Leaves Sum", "L"), (103, "Binary Tree Zigzag Level Order Traversal", "L"),
              (102, "Binary Tree Level Order Traversal", "B"), (1161, "Maximum Level Sum of a Binary Tree", "B"),
              (637, "Average of Levels in Binary Tree", "B"), (1609, "Even Odd Tree", "B"),
              (199, "Binary Tree Right Side View", "X"), (515, "Find Largest Value in Each Tree Row", "X"),
              (107, "Binary Tree Level Order Traversal II", "X"), (116, "Populating Next Right Pointers in Each Node", "X"),
              (662, "Maximum Width of Binary Tree", "X"), (863, "All Nodes Distance K in Binary Tree", "X"),
              (958, "Check Completeness of a Binary Tree", "X")])

P["bst"] = dict(
    title="Binary search trees", visual="bst",
    summary="Left < node < right, so you can discard a whole subtree at each step, and inorder is sorted.",
    spot=["The input is a BST (use the ordering)", "k-th smallest, closest value, range sums",
          "Validate, insert, delete in a BST", "Sorted order needed from a tree"],
    steps=["Search: go left if the target is smaller, right if larger.",
           "Inorder traversal (left, node, right) visits values in sorted order.",
           "Validate with bounds: every node must be within (low, high) inherited from ancestors.",
           "Delete: leaf, one child, or two children (replace with inorder successor)."],
    template='''def search(root, target):
    while root and root.val != target:
        root = root.left if target < root.val else root.right
    return root

def is_valid_bst(root, low=float("-inf"), high=float("inf")):
    if not root:
        return True
    if not (low < root.val < high):
        return False
    return (is_valid_bst(root.left, low, root.val) and
            is_valid_bst(root.right, root.val, high))''',
    complexity="O(h) per search/insert/delete: O(log n) balanced, O(n) skewed. Inorder is O(n).",
    traps=["Validating by comparing only with direct children is wrong: use ancestor bounds.",
           "Range problems: prune whole subtrees outside the range."],
    problems=[(701, "Insert into a Binary Search Tree", "L"), (270, "Closest Binary Search Tree Value", "L"),
              (700, "Search in a Binary Search Tree", "B"), (1305, "All Elements in Two Binary Search Trees", "B"),
              (235, "Lowest Common Ancestor of a Binary Search Tree", "B"), (450, "Delete Node in a BST", "B"),
              (938, "Range Sum of BST", "X"), (530, "Minimum Absolute Difference in BST", "X"),
              (98, "Validate Binary Search Tree", "X"), (230, "Kth Smallest Element in a BST", "X"),
              (108, "Convert Sorted Array to Binary Search Tree", "X"), (173, "Binary Search Tree Iterator", "X"),
              (653, "Two Sum IV - Input is a BST", "X"), (99, "Recover Binary Search Tree", "X")])

P["graph-dfs"] = dict(
    title="Graphs: DFS", visual="graph_dfs",
    summary="Visit a node, mark it, recurse into unvisited neighbours. Counts components and explores regions.",
    spot=["Number of islands / provinces / connected components", "Can I reach X from Y?",
          "Area or size of regions in a grid", "Explore everything reachable (keys and rooms)"],
    steps=["Build an adjacency list from the edge list (or use grid neighbours directly).",
           "Keep a `seen` set. Mark a node before recursing into it.",
           "Loop over all nodes; every time you start a DFS from an unseen node, that is a new component.",
           "Grids: neighbours are the 4 directions inside the bounds and not walls."],
    template='''from collections import defaultdict

def count_components(n, edges):
    graph = defaultdict(list)
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    seen = set()
    def dfs(u):
        for v in graph[u]:
            if v not in seen:
                seen.add(v)
                dfs(v)
    count = 0
    for u in range(n):
        if u not in seen:
            seen.add(u); dfs(u); count += 1
    return count

def num_islands(grid):
    R, C = len(grid), len(grid[0])
    def dfs(r, c):
        if not (0 <= r < R and 0 <= c < C) or grid[r][c] != "1":
            return
        grid[r][c] = "0"                 # mark visited
        for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
            dfs(r + dr, c + dc)
    count = 0
    for r in range(R):
        for c in range(C):
            if grid[r][c] == "1":
                dfs(r, c); count += 1
    return count''',
    complexity="O(V + E) time and memory. Grids: O(rows x cols).",
    traps=["Mark visited before (or immediately on) entering, or cycles loop forever.",
           "Directed vs undirected: add both directions for undirected edges.",
           "Recursion depth on a 10^5-cell grid: switch to an explicit stack."],
    problems=[(1971, "Find if Path Exists in Graph", "L"), (323, "Number of Connected Components in an Undirected Graph", "L"),
              (695, "Max Area of Island", "L"), (2368, "Reachable Nodes With Restrictions", "L"),
              (997, "Find the Town Judge", "B"), (1615, "Maximal Network Rank", "B"), (463, "Island Perimeter", "B"),
              (1020, "Number of Enclaves", "B"), (1376, "Time Needed to Inform All Employees", "B"),
              (2192, "All Ancestors of a Node in a Directed Acyclic Graph", "B"), (990, "Satisfiability of Equality Equations", "B"),
              (547, "Number of Provinces", "X"), (200, "Number of Islands", "X"), (1466, "Reorder Routes to Make All Paths Lead to the City Zero", "X"),
              (841, "Keys and Rooms", "X"), (1557, "Minimum Number of Vertices to Reach All Nodes", "X"),
              (133, "Clone Graph", "X"), (130, "Surrounded Regions", "X"), (417, "Pacific Atlantic Water Flow", "X"),
              (785, "Is Graph Bipartite?", "X"), (399, "Evaluate Division", "X")])

P["graph-bfs"] = dict(
    title="Graphs: BFS and shortest path", visual="graph_bfs",
    summary="Expand in rings from the start; in an unweighted graph the first time you reach a node is its shortest distance.",
    spot=["Shortest path / fewest steps with equal edge costs", "Nearest exit, minimum moves",
          "Spreading processes: rotting oranges, fire, infection (multi-source)",
          "Distance from every cell to the nearest X"],
    steps=["Queue the start (or every source for multi-source) with distance 0; mark seen.",
           "Pop a node; for each unseen neighbour, mark seen, push with distance + 1.",
           "Return when you pop (or push) the target.",
           "Extra state (keys held, obstacles left)? Make it part of the node: `(r, c, k)`."],
    template='''from collections import deque

def shortest_path(grid, start, target):
    R, C = len(grid), len(grid[0])
    q = deque([(start, 0)])
    seen = {start}
    while q:
        (r, c), d = q.popleft()
        if (r, c) == target:
            return d
        for dr, dc in ((1,0), (-1,0), (0,1), (0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 0 and (nr, nc) not in seen:
                seen.add((nr, nc))       # mark on push
                q.append(((nr, nc), d + 1))
    return -1''',
    complexity="O(V + E) time and memory. With extra state, multiply by the number of state values.",
    traps=["BFS only gives shortest paths when every edge costs the same; weighted edges need Dijkstra (0/1 weights: 0-1 BFS).",
           "Mark seen on push, not on pop.",
           "Multi-source: start with all sources in the queue, not one BFS per source."],
    problems=[(1926, "Nearest Exit from Entrance in Maze", "L"), (909, "Snakes and Ladders", "L"),
              (994, "Rotting Oranges", "B"),
              (1091, "Shortest Path in Binary Matrix", "X"), (542, "01 Matrix", "X"),
              (1129, "Shortest Path with Alternating Colors", "X"), (1293, "Shortest Path in a Grid with Obstacles Elimination", "X"),
              (286, "Walls and Gates", "X"), (934, "Shortest Bridge", "X"), (1162, "As Far from Land as Possible", "X"),
              (815, "Bus Routes", "X"), (864, "Shortest Path to Get All Keys", "X")])

P["implicit-graphs"] = dict(
    title="Implicit graphs (state space)", visual="implicit_graph",
    summary="No edge list is given: each state is a node and each legal move is an edge. BFS for fewest moves.",
    spot=["\"Minimum number of moves/mutations/turns\" from a start state to a target",
          "States are strings, numbers or tuples you can change one step at a time",
          "Jumps in an array (index i reaches i + a[i] and i - a[i])"],
    steps=["Define the state (a string, an int, a tuple).",
           "Write `neighbours(state)` that yields every state one move away.",
           "BFS from the start; skip dead or invalid states; stop at the target.",
           "Very large spaces: bidirectional BFS meets in the middle."],
    template='''from collections import deque

def min_moves(start, target, neighbours, banned=()):
    if start in banned:
        return -1
    q, seen = deque([(start, 0)]), {start, *banned}
    while q:
        state, d = q.popleft()
        if state == target:
            return d
        for nxt in neighbours(state):
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, d + 1))
    return -1''',
    complexity="O(number of states x moves per state).",
    traps=["Count the state space first: 4-digit lock = 10^4 states, fine; 10^9 states, find another idea.",
           "Put banned states in `seen` at the start."],
    problems=[(433, "Minimum Genetic Mutation", "L"), (1306, "Jump Game III", "L"),
              (2101, "Detonate the Maximum Bombs", "L"), (127, "Word Ladder", "L"),
              (752, "Open the Lock", "X"), (1345, "Jump Game IV", "X"), (773, "Sliding Puzzle", "X"),
              (279, "Perfect Squares", "X"), (2059, "Minimum Operations to Convert Number", "X")])

P["topological-sort"] = dict(
    title="Topological sort", visual="topo",
    summary="Order the nodes of a directed graph so every edge points forward. Detects cycles too.",
    spot=["Prerequisites, build order, task scheduling", "\"Is it possible to finish?\" (cycle detection)",
          "Derive an ordering from pairwise rules (alien dictionary)"],
    steps=["Compute the in-degree of every node.",
           "Queue every node with in-degree 0.",
           "Pop a node, add it to the order, decrement each neighbour; queue neighbours that reach 0.",
           "If the order has fewer than n nodes, there is a cycle."],
    template='''from collections import deque, defaultdict

def topo_order(n, edges):                # edge (a, b): a before b
    graph, indeg = defaultdict(list), [0] * n
    for a, b in edges:
        graph[a].append(b)
        indeg[b] += 1
    q = deque(i for i in range(n) if indeg[i] == 0)
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph[u]:
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    return order if len(order) == n else []   # [] means a cycle''',
    complexity="O(V + E) time and memory.",
    traps=["Edge direction: [course, prereq] means prereq -> course.",
           "DFS version needs three colours (unvisited, visiting, done) to detect cycles."],
    problems=[(2192, "All Ancestors of a Node in a Directed Acyclic Graph", "B"),
              (207, "Course Schedule", "X"), (210, "Course Schedule II", "X"), (1136, "Parallel Courses", "X"),
              (802, "Find Eventual Safe States", "X"), (310, "Minimum Height Trees", "X"),
              (2115, "Find All Possible Recipes from Given Supplies", "X"), (269, "Alien Dictionary", "X"),
              (329, "Longest Increasing Path in a Matrix", "X")])

P["union-find"] = dict(
    title="Union find (disjoint set)", visual="union_find",
    summary="Track which items are connected as edges arrive; find the root, link roots.",
    spot=["Connectivity that grows edge by edge", "Detect a redundant edge (cycle) in an undirected graph",
          "Group by equivalence (accounts with shared emails, equal variables)", "Kruskal's minimum spanning tree"],
    steps=["`parent[i] = i` initially.",
           "`find(x)`: follow parents to the root, compressing the path.",
           "`union(a, b)`: find both roots; if different, attach the smaller tree under the larger.",
           "Components = n minus the number of successful unions."],
    template='''class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n
    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]   # path halving
            x = self.parent[x]
        return x
    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False                 # already connected: a cycle edge
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        return True''',
    complexity="Near O(1) amortised per operation (inverse Ackermann) with both optimisations.",
    traps=["Compare roots, never raw parents.",
           "Union find can't easily delete edges; process offline in reverse if needed."],
    problems=[(990, "Satisfiability of Equality Equations", "B"),
              (547, "Number of Provinces", "X"), (684, "Redundant Connection", "X"), (721, "Accounts Merge", "X"),
              (1971, "Find if Path Exists in Graph", "X"), (1319, "Number of Operations to Make Network Connected", "X"),
              (839, "Similar String Groups", "X"), (1584, "Min Cost to Connect All Points", "X"),
              (952, "Largest Component Size by Common Factor", "X")])

P["dijkstra"] = dict(
    title="Dijkstra's shortest path", visual="dijkstra",
    summary="Weighted shortest paths with non-negative weights: always settle the closest unsettled node next.",
    spot=["Shortest path where edges have different non-negative costs", "Network delay, cheapest route, minimum effort",
          "Grid where moving costs vary per cell"],
    steps=["`dist[start] = 0`; heap = [(0, start)].",
           "Pop the smallest (d, u). If d > dist[u], it is stale: skip.",
           "Relax each edge (u, v, w): if d + w < dist[v], update and push.",
           "Extra limits (at most k stops)? Add them to the state or use Bellman-Ford."],
    template='''import heapq
from collections import defaultdict

def dijkstra(n, edges, src):
    graph = defaultdict(list)
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float("inf")] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue                     # stale entry
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(heap, (dist[v], v))
    return dist''',
    complexity="O((V + E) log V) with a binary heap.",
    traps=["Negative weights break Dijkstra: use Bellman-Ford.",
           "Cheapest Flights Within K Stops: plain Dijkstra on cost alone is wrong; track stops in the state or use Bellman-Ford with k + 1 rounds."],
    problems=[(787, "Cheapest Flights Within K Stops", "B"),
              (743, "Network Delay Time", "X"), (1514, "Path with Maximum Probability", "X"),
              (1631, "Path With Minimum Effort", "X"), (1976, "Number of Ways to Arrive at Destination", "X"),
              (778, "Swim in Rising Water", "X"), (1368, "Minimum Cost to Make at Least One Valid Path in a Grid", "X"),
              (882, "Reachable Nodes In Subdivided Graph", "X")])

P["heap-basics"] = dict(
    title="Heaps: repeated min or max", visual="heap",
    summary="A heap gives the smallest (or largest) item in O(1) and removes it in O(log n), even as items change.",
    spot=["Repeatedly take the largest or smallest, change it, put it back", "Schedule by earliest finish or highest priority",
          "Merge or combine the two cheapest items", "Simulations where the best choice changes after every step"],
    steps=["Python `heapq` is a min-heap. For a max-heap push negatives.",
           "`heapify(list)` in O(n), then pop and push as the process runs.",
           "Push tuples `(priority, tiebreak, item)` to order by priority."],
    template='''import heapq

def last_stone_weight(stones):
    heap = [-s for s in stones]          # max-heap via negation
    heapq.heapify(heap)
    while len(heap) > 1:
        a = -heapq.heappop(heap)
        b = -heapq.heappop(heap)
        if a != b:
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0''',
    complexity="push / pop O(log n), peek O(1), heapify O(n).",
    traps=["Tuples compare element by element: add a counter tiebreak when items aren't comparable.",
           "Python has no decrease-key; push a new entry and skip stale ones on pop."],
    problems=[(1962, "Remove Stones to Minimize the Total", "L"), (1167, "Minimum Cost to Connect Sticks", "L"),
              (1845, "Seat Reservation Manager", "B"), (2336, "Smallest Number in Infinite Set", "B"),
              (2182, "Construct String With Repeat Limit", "B"), (2462, "Total Cost to Hire K Workers", "B"),
              (2402, "Meeting Rooms III", "B"),
              (1046, "Last Stone Weight", "X"), (2208, "Minimum Operations to Halve Array Sum", "X"),
              (621, "Task Scheduler", "X"), (767, "Reorganize String", "X"), (253, "Meeting Rooms II", "X"),
              (1834, "Single-Threaded CPU", "X"), (502, "IPO", "X"), (871, "Minimum Number of Refueling Stops", "X")])

P["top-k"] = dict(
    title="Heaps: top k", visual="top_k",
    summary="Keep a heap of size k: the k largest so far, with the k-th largest at the root.",
    spot=["k largest / smallest / most frequent / closest", "k-th largest in an array or a stream",
          "k is much smaller than n"],
    steps=["For the k largest, use a min-heap of size k.",
           "Push each item; if the heap grows beyond k, pop the smallest.",
           "At the end the heap holds the answer; its root is the k-th largest.",
           "Alternatives: sort (O(n log n)), quickselect (O(n) average), bucket sort for frequencies."],
    template='''import heapq
from collections import Counter

def top_k_frequent(nums, k):
    heap = []
    for val, freq in Counter(nums).items():
        heapq.heappush(heap, (freq, val))
        if len(heap) > k:
            heapq.heappop(heap)          # drop the least frequent
    return [v for _, v in heap]

def kth_largest(nums, k):
    return heapq.nlargest(k, nums)[-1]''',
    complexity="O(n log k) time, O(k) memory.",
    traps=["k largest needs a MIN-heap (to evict the smallest of the kept set), and the reverse for k smallest.",
           "Closest points: compare squared distances, no square roots."],
    problems=[(215, "Kth Largest Element in an Array", "L"), (973, "K Closest Points to Origin", "L"),
              (703, "Kth Largest Element in a Stream", "L"),
              (692, "Top K Frequent Words", "B"), (373, "Find K Pairs with Smallest Sums", "B"),
              (347, "Top K Frequent Elements", "X"), (658, "Find K Closest Elements", "X"),
              (1481, "Least Number of Unique Integers after K Removals", "X"), (451, "Sort Characters By Frequency", "X"),
              (378, "Kth Smallest Element in a Sorted Matrix", "X")])

P["two-heaps-kway"] = dict(
    title="Two heaps and k-way merge", visual="two_heaps",
    summary="Two heaps split data into halves (running median); one heap of list heads merges k sorted lists.",
    spot=["Running median of a stream", "Merge k sorted lists or arrays", "Smallest range covering k lists",
          "Sliding window median"],
    steps=["Median: `low` is a max-heap, `high` a min-heap. Push to low, move low's top to high, rebalance sizes.",
           "Median is low's top (odd count) or the average of both tops.",
           "K-way merge: push (value, list index, element index) for each list's head.",
           "Pop the smallest, output it, push the next element from the same list."],
    template='''import heapq

class MedianFinder:
    def __init__(self):
        self.low, self.high = [], []     # low is a max-heap (negated)
    def add(self, x):
        heapq.heappush(self.low, -x)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))
    def median(self):
        if len(self.low) > len(self.high):
            return -self.low[0]
        return (-self.low[0] + self.high[0]) / 2

def merge_k(lists):
    heap = [(lst[0], i, 0) for i, lst in enumerate(lists) if lst]
    heapq.heapify(heap)
    out = []
    while heap:
        val, i, j = heapq.heappop(heap)
        out.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return out''',
    complexity="Median: O(log n) per add, O(1) per query. K-way merge: O(N log k) for N total elements.",
    traps=["Always route new values through one heap first, then rebalance, or halves get out of order.",
           "Linked-list nodes aren't comparable: include the index as a tiebreak."],
    problems=[(632, "Smallest Range Covering Elements from K Lists", "B"),
              (295, "Find Median from Data Stream", "X"), (480, "Sliding Window Median", "X"),
              (23, "Merge k Sorted Lists", "X"), (378, "Kth Smallest Element in a Sorted Matrix", "X"),
              (373, "Find K Pairs with Smallest Sums", "X"), (502, "IPO", "X")])

P["greedy"] = dict(
    title="Greedy", visual="greedy",
    summary="Make the locally best choice at each step and never revisit it. Usually sort first.",
    spot=["Maximise or minimise a count or total with a simple obvious choice", "Sorting by one key makes the choice clear",
          "Assign / match / pair items (cookies to children, boats for people)", "Reach the end with the fewest jumps"],
    steps=["Find the greedy choice: biggest first, smallest first, earliest finish, best ratio.",
           "Sort (or use a heap) so that choice is always at hand.",
           "Take it, update the state, repeat.",
           "Sanity-check with an exchange argument or a small counterexample before coding."],
    template='''def max_units(boxes, truck_size):     # boxes: [count, units_per_box]
    boxes.sort(key=lambda b: -b[1])      # densest first
    total = 0
    for count, units in boxes:
        take = min(count, truck_size)
        total += take * units
        truck_size -= take
        if truck_size == 0:
            break
    return total

def assign_cookies(greed, sizes):
    greed.sort(); sizes.sort()
    child = 0
    for s in sizes:
        if child < len(greed) and s >= greed[child]:
            child += 1
    return child''',
    complexity="Usually O(n log n) for the sort, then O(n).",
    traps=["Greedy is easy to believe and often wrong (coin change with arbitrary coins needs DP). Test a counterexample.",
           "Two pointers after sorting is the typical shape for pairing problems."],
    problems=[(1323, "Maximum 69 Number", "L"), (1710, "Maximum Units on a Truck", "L"),
              (1196, "How Many Apples Can You Put into the Basket", "L"), (1338, "Reduce Array Size to The Half", "L"),
              (1833, "Maximum Ice Cream Bars", "B"), (409, "Longest Palindrome", "B"), (455, "Assign Cookies", "B"),
              (1005, "Maximize Sum Of Array After K Negations", "B"), (2410, "Maximum Matching of Players With Trainers", "B"),
              (1663, "Smallest String With A Given Numeric Value", "B"), (2486, "Append Characters to String to Make Subsequence", "B"),
              (2405, "Optimal Partition of String", "B"), (11, "Container With Most Water", "B"),
              (2384, "Largest Palindromic Number", "B"), (2178, "Maximum Split of Positive Even Integers", "B"),
              (2139, "Minimum Moves to Reach Target Score", "B"), (2457, "Minimum Addition to Make Integer Beautiful", "B"),
              (1024, "Video Stitching", "B"), (2136, "Earliest Possible Day of Full Bloom", "B"),
              (1326, "Minimum Number of Taps to Open to Water a Garden", "B"),
              (2294, "Partition Array Such That Maximum Difference Is K", "X"), (881, "Boats to Save People", "X"),
              (1029, "Two City Scheduling", "X"), (55, "Jump Game", "X"), (45, "Jump Game II", "X"),
              (134, "Gas Station", "X"), (763, "Partition Labels", "X"), (846, "Hand of Straights", "X"),
              (135, "Candy", "X"), (402, "Remove K Digits", "X")])

P["intervals"] = dict(
    title="Intervals", visual="intervals",
    summary="Sort by start (or end), then sweep once, merging or counting overlaps.",
    spot=["Merge overlapping ranges, insert a new range", "Meeting rooms: can one person attend all? how many rooms?",
          "Remove the fewest intervals to stop overlaps", "Intersections of two interval lists"],
    steps=["Merge / insert: sort by start; extend the last merged interval when the next one overlaps.",
           "Max non-overlapping (or fewest removals): sort by END and greedily keep the earliest finishing.",
           "Rooms needed: sort starts and ends separately (or sweep +1/-1 events), track the running maximum.",
           "Two lists: two pointers; the intersection is [max(starts), min(ends)] when valid."],
    template='''def merge(intervals):
    intervals.sort()
    out = []
    for s, e in intervals:
        if out and s <= out[-1][1]:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return out

def erase_overlap(intervals):          # fewest removals
    intervals.sort(key=lambda x: x[1])
    removed, end = 0, float("-inf")
    for s, e in intervals:
        if s >= end:
            end = e
        else:
            removed += 1
    return removed''',
    complexity="O(n log n) for the sort, O(n) for the sweep.",
    traps=["Decide whether touching endpoints ([1,2] and [2,3]) overlap: problems differ.",
           "Sorting by start vs end is the whole trick; pick based on the goal (merge vs keep max)."],
    problems=[(57, "Insert Interval", "L"), (56, "Merge Intervals", "X"), (252, "Meeting Rooms", "X"),
              (253, "Meeting Rooms II", "X"), (435, "Non-overlapping Intervals", "X"),
              (452, "Minimum Number of Arrows to Burst Balloons", "X"), (986, "Interval List Intersections", "X"),
              (1288, "Remove Covered Intervals", "X"), (759, "Employee Free Time", "X"),
              (2402, "Meeting Rooms III", "X"), (1851, "Minimum Interval to Include Each Query", "X")])

P["binary-search-arrays"] = dict(
    title="Binary search on arrays", visual="binary_search",
    summary="On sorted data, compare with the middle and discard half: O(log n).",
    spot=["The input is sorted (or sorted then rotated)", "Find a target, an insert position, the first or last occurrence",
          "Many queries against a sorted list (sort once, then binary search each)", "O(log n) is required"],
    steps=["Pick a loop style and stick to it. The lower-bound form below never off-by-ones.",
           "`lo = 0`, `hi = n` (one past the end). While `lo < hi`: `mid = (lo + hi) // 2`.",
           "If `a[mid] < target`: `lo = mid + 1`, else `hi = mid`.",
           "`lo` is the first index with `a[lo] >= target` (insert position). Python: `bisect_left`."],
    template='''def lower_bound(a, target):              # first index with a[i] >= target
    lo, hi = 0, len(a)
    while lo < hi:
        mid = (lo + hi) // 2
        if a[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

from bisect import bisect_left, bisect_right
# count of x in sorted a: bisect_right(a, x) - bisect_left(a, x)''',
    complexity="O(log n) per search. Sorting first costs O(n log n).",
    traps=["Infinite loops come from `lo = mid` with `mid` rounding down; use the template above.",
           "Rotated arrays: one half is always sorted; check which half and whether the target is in it.",
           "2D sorted matrix: treat it as one flat array of length rows x cols."],
    problems=[(35, "Search Insert Position", "L"), (2389, "Longest Subsequence With Limited Sum", "L"),
              (374, "Guess Number Higher or Lower", "B"), (1855, "Maximum Distance Between a Pair of Values", "B"),
              (2476, "Closest Nodes Queries in a Binary Search Tree", "B"),
              (2250, "Count Number of Rectangles Containing Each Point", "B"), (1533, "Find the Index of the Large Integer", "B"),
              (540, "Single Element in a Sorted Array", "B"), (33, "Search in Rotated Sorted Array", "B"),
              (2251, "Number of Flowers in Full Bloom", "B"),
              (704, "Binary Search", "X"), (74, "Search a 2D Matrix", "X"), (2300, "Successful Pairs of Spells and Potions", "X"),
              (34, "Find First and Last Position of Element in Sorted Array", "X"), (153, "Find Minimum in Rotated Sorted Array", "X"),
              (162, "Find Peak Element", "X"), (981, "Time Based Key-Value Store", "X"), (4, "Median of Two Sorted Arrays", "X")])

P["binary-search-answer"] = dict(
    title="Binary search on the answer", visual="binary_search_answer",
    summary="When checking \"can it be done with value x?\" is easy and monotonic, binary search over x.",
    spot=["\"Minimum maximum\" or \"maximum minimum\" wording", "Smallest speed / capacity / days that works",
          "A check(x) that is false, false, ..., true, true (or the reverse)", "Answer range is huge (up to 10^9)"],
    steps=["Find the range of possible answers [lo, hi].",
           "Write `check(x)`: can we succeed with x? Usually a greedy O(n) pass.",
           "Binary search for the first x where check is true (or last where it is true).",
           "Total cost: O(n log(range))."],
    template='''def min_feasible(lo, hi, check):        # first x in [lo, hi] with check(x) True
    while lo < hi:
        mid = (lo + hi) // 2
        if check(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

import math
def min_eating_speed(piles, h):
    return min_feasible(1, max(piles),
                        lambda k: sum(math.ceil(p / k) for p in piles) <= h)''',
    complexity="O(log(range) x cost of check).",
    traps=["Make sure check is monotonic, or binary search returns garbage.",
           "For \"maximise the minimum\", search for the last true: flip the comparisons (or negate).",
           "Use integer ceil `(p + k - 1) // k` to avoid float issues."],
    problems=[(1283, "Find the Smallest Divisor Given a Threshold", "L"), (1231, "Divide Chocolate", "L"),
              (410, "Split Array Largest Sum", "L"),
              (2187, "Minimum Time to Complete Trips", "B"), (2226, "Maximum Candies Allocated to K Children", "B"),
              (2517, "Maximum Tastiness of Candy Basket", "B"), (2141, "Maximum Running Time of N Computers", "B"),
              (1482, "Minimum Number of Days to Make m Bouquets", "B"), (778, "Swim in Rising Water", "B"),
              (1970, "Last Day Where You Can Still Cross", "B"), (2258, "Escape the Spreading Fire", "B"),
              (875, "Koko Eating Bananas", "X"), (1011, "Capacity To Ship Packages Within D Days", "X"),
              (1631, "Path With Minimum Effort", "X"), (1870, "Minimum Speed to Arrive on Time", "X"),
              (2064, "Minimized Maximum of Products Distributed to Any Store", "X"),
              (1552, "Magnetic Force Between Two Balls", "X"), (774, "Minimize Max Distance to Gas Station", "X")])

P["backtracking-generation"] = dict(
    title="Backtracking: generating all candidates", visual="backtracking",
    summary="Build each candidate one choice at a time; after exploring a choice, undo it and try the next.",
    spot=["\"Return all\" subsets, permutations, combinations, paths", "Input is small (n <= 15 to 20)",
          "Every arrangement must be listed (so exponential output is expected)"],
    steps=["Write `backtrack(state)` where state is the partial answer (path) plus a position or `used` set.",
           "If the path is complete, record a COPY.",
           "For each valid next choice: add it, recurse, remove it.",
           "Subsets/combinations pass a `start` index so you don't revisit earlier elements."],
    template='''def subsets(nums):
    out, path = [], []
    def backtrack(start):
        out.append(path[:])              # every node is a subset
        for i in range(start, len(nums)):
            path.append(nums[i])
            backtrack(i + 1)
            path.pop()                   # undo
    backtrack(0)
    return out

def permutations(nums):
    out, path, used = [], [], [False] * len(nums)
    def backtrack():
        if len(path) == len(nums):
            out.append(path[:]); return
        for i, x in enumerate(nums):
            if not used[i]:
                used[i] = True; path.append(x)
                backtrack()
                path.pop(); used[i] = False
    backtrack()
    return out''',
    complexity="Subsets O(n x 2^n), permutations O(n x n!), combinations O(k x C(n, k)).",
    traps=["Append `path[:]`, not `path` (the list keeps changing).",
           "Duplicates in input: sort, then skip `nums[i] == nums[i-1]` at the same depth (`i > start`).",
           "Graph paths in a DAG need no visited set; general graphs do."],
    problems=[(797, "All Paths From Source to Target", "L"), (17, "Letter Combinations of a Phone Number", "L"),
              (47, "Permutations II", "B"), (491, "Non-decreasing Subsequences", "B"),
              (1415, "The k-th Lexicographical String of All Happy Strings of Length n", "B"),
              (78, "Subsets", "X"), (90, "Subsets II", "X"), (46, "Permutations", "X"), (77, "Combinations", "X"),
              (784, "Letter Case Permutation", "X"), (1863, "Sum of All Subset XOR Totals", "X"),
              (2597, "The Number of Beautiful Subsets", "X")])

P["backtracking-constrained"] = dict(
    title="Backtracking: constrained search", visual="constrained_bt",
    summary="Same choose / explore / undo loop, but prune hard: stop any branch that already breaks a rule.",
    spot=["Sum to a target with limits (combination sums)", "Board puzzles: N-Queens, Sudoku, word search",
          "Valid strings: parentheses, IP addresses, palindrome partitions", "Fair distribution with a small n"],
    steps=["Carry the remaining budget (target left, open brackets left) in the call.",
           "Prune: return as soon as the remainder goes negative or a rule is broken.",
           "Grids: mark the cell before recursing, restore it after.",
           "Order choices (sort) so pruning kicks in early."],
    template='''def combination_sum(candidates, target):
    candidates.sort()
    out, path = [], []
    def backtrack(start, remaining):
        if remaining == 0:
            out.append(path[:]); return
        for i in range(start, len(candidates)):
            c = candidates[i]
            if c > remaining:
                break                    # sorted: no later c fits
            path.append(c)
            backtrack(i, remaining - c)  # i: reuse allowed
            path.pop()
    backtrack(0, target)
    return out

def generate_parentheses(n):
    out = []
    def bt(s, open_, close):
        if len(s) == 2 * n:
            out.append(s); return
        if open_ < n:     bt(s + "(", open_ + 1, close)
        if close < open_: bt(s + ")", open_, close + 1)
    bt("", 0, 0)
    return out''',
    complexity="Exponential in the worst case; pruning is what makes it pass.",
    traps=["Restore grid cells on every return path.",
           "Word Search II: put the words in a trie and walk the board once, not once per word."],
    problems=[(22, "Generate Parentheses", "L"), (967, "Numbers With Same Consecutive Differences", "L"),
              (216, "Combination Sum III", "L"),
              (40, "Combination Sum II", "B"), (2305, "Fair Distribution of Cookies", "B"), (93, "Restore IP Addresses", "B"),
              (131, "Palindrome Partitioning", "B"), (980, "Unique Paths III", "B"),
              (39, "Combination Sum", "X"), (79, "Word Search", "X"), (51, "N-Queens", "X"), (52, "N-Queens II", "X"),
              (37, "Sudoku Solver", "X"), (212, "Word Search II", "X"), (698, "Partition to K Equal Sum Subsets", "X"),
              (473, "Matchsticks to Square", "X")])

P["dp-1d"] = dict(
    title="Dynamic programming: 1D", visual="dp_1d",
    summary="The answer for i is built from a few smaller answers. Store each once instead of recomputing.",
    spot=["Count the ways, or find the min / max cost, to reach position i", "Choices at each step that affect the future (rob or skip)",
          "Brute-force recursion repeats the same subproblems", "Greedy fails on a small counterexample"],
    steps=["State: define `dp[i]` in words (\"min cost to reach step i\").",
           "Recurrence: how `dp[i]` depends on earlier entries.",
           "Base cases.",
           "Order: compute in an order where dependencies are ready (or memoise recursion).",
           "Space: if only the last one or two values are used, keep just those."],
    template='''from functools import cache

def min_cost_climbing(cost):              # bottom-up
    n = len(cost)
    dp = [0] * (n + 1)                   # dp[i]: min cost to stand on step i
    for i in range(2, n + 1):
        dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
    return dp[n]

def coin_change(coins, amount):          # top-down
    @cache
    def best(rem):
        if rem == 0: return 0
        if rem < 0:  return float("inf")
        return 1 + min(best(rem - c) for c in coins)
    ans = best(amount)
    return -1 if ans == float("inf") else ans''',
    complexity="States x transitions. Usually O(n) or O(n x k) time; O(n) memory, often reducible to O(1).",
    traps=["Write the state definition in words first; most bugs come from a vague state.",
           "Coin change counts: loop coins outside amounts for combinations, inside for permutations.",
           "Deep top-down recursion can hit Python's limit; go bottom-up for n around 10^4+."],
    problems=[(70, "Climbing Stairs", "L"), (746, "Min Cost Climbing Stairs", "L"), (322, "Coin Change", "L"),
              (1137, "N-th Tribonacci Number", "B"), (118, "Pascal's Triangle", "B"), (494, "Target Sum", "B"),
              (213, "House Robber II", "B"), (1218, "Longest Arithmetic Subsequence of Given Difference", "B"),
              (518, "Coin Change II", "B"), (139, "Word Break", "B"), (337, "House Robber III", "B"),
              (1155, "Number of Dice Rolls With Target Sum", "B"), (1027, "Longest Arithmetic Subsequence", "B"),
              (368, "Largest Divisible Subset", "B"),
              (198, "House Robber", "X"), (2140, "Solving Questions With Brainpower", "X"), (91, "Decode Ways", "X"),
              (300, "Longest Increasing Subsequence", "X"), (53, "Maximum Subarray", "X"), (152, "Maximum Product Subarray", "X"),
              (279, "Perfect Squares", "X"), (377, "Combination Sum IV", "X"), (1235, "Maximum Profit in Job Scheduling", "X")])

P["dp-multi-state"] = dict(
    title="Dynamic programming: multiple states", visual="dp_states",
    summary="When the future depends on more than the index, add that extra fact to the state.",
    spot=["Stock problems with holding / cooldown / fee / transaction limits", "Game theory: whose turn, what's left",
          "Knapsack: index plus remaining capacity", "Choosing from both ends (index i and count used)"],
    steps=["List everything the next decision depends on: that tuple is the state.",
           "Write `dp(i, holding)` or `dp(i, k_left)` and its transitions.",
           "Base cases on the boundary (past the last day: profit 0).",
           "Estimate states x transitions to be sure it fits the limits."],
    template='''def max_profit_with_fee(prices, fee):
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
    return dp(0, False, k)''',
    complexity="Number of states x work per state, e.g. O(n x k x 2) for stock with k transactions.",
    traps=["Updating `free` and `hold` in place: use simultaneous assignment or temporaries.",
           "0/1 knapsack in one dimension: loop capacity downwards so each item is used once."],
    problems=[(714, "Best Time to Buy and Sell Stock with Transaction Fee", "L"),
              (309, "Best Time to Buy and Sell Stock with Cooldown", "L"),
              (474, "Ones and Zeroes", "B"), (1406, "Stone Game III", "B"),
              (121, "Best Time to Buy and Sell Stock", "X"), (122, "Best Time to Buy and Sell Stock II", "X"),
              (123, "Best Time to Buy and Sell Stock III", "X"), (188, "Best Time to Buy and Sell Stock IV", "X"),
              (416, "Partition Equal Subset Sum", "X"), (877, "Stone Game", "X"),
              (1770, "Maximum Score from Performing Multiplication Operations", "X"),
              (2218, "Maximum Value of K Coins From Piles", "X"), (1473, "Paint House III", "X"), (256, "Paint House", "X")])

P["dp-grid-strings"] = dict(
    title="Dynamic programming: grids and two strings", visual="dp_grid",
    summary="A 2D table: grid cells, or prefixes of two strings. Each cell combines its neighbours above and to the left.",
    spot=["Count paths or min path sum in a grid moving right/down", "Two strings: LCS, edit distance, interleaving",
          "Palindromic substrings or subsequences (interval DP over i..j)", "Largest square of 1s"],
    steps=["Grid: `dp[r][c]` from `dp[r-1][c]` and `dp[r][c-1]` (and diagonal if allowed).",
           "Strings: `dp[i][j]` over prefixes `a[:i]`, `b[:j]`; match moves diagonally, mismatch takes the best neighbour.",
           "Initialise row 0 and column 0 carefully (empty prefix, first row of the grid).",
           "Roll to one row when only the previous row is needed."],
    template='''def unique_paths_with_obstacles(grid):
    R, C = len(grid), len(grid[0])
    dp = [0] * C
    dp[0] = 1
    for r in range(R):
        for c in range(C):
            if grid[r][c] == 1:
                dp[c] = 0
            elif c > 0:
                dp[c] += dp[c - 1]       # above (old dp[c]) + left
    return dp[-1]

def lcs(a, b):
    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    return dp[-1][-1]''',
    complexity="O(rows x cols) or O(len(a) x len(b)) time; memory reducible to one row.",
    traps=["Off-by-one between string index i-1 and table index i.",
           "Interval DP (palindromes): fill by increasing length, not by row."],
    problems=[(63, "Unique Paths II", "L"), (931, "Minimum Falling Path Sum", "L"),
              (1035, "Uncrossed Lines", "B"), (221, "Maximal Square", "B"),
              (62, "Unique Paths", "X"), (64, "Minimum Path Sum", "X"), (120, "Triangle", "X"),
              (1143, "Longest Common Subsequence", "X"), (72, "Edit Distance", "X"), (583, "Delete Operation for Two Strings", "X"),
              (97, "Interleaving String", "X"), (516, "Longest Palindromic Subsequence", "X"),
              (5, "Longest Palindromic Substring", "X"), (647, "Palindromic Substrings", "X"),
              (174, "Dungeon Game", "X"), (10, "Regular Expression Matching", "X")])

P["difference-array"] = dict(
    title="Difference array", visual="difference_array",
    summary="Apply many range updates in O(1) each, then recover the final array with one prefix sum.",
    spot=["Many \"add v to every element in [l, r]\" updates, read the result at the end",
          "Counting how many intervals cover each point", "Capacity checks along a route (car pooling)"],
    steps=["`diff = [0] * (n + 1)`.",
           "For each update (l, r, v): `diff[l] += v`, `diff[r + 1] -= v`.",
           "Prefix-sum `diff` to get the final values.",
           "Huge coordinate range? Use a sorted map of change points (sweep line) instead."],
    template='''def apply_ranges(n, updates):          # updates: (l, r, v), inclusive
    diff = [0] * (n + 1)
    for l, r, v in updates:
        diff[l] += v
        diff[r + 1] -= v
    out, run = [], 0
    for i in range(n):
        run += diff[i]
        out.append(run)
    return out''',
    complexity="O(1) per update, O(n) to materialise.",
    traps=["Size n + 1 so `r + 1` never overflows.",
           "Half-open vs closed ranges: car pooling drop-offs happen at `to`, so subtract at `to`, not `to + 1`."],
    problems=[(370, "Range Addition", "X"), (1094, "Car Pooling", "X"), (1109, "Corporate Flight Bookings", "X"),
              (2381, "Shifting Letters II", "X"), (2251, "Number of Flowers in Full Bloom", "X"),
              (1854, "Maximum Population Year", "X"), (732, "My Calendar III", "X")])

P["trie"] = dict(
    title="Tries", visual="trie",
    summary="A tree keyed by characters. Shared prefixes share a path, so prefix queries cost O(length).",
    spot=["Autocomplete, prefix search, \"starts with\"", "Many words searched against one board or stream",
          "Replace words by their shortest root", "Maximum XOR of two numbers (binary trie)"],
    steps=["Each node: `children` dict and an `end` flag (or a count).",
           "Insert: walk/create one node per character; mark the last node as end.",
           "Search: walk; fail on a missing child; check `end` for whole words.",
           "Store extra data on nodes (top suggestions, prefix counts) when queries need it."],
    template='''class Trie:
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
        return self._walk(prefix) is not None''',
    complexity="O(L) per insert or lookup; memory O(total characters stored).",
    traps=["Mark the end of each word: \"app\" and \"apple\" share a path.",
           "Word Search II: remove found words from the trie to avoid duplicates and speed up."],
    problems=[(208, "Implement Trie (Prefix Tree)", "L"), (211, "Design Add and Search Words Data Structure", "X"),
              (1268, "Search Suggestions System", "X"), (648, "Replace Words", "X"), (14, "Longest Common Prefix", "X"),
              (2416, "Sum of Prefix Scores of Strings", "X"), (421, "Maximum XOR of Two Numbers in an Array", "X"),
              (212, "Word Search II", "X"), (336, "Palindrome Pairs", "X")])

P["bit-manipulation"] = dict(
    title="Bit manipulation", visual="bits",
    summary="Use the binary form directly: XOR to cancel pairs, masks to test and set bits, integers as subsets.",
    spot=["\"Every element appears twice except one\"", "Count set bits, power of two, Hamming distance",
          "Enumerate subsets of a small set (n <= 20) as bitmasks", "No extra memory allowed"],
    steps=["XOR everything: pairs cancel, the single number remains.",
           "Test bit k: `(x >> k) & 1`. Set: `x | (1 << k)`. Clear: `x & ~(1 << k)`.",
           "Count bits: `n &= n - 1` drops the lowest set bit per loop.",
           "Subsets: loop `mask` from 0 to `2^n - 1`, include item i when bit i is set."],
    template='''def single_number(nums):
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
    return bin(a ^ b).count("1")''',
    complexity="O(number of bits) per number, usually treated as O(1).",
    traps=["Python ints are unbounded: mask with `& 0xFFFFFFFF` to emulate 32-bit behaviour.",
           "Operator precedence: wrap shifts and masks in parentheses."],
    problems=[(461, "Hamming Distance", "L"), (136, "Single Number", "X"), (191, "Number of 1 Bits", "X"),
              (338, "Counting Bits", "X"), (231, "Power of Two", "X"), (268, "Missing Number", "X"),
              (190, "Reverse Bits", "X"), (371, "Sum of Two Integers", "X"), (137, "Single Number II", "X"),
              (260, "Single Number III", "X"), (1318, "Minimum Flips to Make a OR b Equal to c", "X"),
              (201, "Bitwise AND of Numbers Range", "X")])

P["modular-arithmetic"] = dict(
    title="Modular arithmetic", visual="modular",
    summary="\"Return the answer modulo 10^9 + 7\": reduce after every operation so numbers stay small.",
    spot=["The statement asks for the answer mod 10^9 + 7", "Counting problems whose answers explode (DP counts, combinatorics)",
          "Fast power: x^n for huge n"],
    steps=["Apply `% MOD` after every addition and multiplication inside loops.",
           "Subtraction: add MOD before taking the remainder to stay non-negative.",
           "Powers: `pow(base, exp, MOD)` (fast exponentiation by squaring).",
           "Division: multiply by the modular inverse `pow(b, MOD - 2, MOD)` (MOD prime)."],
    template='''MOD = 10**9 + 7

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
    return pow(5, even, MOD) * pow(4, odd, MOD) % MOD''',
    complexity="O(log exp) for fast power; O(1) per reduced operation.",
    traps=["Reducing only at the end is wrong in fixed-width languages (overflow) and slow in Python.",
           "Don't take max/min of values after reducing mod: the order is lost."],
    problems=[(1922, "Count Good Numbers", "X"), (50, "Pow(x, n)", "X"), (372, "Super Pow", "X"),
              (1922, "Count Good Numbers", "X"), (62, "Unique Paths", "X"), (1569, "Number of Ways to Reorder Array to Get Same BST", "X")])

# de-duplicate any accidental repeats within a page, keeping the first (strongest) tag
for _p in P.values():
    seen, uniq = set(), []
    for n, t, s in _p["problems"]:
        if n not in seen:
            seen.add(n); uniq.append((n, t, s))
    _p["problems"] = uniq
