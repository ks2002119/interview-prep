"""One function per pattern visual. Each returns SVG text."""
from svg import (Svg, array, pointer, bracket, node, edge, legend,
                 GREEN, TEAL, LIME, CORAL, AMBER, BLUE, GREY)


def two_pointers():
    s = Svg(720, 300, "Two pointers: left and right move toward each other on a sorted array")
    s.text(24, 26, "Opposite ends: pair sum in a sorted array, target = 13", size=15, weight=600, anchor="start")
    vals = [1, 3, 4, 6, 8, 9, 11]
    c = array(s, 40, 60, vals, cw=56, fills={1: LIME, 6: LIME})
    pointer(s, c[1], 104, "left", color=TEAL)
    pointer(s, c[6], 104, "right", color=CORAL)
    s.text(500, 140, "3 + 11 = 14 > 13", size=14, mono=True, anchor="start")
    s.text(500, 162, "too big: right -= 1", size=13, cls="mute", anchor="start")
    s.text(24, 200, "Two inputs: merge two sorted arrays", size=15, weight=600, anchor="start")
    a = array(s, 40, 222, [1, 4, 7], cw=48, fills={1: LIME}, idx=False)
    b = array(s, 230, 222, [2, 3, 9], cw=48, fills={2: LIME}, idx=False)
    s.text(c[0] - 18, 280, "i", size=13, weight=600, fill=TEAL)
    s.text(a[1], 280, "i", size=13, weight=600, fill=TEAL)
    s.text(b[2], 280, "j", size=13, weight=600, fill=CORAL)
    s.text(420, 242, "take the smaller head,", size=13, cls="mute", anchor="start")
    s.text(420, 262, "advance only that pointer", size=13, cls="mute", anchor="start")
    return s.render()


def sliding_window():
    s = Svg(720, 250, "Sliding window: grow on the right, shrink from the left while the window is invalid")
    s.text(24, 26, "Longest subarray with sum <= 8", size=15, weight=600, anchor="start")
    vals = [3, 1, 2, 7, 4, 2, 1, 1, 5]
    fills = {i: LIME for i in range(4, 8)}
    c = array(s, 40, 74, vals, cw=56, fills=fills)
    bracket(s, c[4] - 24, c[7] + 24, 62, "window: sum 8, length 4")
    pointer(s, c[4], 118, "left", color=TEAL)
    pointer(s, c[7], 118, "right", color=CORAL)
    s.text(24, 196, "1. right += 1, add nums[right]", size=13.5, anchor="start", mono=True)
    s.text(24, 218, "2. while sum > k: remove nums[left], left += 1", size=13.5, anchor="start", mono=True)
    s.text(24, 240, "3. window is valid: best = max(best, right - left + 1)", size=13.5, anchor="start", mono=True)
    return s.render()


def prefix_sum():
    s = Svg(720, 250, "Prefix sum: precompute running totals so any range sum is one subtraction")
    s.text(24, 26, "sum(i..j) = prefix[j + 1] - prefix[i]", size=15, weight=600, anchor="start", mono=True)
    s.text(30, 75, "nums", size=13, cls="mute", anchor="start")
    c = array(s, 110, 55, [5, 2, 6, 1, 3, 4], cw=56, fills={2: LIME, 3: LIME, 4: LIME})
    s.text(30, 165, "prefix", size=13, cls="mute", anchor="start")
    p = array(s, 82, 145, [0, 5, 7, 13, 14, 17, 21], cw=56, fills={2: AMBER, 5: TEAL})
    bracket(s, c[2] - 24, c[4] + 24, 45, "sum(2..4) = 10")
    s.text(470, 215, "17 - 7 = 10", size=15, mono=True, weight=600, anchor="start")
    s.text(24, 228, "Build once in O(n). Each query is O(1).", size=13, cls="mute", anchor="start")
    return s.render()


def subarray_types():
    s = Svg(720, 230, "Substring and subarray are contiguous; a subsequence keeps order but can skip")
    vals = list("abcde")
    s.text(24, 26, "Subarray / substring: contiguous", size=15, weight=600, anchor="start")
    array(s, 40, 44, vals, cw=50, fills={1: LIME, 2: LIME, 3: LIME}, idx=False)
    s.text(320, 64, "n(n+1)/2 of them: O(n^2)", size=13, cls="mute", anchor="start")
    s.text(24, 120, "Subsequence: keep order, skip any", size=15, weight=600, anchor="start")
    array(s, 40, 138, vals, cw=50, fills={0: LIME, 2: LIME, 4: LIME}, idx=False)
    s.text(320, 158, "2^n of them: needs DP or greedy", size=13, cls="mute", anchor="start")
    s.text(24, 212, "Count subarrays ending at each index: adds (right - left + 1) per step", size=13, anchor="start")
    return s.render()


def hash_existence():
    s = Svg(720, 230, "Hash set: one pass, check if the complement was already seen")
    s.text(24, 26, "Two sum, target = 9: for each x, is 9 - x in the set?", size=15, weight=600, anchor="start")
    c = array(s, 40, 54, [2, 7, 11, 15], cw=56, fills={1: LIME})
    pointer(s, c[1], 98, "x = 7", color=CORAL)
    s.rect(330, 54, 360, 120, r=10)
    s.text(350, 78, "seen = { value: index }", size=14, mono=True, anchor="start", weight=600)
    s.rect(350, 96, 120, 34, fill=AMBER, r=6)
    s.text(410, 113, "2 : 0", size=14, mono=True)
    s.text(490, 113, "9 - 7 = 2 found", size=13, anchor="start", fill=TEAL, weight=600)
    s.text(350, 152, "lookup and insert are O(1) on average", size=12.5, cls="mute", anchor="start")
    s.text(24, 205, "Trade O(n) memory for O(1) lookups: turns O(n^2) pair checks into O(n).", size=13, anchor="start")
    return s.render()


def hash_counting():
    s = Svg(720, 250, "Counting with a hash map, and the prefix-count trick for subarrays")
    s.text(24, 26, "Frequency map", size=15, weight=600, anchor="start")
    array(s, 40, 44, list("abacab"), cw=46, idx=False)
    s.text(330, 64, "->", size=18, weight=600)
    for i, (k, v) in enumerate([("a", 3), ("b", 2), ("c", 1)]):
        s.rect(370 + i * 86, 46, 76, 36, fill=LIME, r=6)
        s.text(408 + i * 86, 64, f"{k}: {v}", size=14, mono=True)
    s.text(24, 122, "Subarrays summing to k: count prefix sums seen so far", size=15, weight=600, anchor="start")
    s.text(24, 152, "answer += counts[curr - k];  counts[curr] += 1", size=14, mono=True, anchor="start")
    s.text(24, 182, "If an earlier prefix equals curr - k, the part between them sums to k.", size=13, cls="mute", anchor="start")
    s.text(24, 210, "Seed counts[0] = 1 so subarrays starting at index 0 are counted.", size=13, cls="mute", anchor="start")
    return s.render()


def linked_list(nodes, fills, y, s, x0=40, gap=104, labels=None, rev_upto=-1):
    xs = []
    for i, v in enumerate(nodes):
        x = x0 + i * gap
        s.rect(x, y, 60, 40, fill=fills.get(i), r=8)
        dark = fills.get(i) in (GREEN, TEAL, CORAL, BLUE)
        s.text(x + 30, y + 20, v, size=15, mono=True, fill="#fff" if dark else None)
        xs.append(x)
    for i in range(len(nodes) - 1):
        if i < rev_upto:
            s.line(xs[i + 1] - 2, y + 20, xs[i] + 62, y + 20, sw=2, arrow=True, color=TEAL)
        elif i == rev_upto:
            continue
        else:
            s.line(xs[i] + 62, y + 20, xs[i + 1] - 4, y + 20, sw=2, arrow=True)
    if labels:
        for i, (lab, col) in labels.items():
            s.text(xs[i] + 30, y + 58, lab, size=13, weight=600, fill=col)
    return xs


def fast_slow():
    s = Svg(720, 230, "Fast and slow pointers: fast moves two steps per one slow step")
    s.text(24, 26, "Find the middle: when fast reaches the end, slow is in the middle", size=15, weight=600, anchor="start")
    linked_list([1, 2, 3, 4, 5], {2: LIME}, 56, s, labels={2: ("slow", TEAL), 4: ("fast", CORAL)})
    s.text(570, 76, "-> null", size=14, mono=True, anchor="start")
    s.text(24, 160, "Cycle check: if there is a loop, fast laps slow and they meet.", size=13.5, anchor="start")
    s.text(24, 184, "k-th from end: move fast k steps first, then move both together.", size=13.5, anchor="start")
    s.text(24, 208, "All in O(n) time and O(1) memory.", size=13, cls="mute", anchor="start")
    return s.render()


def reversal():
    s = Svg(720, 240, "Reversing a linked list: flip one next pointer per step using prev, curr, next")
    s.text(24, 26, "Mid-way through reversing 1 -> 2 -> 3 -> 4", size=15, weight=600, anchor="start")
    linked_list([1, 2, 3, 4], {1: LIME, 2: AMBER}, 60, s, rev_upto=1,
                labels={1: ("prev", TEAL), 2: ("curr", CORAL), 3: ("next", BLUE)})
    s.text(24, 160, "next = curr.next;  curr.next = prev;  prev = curr;  curr = next", size=14, mono=True, anchor="start")
    s.text(24, 190, "Green arrows are already flipped. Save next before you overwrite curr.next.", size=13, cls="mute", anchor="start")
    s.text(24, 214, "Return prev at the end: it is the new head.", size=13, cls="mute", anchor="start")
    return s.render()


def dummy_node():
    s = Svg(720, 200, "Dummy head node: removes the special case of changing the real head")
    s.text(24, 26, "Remove all nodes equal to 6", size=15, weight=600, anchor="start")
    linked_list(["dummy", 6, 2, 6, 3], {0: GREY, 1: CORAL, 3: CORAL}, 56, s)
    s.text(24, 140, "Start at dummy; when curr.next is a target, skip it: curr.next = curr.next.next", size=13.5, anchor="start", mono=True)
    s.text(24, 170, "Return dummy.next, so deleting the original head needs no extra code.", size=13, cls="mute", anchor="start")
    return s.render()


def stack():
    s = Svg(720, 250, "Stack: last in, first out. Valid parentheses pushes openers and pops on closers")
    s.text(24, 26, "Valid parentheses: \"( [ { } ] )\"", size=15, weight=600, anchor="start")
    for i, ch in enumerate(["(", "[", "{"]):
        y = 190 - i * 44
        s.rect(80, y, 90, 38, fill=LIME if i < 2 else AMBER, r=6)
        s.text(125, y + 19, ch, size=18, mono=True)
    s.line(70, 232, 180, 232, sw=3)
    s.text(125, 244, "stack", size=12, cls="mute")
    s.text(250, 110, "next char \"}\" matches top \"{\": pop", size=14, anchor="start")
    s.text(250, 140, "mismatch or empty stack on a closer: invalid", size=13.5, cls="mute", anchor="start")
    s.text(250, 170, "stack not empty at the end: invalid", size=13.5, cls="mute", anchor="start")
    s.text(250, 210, "Use when the most recent item decides what happens next.", size=13, anchor="start")
    return s.render()


def queue():
    s = Svg(720, 220, "Queue: first in, first out; a deque pushes and pops at both ends in O(1)")
    s.text(24, 26, "Queue (FIFO)", size=15, weight=600, anchor="start")
    c = array(s, 140, 50, ["a", "b", "c", "d"], cw=56, idx=False, fills={0: CORAL})
    s.line(70, 70, 136, 70, arrow=True, sw=2.5)
    s.text(60, 70, "", size=1)
    s.line(c[0] - 26, 104, c[0] - 70, 104, arrow=True, sw=2.5, color=CORAL)
    s.text(c[0] - 46, 120, "popleft", size=12, fill=CORAL, weight=600)
    s.line(390, 70, 360, 70, arrow=True, sw=2.5)
    s.text(420, 70, "append", size=12, cls="mute", anchor="start")
    s.text(24, 160, "BFS, recent-calls windows, task processing in arrival order.", size=13.5, anchor="start")
    s.text(24, 186, "In Python use collections.deque; list.pop(0) is O(n).", size=13, cls="mute", anchor="start")
    return s.render()


def monotonic():
    s = Svg(720, 270, "Monotonic stack: keep the stack decreasing; each pop finds that element's next greater value")
    s.text(24, 26, "Next greater element, temps = [73, 74, 75, 71, 69, 72]", size=15, weight=600, anchor="start", mono=True)
    temps = [73, 74, 75, 71, 69, 72]
    base = 210
    for i, t in enumerate(temps):
        h = (t - 60) * 9
        col = CORAL if i == 5 else (AMBER if i in (3, 4) else LIME)
        s.rect(50 + i * 70, base - h, 52, h, fill=col, r=4)
        s.text(76 + i * 70, base - h - 12, t, size=13, mono=True)
        s.text(76 + i * 70, base + 14, i, size=11, cls="mute", mono=True)
    s.text(500, 90, "stack (indices): [2, 3, 4]", size=13.5, mono=True, anchor="start")
    s.text(500, 116, "72 arrives:", size=13.5, anchor="start", weight=600)
    s.text(500, 140, "pop 4 (69): answer 72", size=13, anchor="start", fill=TEAL)
    s.text(500, 162, "pop 3 (71): answer 72", size=13, anchor="start", fill=TEAL)
    s.text(500, 184, "75 > 72: stop, push 5", size=13, anchor="start", cls="mute")
    s.text(24, 252, "Each index is pushed once and popped once: O(n) total.", size=13, cls="mute", anchor="start")
    return s.render()


TREE = {  # id: (x, y, label)
    1: (360, 60, "1"), 2: (220, 130, "2"), 3: (500, 130, "3"),
    4: (150, 200, "4"), 5: (290, 200, "5"), 6: (430, 200, "6"), 7: (570, 200, "7")}
TREE_E = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]


def draw_tree(s, fills=None, labels=None, dy=0, nodes=TREE, edges=TREE_E):
    fills = fills or {}
    for a, b in edges:
        edge(s, nodes[a][0], nodes[a][1] + dy, nodes[b][0], nodes[b][1] + dy)
    for k, (x, y, lab) in nodes.items():
        node(s, x, y + dy, (labels or {}).get(k, lab), fill=fills.get(k))


def tree_dfs():
    s = Svg(720, 290, "Depth-first search on a binary tree: go deep down one branch before the next")
    s.text(24, 26, "DFS visits a whole subtree before its sibling (recursion or a stack)", size=15, weight=600, anchor="start")
    draw_tree(s, fills={1: LIME, 2: LIME, 4: AMBER}, dy=10)
    s.text(24, 252, "preorder 1 2 4 5 3 6 7  |  inorder 4 2 5 1 6 3 7  |  postorder 4 5 2 6 7 3 1", size=13.5, mono=True, anchor="start")
    s.text(24, 276, "Return values flow up: answer(node) = combine(answer(left), answer(right)).", size=13, cls="mute", anchor="start")
    return s.render()


def tree_bfs():
    s = Svg(720, 290, "Breadth-first search on a tree: process one level at a time with a queue")
    s.text(24, 26, "BFS: one level at a time", size=15, weight=600, anchor="start")
    draw_tree(s, fills={1: TEAL, 2: AMBER, 3: AMBER, 4: LIME, 5: LIME, 6: LIME, 7: LIME}, dy=10)
    for y, lab in [(70, "level 0"), (140, "level 1"), (210, "level 2")]:
        s.text(660, y, lab, size=12.5, cls="mute")
    s.text(24, 254, "for each level: size = len(queue); pop size nodes; push their children", size=13.5, mono=True, anchor="start")
    s.text(24, 278, "Use for level averages, right side view, zigzag, min depth.", size=13, cls="mute", anchor="start")
    return s.render()


def bst():
    s = Svg(720, 290, "Binary search tree: left subtree smaller, right subtree larger, so search discards half")
    nodes = {1: (360, 60, "8"), 2: (220, 130, "3"), 3: (500, 130, "10"),
             4: (150, 200, "1"), 5: (290, 200, "6"), 6: (430, 200, "9"), 7: (570, 200, "14")}
    s.text(24, 26, "Search for 6: 8 -> left -> 3 -> right -> 6", size=15, weight=600, anchor="start")
    draw_tree(s, fills={1: LIME, 2: LIME, 5: TEAL}, nodes=nodes, dy=10)
    s.text(24, 254, "left < node < right at every node. Inorder traversal gives sorted order.", size=13.5, anchor="start")
    s.text(24, 278, "O(h) per operation: O(log n) if balanced, O(n) if it degrades to a line.", size=13, cls="mute", anchor="start")
    return s.render()


GRAPH = {"A": (90, 90), "B": (230, 60), "C": (230, 170), "D": (380, 110), "E": (520, 60), "F": (520, 180)}


def graph_dfs():
    s = Svg(720, 270, "Graph DFS: mark visited, explore each neighbour fully; count components")
    s.text(24, 26, "Connected components: start DFS from every unvisited node", size=15, weight=600, anchor="start")
    g = {"A": (90, 110), "B": (200, 70), "C": (200, 160), "D": (420, 90), "E": (540, 90), "F": (480, 180)}
    for a, b in [("A", "B"), ("A", "C"), ("B", "C"), ("D", "E"), ("D", "F"), ("E", "F")]:
        edge(s, *g[a], *g[b])
    for k, (x, y) in g.items():
        node(s, x, y, k, fill=LIME if k in "ABC" else AMBER)
    s.text(150, 210, "component 1", size=12.5, cls="mute")
    s.text(480, 225, "component 2", size=12.5, cls="mute")
    s.text(24, 252, "Grid version: each cell is a node; neighbours are up, down, left, right.", size=13, cls="mute", anchor="start")
    return s.render()


def graph_bfs():
    s = Svg(720, 300, "Graph BFS on a grid: expands in rings, so the first time you reach a cell is the shortest path")
    s.text(24, 26, "Shortest path in an unweighted grid: distance rings from S", size=15, weight=600, anchor="start")
    dist = [[0, 1, 2, 3, 4], [1, None, None, 4, 5], [2, 3, None, 5, 6], [3, 4, 5, 6, 7]]
    for r, row in enumerate(dist):
        for c, d in enumerate(row):
            x, y = 40 + c * 52, 50 + r * 52
            if d is None:
                s.rect(x, y, 48, 48, fill="#55645e", r=6)
            else:
                shade = [TEAL, LIME, LIME, AMBER, AMBER, CORAL, CORAL, CORAL][d]
                s.rect(x, y, 48, 48, fill=shade, r=6, opacity=1)
                s.text(x + 24, y + 24, "S" if d == 0 else d, size=15, mono=True,
                       fill="#fff" if shade in (TEAL, CORAL) else None, weight=600)
    s.text(330, 80, "queue = [(start, 0)]; visited = {start}", size=13, mono=True, anchor="start")
    s.text(330, 106, "pop a cell, push unvisited neighbours", size=13, mono=True, anchor="start")
    s.text(330, 132, "with distance + 1", size=13, mono=True, anchor="start")
    s.text(330, 170, "Mark visited when you PUSH,", size=13, anchor="start", weight=600)
    s.text(330, 192, "not when you pop, or nodes get", size=13, anchor="start")
    s.text(330, 214, "queued many times.", size=13, anchor="start")
    s.text(24, 280, "Dark cells are walls. Multi-source BFS: put every start in the queue at distance 0.", size=13, cls="mute", anchor="start")
    return s.render()


def implicit_graph():
    s = Svg(720, 250, "Implicit graph: states are nodes, a single legal move is an edge; BFS over states")
    s.text(24, 26, "Open the lock: each state is a 4-digit code, each move turns one wheel", size=15, weight=600, anchor="start")
    pos = {"0000": (100, 125), "1000": (290, 60), "9000": (290, 125), "0100": (290, 190), "1100": (480, 60), "2000": (480, 125)}
    for a, b in [("0000", "1000"), ("0000", "9000"), ("0000", "0100"), ("1000", "1100"), ("1000", "2000")]:
        edge(s, *pos[a], *pos[b], r=30)
    for k, (x, y) in pos.items():
        s.rect(x - 34, y - 18, 68, 36, fill=TEAL if k == "0000" else LIME, r=8)
        s.text(x, y, k, size=14, mono=True, fill="#fff" if k == "0000" else None, weight=600)
    s.text(560, 125, "... 8 neighbours each", size=12.5, cls="mute", anchor="start")
    s.text(24, 232, "Build neighbours on the fly; never build the whole graph up front.", size=13, cls="mute", anchor="start")
    return s.render()


def topo():
    s = Svg(720, 260, "Topological sort: repeatedly take nodes with no incoming edges (Kahn's algorithm)")
    s.text(24, 26, "Course order: an edge a -> b means take a before b", size=15, weight=600, anchor="start")
    g = {"A": (90, 120), "B": (240, 70), "C": (240, 170), "D": (400, 120), "E": (550, 120)}
    for a, b in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]:
        edge(s, *g[a], *g[b], arrow=True)
    indeg = {"A": 0, "B": 1, "C": 1, "D": 2, "E": 1}
    for k, (x, y) in g.items():
        node(s, x, y, k, fill=TEAL if indeg[k] == 0 else LIME)
        s.text(x, y + 34, f"in={indeg[k]}", size=11.5, cls="mute", mono=True)
    s.text(24, 222, "Queue nodes with in-degree 0; pop, append to order, decrement neighbours.", size=13, anchor="start")
    s.text(24, 244, "If order is shorter than n, there is a cycle (no valid order).", size=13, cls="mute", anchor="start")
    return s.render()


def union_find():
    s = Svg(720, 250, "Union find: each set is a tree; find walks to the root, union links two roots")
    s.text(24, 26, "Disjoint sets with path compression and union by size", size=15, weight=600, anchor="start")
    nodes = {1: (120, 70, "1"), 2: (60, 150, "2"), 3: (180, 150, "3"), 4: (420, 70, "4"), 5: (420, 150, "5")}
    for a, b in [(2, 1), (3, 1), (5, 4)]:
        edge(s, nodes[a][0], nodes[a][1], nodes[b][0], nodes[b][1], arrow=True)
    for k, (x, y, lab) in nodes.items():
        node(s, x, y, lab, fill=TEAL if k in (1, 4) else LIME)
    s.path("M 400 76 C 300 30, 220 30, 142 62", color=CORAL, arrow=True, dash="6 4")
    s.text(280, 38, "union(5, 2): link root 4 under root 1", size=12.5, fill=CORAL, weight=600)
    s.text(24, 208, "find(x): while parent[x] != x: x = parent[x]   (compress on the way)", size=13, mono=True, anchor="start")
    s.text(24, 232, "Near O(1) per operation. Use for connectivity that grows edge by edge.", size=13, cls="mute", anchor="start")
    return s.render()


def dijkstra():
    s = Svg(720, 270, "Dijkstra: always expand the closest unfinished node, using a min-heap of distances")
    s.text(24, 26, "Shortest paths with non-negative weights", size=15, weight=600, anchor="start")
    g = {"S": (80, 130), "A": (230, 60), "B": (230, 200), "C": (400, 130), "T": (560, 130)}
    for a, b, w in [("S", "A", 4), ("S", "B", 1), ("B", "A", 2), ("A", "C", 1), ("B", "C", 5), ("C", "T", 3)]:
        edge(s, *g[a], *g[b], arrow=True, label=w)
    dist = {"S": 0, "A": 3, "B": 1, "C": 4, "T": 7}
    for k, (x, y) in g.items():
        node(s, x, y, k, fill=TEAL if k == "S" else LIME)
        s.text(x, y - 32, f"d={dist[k]}", size=12, mono=True, fill=CORAL, weight=600)
    s.text(24, 248, "heap = [(0, S)]; pop smallest; skip if stale; relax each edge (d[u] + w < d[v])", size=13, mono=True, anchor="start")
    return s.render()


def heap():
    s = Svg(720, 280, "Min-heap: the smallest item sits at the root; push and pop are O(log n)")
    nodes = {1: (360, 60, "1"), 2: (220, 130, "3"), 3: (500, 130, "2"),
             4: (150, 200, "7"), 5: (290, 200, "4"), 6: (430, 200, "5"), 7: (570, 200, "9")}
    s.text(24, 26, "Min-heap: parent <= children; stored as an array", size=15, weight=600, anchor="start")
    draw_tree(s, fills={1: TEAL}, nodes=nodes, dy=10)
    s.text(24, 254, "array [1, 3, 2, 7, 4, 5, 9]: children of i are 2i+1 and 2i+2", size=13.5, mono=True, anchor="start")
    s.text(24, 276, "peek O(1), push/pop O(log n), heapify O(n). Python heapq is a min-heap; negate for max.", size=12.5, cls="mute", anchor="start")
    return s.render()


def top_k():
    s = Svg(720, 230, "Top k largest: keep a min-heap of size k; the root is the k-th largest so far")
    s.text(24, 26, "k = 3 largest of a stream", size=15, weight=600, anchor="start")
    array(s, 40, 50, [5, 1, 9, 3, 7, 6, 2], cw=52, fills={0: LIME, 2: LIME, 4: LIME}, idx=False)
    s.rect(440, 46, 240, 50, r=8)
    s.text(560, 71, "heap = [5, 7, 9]", size=15, mono=True, weight=600)
    s.text(24, 136, "push each item; if len(heap) > k: pop the smallest", size=13.5, mono=True, anchor="start")
    s.text(24, 162, "6 arrives: push -> [5, 6, 7, 9], pop 5 -> [6, 7, 9]", size=13.5, mono=True, anchor="start")
    s.text(24, 196, "O(n log k) time, O(k) memory. Beats sorting (n log n) when k is small.", size=13, cls="mute", anchor="start")
    return s.render()


def two_heaps():
    s = Svg(720, 230, "Two heaps for a running median: a max-heap for the lower half, a min-heap for the upper half")
    s.text(24, 26, "Running median", size=15, weight=600, anchor="start")
    s.rect(40, 56, 280, 70, fill=LIME, r=10)
    s.text(180, 76, "low: max-heap", size=13, weight=600)
    s.text(180, 104, "[1, 2, 4]  top 4", size=14, mono=True)
    s.rect(380, 56, 280, 70, fill=AMBER, r=10)
    s.text(520, 76, "high: min-heap", size=13, weight=600)
    s.text(520, 104, "[6, 8]  top 6", size=14, mono=True)
    s.text(24, 160, "Keep sizes equal or low one bigger. Median = top of low, or the average of both tops.", size=13, anchor="start")
    s.text(24, 186, "K-way merge: heap holds the head of each list; pop the smallest, push its successor.", size=13, cls="mute", anchor="start")
    return s.render()


def greedy():
    s = Svg(720, 230, "Greedy: sort, then take the locally best choice that never needs undoing")
    s.text(24, 26, "Max units on a truck (capacity 4 boxes): take the densest boxes first", size=15, weight=600, anchor="start")
    items = [("10/box", 2, TEAL), ("8/box", 1, TEAL), ("5/box", 1, LIME), ("2/box", 3, GREY)]
    x = 40
    for lab, n, col in items:
        for _ in range(n):
            s.rect(x, 56, 52, 52, fill=col, r=6)
            s.text(x + 26, 82, lab.split("/")[0], size=14, mono=True, fill="#fff" if col == TEAL else None)
            x += 58
    bracket(s, 40, 268, 124, "capacity 4: 10+10+8+5 = 33")
    s.text(24, 176, "Proof idea (exchange argument): swapping any chosen item for a skipped one never helps.", size=13, anchor="start")
    s.text(24, 200, "If you can't argue that, it's probably DP.", size=13, cls="mute", anchor="start")
    return s.render()


def intervals():
    s = Svg(720, 250, "Intervals: sort by start, then merge each interval into the last one if they overlap")
    s.text(24, 26, "Merge intervals after sorting by start", size=15, weight=600, anchor="start")
    scale = 34
    rows = [((1, 3), LIME), ((2, 6), LIME), ((8, 10), AMBER), ((9, 12), AMBER), ((15, 18), BLUE)]
    for i, ((a, b), col) in enumerate(rows):
        s.rect(40 + a * scale, 48 + i * 26, (b - a) * scale, 18, fill=col, r=5)
        s.text(40 + a * scale - 6, 57 + i * 26, f"[{a},{b}]", size=11.5, mono=True, anchor="end", cls="mute")
    y = 190
    for (a, b), col in [((1, 6), LIME), ((8, 12), AMBER), ((15, 18), BLUE)]:
        s.rect(40 + a * scale, y, (b - a) * scale, 22, fill=col, r=5)
        s.text(40 + (a + b) / 2 * scale, y + 11, f"[{a},{b}]", size=12, mono=True, weight=600,
               fill="#fff" if col == BLUE else None)
    s.text(24, 236, "if start <= last.end: last.end = max(last.end, end)  else: append", size=13, mono=True, anchor="start")
    return s.render()


def binary_search():
    s = Svg(720, 250, "Binary search: compare with the middle and discard half the range each step")
    s.text(24, 26, "Find 23 in a sorted array", size=15, weight=600, anchor="start")
    vals = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    c = array(s, 40, 60, vals, cw=62, fills={i: GREY for i in range(0, 5)} | {5: TEAL})
    pointer(s, c[5], 104, "found", color=TEAL)
    pointer(s, c[4], 104, "mid 1", color=CORAL)
    s.text(24, 190, "mid = (lo + hi) // 2; if a[mid] < target: lo = mid + 1 else hi = mid", size=13.5, mono=True, anchor="start")
    s.text(24, 216, "Grey half discarded after one comparison. log2(10^9) is about 30 steps.", size=13, cls="mute", anchor="start")
    return s.render()


def binary_search_answer():
    s = Svg(720, 240, "Binary search on the answer: the feasibility check flips from false to true exactly once")
    s.text(24, 26, "Koko eating bananas: smallest speed k that finishes in h hours", size=15, weight=600, anchor="start")
    vals = ["1", "2", "3", "4", "5", "6", "7", "8"]
    fills = {i: CORAL for i in range(3)} | {i: LIME for i in range(3, 8)}
    fills[3] = TEAL
    c = array(s, 40, 60, vals, cw=62, fills=fills)
    s.text(c[1], 122, "too slow", size=13, fill=CORAL, weight=600)
    s.text(c[5], 122, "feasible", size=13, fill="#0b8a73", weight=600)
    pointer(s, c[3], 130, "answer", color=TEAL)
    s.text(24, 200, "Search the space of answers, not the input. Need a monotonic check(k).", size=13.5, anchor="start")
    s.text(24, 224, "Time: O(log(range) x cost of check).", size=13, cls="mute", anchor="start")
    return s.render()


def backtracking():
    s = Svg(720, 300, "Backtracking: build a candidate one choice at a time, undo the choice, try the next")
    s.text(24, 26, "Subsets of [1, 2, 3]: include or skip each element", size=15, weight=600, anchor="start")
    nodes = {0: (360, 64, "[]"), 1: (200, 134, "[1]"), 2: (520, 134, "[]"),
             3: (120, 204, "[1,2]"), 4: (280, 204, "[1]"), 5: (440, 204, "[2]"), 6: (600, 204, "[]")}
    for a, b, lab in [(0, 1, "+1"), (0, 2, "skip"), (1, 3, "+2"), (1, 4, "skip"), (2, 5, "+2"), (2, 6, "skip")]:
        edge(s, nodes[a][0], nodes[a][1], nodes[b][0], nodes[b][1], r=22, label=lab)
    for k, (x, y, lab) in nodes.items():
        s.rect(x - 30, y - 17, 60, 34, fill=LIME if k in (0, 1, 3) else None, r=8)
        s.text(x, y, lab, size=13, mono=True, weight=600)
    s.text(24, 254, "choose -> recurse -> un-choose (path.append(x); dfs(); path.pop())", size=13.5, mono=True, anchor="start")
    s.text(24, 278, "Prune early: stop a branch as soon as it can't lead to a valid answer.", size=13, cls="mute", anchor="start")
    return s.render()


def constrained_bt():
    s = Svg(720, 260, "Constrained backtracking on a grid: mark the cell, explore 4 directions, unmark on return")
    s.text(24, 26, "Word search for \"SEE\"", size=15, weight=600, anchor="start")
    grid = [list("ABCE"), list("SFCS"), list("ADEE")]
    path = {(1, 3), (2, 3), (2, 2)}
    for r, row in enumerate(grid):
        for c, ch in enumerate(row):
            x, y = 40 + c * 54, 46 + r * 54
            s.rect(x, y, 50, 50, fill=TEAL if (r, c) in path else None, r=6)
            s.text(x + 25, y + 25, ch, size=17, mono=True, weight=600, fill="#fff" if (r, c) in path else None)
    s.text(300, 70, "1. cell matches word[i]? else return", size=13, anchor="start", mono=True)
    s.text(300, 96, "2. mark visited (board[r][c] = '#')", size=13, anchor="start", mono=True)
    s.text(300, 122, "3. try up, down, left, right with i + 1", size=13, anchor="start", mono=True)
    s.text(300, 148, "4. restore the cell before returning", size=13, anchor="start", mono=True)
    s.text(24, 236, "Same shape: N-Queens, Sudoku, combination sums with a remaining-target cut-off.", size=13, cls="mute", anchor="start")
    return s.render()


def dp_1d():
    s = Svg(720, 250, "One-dimensional DP: each answer is built from a few earlier answers")
    s.text(24, 26, "Climbing stairs: dp[i] = dp[i-1] + dp[i-2]", size=15, weight=600, anchor="start", mono=True)
    vals = [1, 1, 2, 3, 5, 8, 13]
    c = array(s, 40, 64, vals, cw=62, fills={3: LIME, 4: LIME, 5: TEAL})
    s.path(f"M{c[3]} 60 C {c[3]} 30, {c[5] - 10} 30, {c[5] - 6} 58", color=CORAL, arrow=True)
    s.path(f"M{c[4]} 60 C {c[4]} 42, {c[5] - 4} 42, {c[5]} 58", color=CORAL, arrow=True)
    s.text(24, 160, "1. State: what does dp[i] mean?   2. Recurrence   3. Base cases", size=13.5, anchor="start")
    s.text(24, 186, "4. Order: fill so dependencies are ready   5. Answer: which cell?", size=13.5, anchor="start")
    s.text(24, 220, "Top-down = recursion + memo. Bottom-up = loop over a table. Same complexity.", size=13, cls="mute", anchor="start")
    return s.render()


def dp_states():
    s = Svg(720, 250, "Multi-dimensional DP: add a state variable such as holding or not holding a stock")
    s.text(24, 26, "Stock with fee: two states per day", size=15, weight=600, anchor="start")
    s.rect(40, 54, 300, 60, fill=LIME, r=10)
    s.text(190, 74, "free[i] = max(free[i-1],", size=13.5, mono=True)
    s.text(190, 96, "hold[i-1] + p[i] - fee)", size=13.5, mono=True)
    s.rect(380, 54, 300, 60, fill=AMBER, r=10)
    s.text(530, 74, "hold[i] = max(hold[i-1],", size=13.5, mono=True)
    s.text(530, 96, "free[i-1] - p[i])", size=13.5, mono=True)
    s.path("M 340 100 C 360 130, 360 130, 380 100", color=CORAL, arrow=True)
    s.path("M 380 68 C 360 40, 360 40, 340 68", color=CORAL, arrow=True)
    s.text(24, 160, "dp(i, state): index plus whatever else the future depends on", size=13.5, anchor="start")
    s.text(24, 184, "(holding, cooldown, transactions left, remaining capacity, last choice...).", size=13.5, anchor="start")
    s.text(24, 216, "Cost = number of states x work per state.", size=13, cls="mute", anchor="start")
    return s.render()


def dp_grid():
    s = Svg(720, 280, "Grid DP: each cell combines the cell above and the cell to the left")
    s.text(24, 26, "Unique paths: dp[r][c] = dp[r-1][c] + dp[r][c-1]", size=15, weight=600, anchor="start", mono=True)
    g = [[1, 1, 1, 1, 1], [1, 2, 3, 4, 5], [1, 3, 6, 10, 15]]
    for r, row in enumerate(g):
        for c, v in enumerate(row):
            x, y = 40 + c * 60, 50 + r * 56
            fill = TEAL if (r, c) == (2, 3) else (LIME if (r, c) in ((1, 3), (2, 2)) else None)
            s.rect(x, y, 54, 50, fill=fill, r=6)
            s.text(x + 27, y + 25, v, size=15, mono=True, fill="#fff" if fill == TEAL else None)
    s.text(370, 80, "6 + 4 = 10", size=15, mono=True, weight=600, anchor="start")
    s.text(370, 110, "first row and column are 1", size=13, cls="mute", anchor="start")
    s.text(370, 134, "obstacle cell = 0", size=13, cls="mute", anchor="start")
    s.text(24, 236, "Only the previous row is needed: memory O(cols) instead of O(rows x cols).", size=13, anchor="start")
    s.text(24, 260, "Two strings (LCS, edit distance) use the same table: dp[i][j] over prefixes.", size=13, cls="mute", anchor="start")
    return s.render()


def difference_array():
    s = Svg(720, 250, "Difference array: add v at the start and subtract v after the end, then prefix-sum once")
    s.text(24, 26, "Add 5 to range [1, 3] and 2 to range [2, 4]", size=15, weight=600, anchor="start")
    s.text(30, 76, "diff", size=13, cls="mute", anchor="start")
    array(s, 90, 56, [0, 5, 2, 0, -5, -2], cw=60, fills={1: LIME, 4: CORAL, 2: AMBER, 5: CORAL})
    s.text(30, 156, "prefix", size=13, cls="mute", anchor="start")
    array(s, 90, 136, [0, 5, 7, 7, 2, 0], cw=60, fills={1: LIME, 2: AMBER, 3: AMBER, 4: AMBER})
    s.text(24, 220, "Each update is O(1); one O(n) pass at the end gives final values.", size=13, anchor="start")
    s.text(24, 242, "Car pooling, flight bookings, shifting letters.", size=13, cls="mute", anchor="start")
    return s.render()


def trie():
    s = Svg(720, 280, "Trie: a tree of characters; words sharing a prefix share a path")
    s.text(24, 26, "Words: car, cat, cart, dog", size=15, weight=600, anchor="start")
    nodes = {0: (300, 56, ""), 1: (200, 116, "c"), 2: (420, 116, "d"), 3: (200, 176, "a"),
             4: (420, 176, "o"), 5: (130, 236, "r"), 6: (270, 236, "t"), 7: (420, 236, "g")}
    for a, b in [(0, 1), (0, 2), (1, 3), (2, 4), (3, 5), (3, 6), (4, 7)]:
        edge(s, nodes[a][0], nodes[a][1], nodes[b][0], nodes[b][1])
    for k, (x, y, lab) in nodes.items():
        node(s, x, y, lab or "root", fill=TEAL if k in (5, 6, 7) else (LIME if k in (1, 3) else None), size=12 if k == 0 else 14)
    s.text(60, 268, "+ \"t\" child under r for cart", size=11.5, cls="mute", anchor="start")
    s.text(500, 110, "insert / search: O(length of word)", size=13, anchor="start")
    s.text(500, 136, "teal = end-of-word flag", size=13, cls="mute", anchor="start")
    s.text(500, 162, "prefix queries are cheap", size=13, cls="mute", anchor="start")
    return s.render()


def bits():
    s = Svg(720, 250, "Bit manipulation: XOR cancels pairs; n & (n - 1) clears the lowest set bit")
    s.text(24, 26, "Common tricks", size=15, weight=600, anchor="start")
    s.text(30, 70, "n", size=14, mono=True, anchor="start")
    array(s, 90, 50, list("01101100"), cw=40, idx=False, fills={5: CORAL})
    s.text(30, 120, "n-1", size=14, mono=True, anchor="start")
    array(s, 90, 100, list("01101011"), cw=40, idx=False, fills={5: AMBER, 6: AMBER, 7: AMBER})
    s.text(30, 170, "n&(n-1)", size=14, mono=True, anchor="start")
    array(s, 90, 150, list("01101000"), cw=40, idx=False, fills={5: LIME})
    s.text(440, 70, "x ^ x = 0, x ^ 0 = x", size=13.5, mono=True, anchor="start")
    s.text(440, 96, "x & 1: is x odd?", size=13.5, mono=True, anchor="start")
    s.text(440, 122, "1 << k: bit k set", size=13.5, mono=True, anchor="start")
    s.text(440, 148, "x & -x: lowest set bit", size=13.5, mono=True, anchor="start")
    s.text(24, 228, "A bitmask over n <= 20 items enumerates every subset as an integer 0 .. 2^n - 1.", size=13, cls="mute", anchor="start")
    return s.render()


def modular():
    s = Svg(720, 220, "Modular arithmetic: reduce after every add and multiply to keep numbers small")
    s.text(24, 26, "MOD = 10^9 + 7", size=15, weight=600, anchor="start", mono=True)
    s.text(24, 66, "(a + b) % m = ((a % m) + (b % m)) % m", size=14, mono=True, anchor="start")
    s.text(24, 94, "(a * b) % m = ((a % m) * (b % m)) % m", size=14, mono=True, anchor="start")
    s.text(24, 122, "(a - b) % m = ((a - b) % m + m) % m", size=14, mono=True, anchor="start")
    s.text(24, 150, "pow(base, exp, m): fast exponentiation, O(log exp)", size=14, mono=True, anchor="start")
    s.text(24, 192, "Division needs a modular inverse: pow(b, m - 2, m) when m is prime.", size=13, cls="mute", anchor="start")
    return s.render()


VISUALS = {name: fn for name, fn in globals().items()
           if callable(fn) and not name.startswith("_") and name not in (
               "Svg", "array", "pointer", "bracket", "node", "edge", "legend",
               "linked_list", "draw_tree")}
