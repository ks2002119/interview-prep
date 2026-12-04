"""Build the DSA patterns guide: SVG visuals, markdown pages, and the static site.

Run from anywhere:  python3 dsa/tools/build_dsa.py
Writes:
  dsa/visuals/*.svg
  dsa/NN-<id>.md, dsa/guides/*.md, dsa/README.md
  dsa/site/  (index.html, nav.json, search.json, pages/, visuals/)
"""
import json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import markdown  # noqa: E402
from patterns import GROUPS, P  # noqa: E402
from visuals import VISUALS  # noqa: E402

DSA = os.path.dirname(HERE)
ROOT = os.path.dirname(DSA)
SITE = os.path.join(DSA, "site")
SRC_INDEX = os.path.join(ROOT, "site", "index.html")

SOURCE = {"L": "Course lesson", "B": "Course bonus", "X": "Extra practice"}
SLUG_EXCEPTIONS = {"Pow(x, n)": "powx-n", "Insert Delete GetRandom O(1)": "insert-delete-getrandom-o1"}
COURSE = "https://leetcode.com/explore/featured/card/leetcodes-interview-crash-course-data-structures-and-algorithms/"


def slug(title):
    if title in SLUG_EXCEPTIONS:
        return SLUG_EXCEPTIONS[title]
    s = title.lower().replace("'", "")
    s = re.sub(r"[^a-z0-9]+", "-", s)
    return s.strip("-")


def link(n, t):
    return f"[{t}](https://leetcode.com/problems/{slug(t)}/)"


ORDER = [pid for _, ids in GROUPS for pid in ids]
NUM = {pid: i + 1 for i, pid in enumerate(ORDER)}
FILE = {pid: f"{NUM[pid]:02d}-{pid}.md" for pid in ORDER}
GROUP_OF = {pid: g for g, ids in GROUPS for pid in ids}


def page_md(pid):
    p = P[pid]
    out = [f"# {NUM[pid]}. {p['title']}", "", f"*{GROUP_OF[pid]}*", "", f"**In one line:** {p['summary']}", "",
           f"![{p['title']} diagram](visuals/{p['visual']}.svg)", "", "## Spot it when", ""]
    out += [f"- {s}" for s in p["spot"]]
    out += ["", "## How it works", ""]
    out += [f"{i}. {s}" for i, s in enumerate(p["steps"], 1)]
    out += ["", "## Template (Python)", "", "```python", p["template"], "```", "",
            f"**Cost:** {p['complexity']}", "", "## Traps", ""]
    out += [f"- {t}" for t in p["traps"]]
    probs = sorted(p["problems"], key=lambda r: "LBX".index(r[2]))
    counts = {k: sum(1 for r in probs if r[2] == k) for k in "LBX"}
    out += ["", f"## Problems ({len(probs)})", "",
            f"{counts['L']} taught in the course, {counts['B']} from the course's bonus list, "
            f"{counts['X']} extra practice. Work them top to bottom.", "",
            "| # | Problem | Source |", "|---:|---|---|"]
    out += [f"| {n} | {link(n, t)} | {SOURCE[s]} |" for n, t, s in probs]
    i = ORDER.index(pid)
    nav = []
    if i > 0:
        nav.append(f"Previous: [{P[ORDER[i-1]]['title']}]({FILE[ORDER[i-1]]})")
    if i + 1 < len(ORDER):
        nav.append(f"Next: [{P[ORDER[i+1]]['title']}]({FILE[ORDER[i+1]]})")
    out += ["", " · ".join(nav), ""]
    return "\n".join(out)


def picker_md():
    rows = [
        ("Sorted array, find a pair / triple", "two-pointers"),
        ("Longest / shortest contiguous piece under a rule", "sliding-window"),
        ("Many range sums, or subarray sums with negatives", "prefix-sum"),
        ("Count subarrays with sum (or balance) k", "hash-counting"),
        ("\"Have I seen it?\", complements, duplicates", "hash-existence"),
        ("Group items that are \"the same\"", "hash-grouping"),
        ("Middle, cycle, k-th from end of a list", "fast-slow-pointers"),
        ("Reverse all or part of a list", "list-reversal"),
        ("Matching brackets, undo, nested decode", "stack"),
        ("Next greater / smaller, spans, window max", "monotonic"),
        ("Answer for a node depends on its children", "tree-dfs"),
        ("Anything per level of a tree", "tree-bfs"),
        ("Input is a BST", "bst"),
        ("Components, islands, reachability", "graph-dfs"),
        ("Fewest steps, equal edge costs", "graph-bfs"),
        ("Fewest moves between states (words, locks)", "implicit-graphs"),
        ("Prerequisites, ordering, cycle in a directed graph", "topological-sort"),
        ("Connectivity growing edge by edge, redundant edge", "union-find"),
        ("Shortest path with different weights", "dijkstra"),
        ("Repeatedly take the max / min and put it back", "heap-basics"),
        ("k largest / smallest / most frequent", "top-k"),
        ("Running median, merge k sorted lists", "two-heaps-kway"),
        ("Obvious best local choice after sorting", "greedy"),
        ("Overlapping ranges, meeting rooms", "intervals"),
        ("Sorted data, O(log n) required", "binary-search-arrays"),
        ("\"Minimum maximum\", smallest speed / capacity that works", "binary-search-answer"),
        ("Return ALL subsets / permutations / combinations", "backtracking-generation"),
        ("Board puzzles, sums to target with limits", "backtracking-constrained"),
        ("Count ways / min cost to reach i, greedy fails", "dp-1d"),
        ("Future depends on more than the index (holding, turns)", "dp-multi-state"),
        ("Grid paths, two strings, palindromes", "dp-grid-strings"),
        ("Many range add updates, read at the end", "difference-array"),
        ("Prefix queries over many words", "trie"),
        ("Appears twice except one, subsets as masks", "bit-manipulation"),
        ("Answer modulo 10^9 + 7", "modular-arithmetic"),
    ]
    out = ["# Pattern picker", "", "Read the problem, find the signal, open the pattern.", "",
           "| If you see | Try |", "|---|---|"]
    out += [f"| {s} | [{P[p]['title']}](../{FILE[p]}) |" for s, p in rows]
    out += ["", "## When stuck", "",
            "1. Brute force first, out loud. Name its cost.",
            "2. Ask what work it repeats. A map, prefix or memo usually removes it.",
            "3. Check the constraints table for the target complexity.",
            "4. Sorting is allowed unless the original order matters.",
            ""]
    return "\n".join(out)


def complexity_md():
    return "\n".join([
        "# Big-O and constraints", "",
        "The input size usually tells you the intended complexity (about 10^8 simple operations per second).", "",
        "| n up to | Target | Usually means |", "|---|---|---|",
        "| 10 to 12 | O(n!) | Permutations, brute force |",
        "| 20 to 25 | O(2^n) | Subsets, bitmask DP, backtracking |",
        "| 100 to 500 | O(n^3) | Triple loop, interval DP, Floyd-Warshall |",
        "| 1,000 to 5,000 | O(n^2) | Pairwise DP, nested loops |",
        "| 10^5 to 10^6 | O(n log n) or O(n) | Sort, heap, binary search, two pointers, window, hashing |",
        "| 10^9 and beyond | O(log n) or O(1) | Binary search on the answer, math |",
        "",
        "## Data structure costs", "",
        "| Structure | Access | Search | Insert | Delete | Notes |", "|---|---|---|---|---|---|",
        "| Array / list | O(1) | O(n) | O(n), append O(1) | O(n), pop end O(1) | Slicing copies |",
        "| Hash map / set | n/a | O(1) avg | O(1) avg | O(1) avg | No order |",
        "| Linked list | O(n) | O(n) | O(1) at a node | O(1) at a node | Needs the node |",
        "| Stack / deque | O(1) ends | O(n) | O(1) ends | O(1) ends | `collections.deque` |",
        "| Heap | O(1) top | O(n) | O(log n) | O(log n) top | `heapq` is a min-heap |",
        "| Balanced BST | O(log n) | O(log n) | O(log n) | O(log n) | `sortedcontainers` outside interviews |",
        "| Trie | n/a | O(L) | O(L) | O(L) | L = word length |",
        "",
        "## Algorithm costs", "",
        "| Algorithm | Time | Space |", "|---|---|---|",
        "| Sorting | O(n log n) | O(n) (Timsort) |",
        "| Binary search | O(log n) | O(1) |",
        "| BFS / DFS | O(V + E) | O(V) |",
        "| Dijkstra (heap) | O((V + E) log V) | O(V) |",
        "| Topological sort | O(V + E) | O(V) |",
        "| Union find | about O(1) per op | O(n) |",
        "| Subsets / permutations | O(n 2^n) / O(n n!) | O(n) recursion |",
        "",
        "## Say it out loud", "",
        "1. Time, then space, then which input made it worst.",
        "2. Count the output when it dominates (all subsets is 2^n no matter what).",
        "3. Recursion depth is space too.",
        "",
    ])


def course_md():
    chapters = [
        ("Arrays and strings", ["two-pointers", "sliding-window", "prefix-sum", "subarrays-and-strings"]),
        ("Hashing", ["hash-existence", "hash-counting", "hash-grouping"]),
        ("Linked lists", ["fast-slow-pointers", "list-reversal", "list-manipulation"]),
        ("Stacks and queues", ["stack", "queue-deque", "monotonic"]),
        ("Trees and graphs", ["tree-dfs", "tree-bfs", "bst", "graph-dfs", "graph-bfs", "implicit-graphs"]),
        ("Heaps", ["heap-basics", "top-k"]),
        ("Greedy", ["greedy"]),
        ("Binary search", ["binary-search-arrays", "binary-search-answer"]),
        ("Backtracking", ["backtracking-generation", "backtracking-constrained"]),
        ("Dynamic programming", ["dp-1d", "dp-multi-state", "dp-grid-strings"]),
        ("Bonus", ["difference-array", "trie", "bit-manipulation", "intervals", "modular-arithmetic", "dijkstra"]),
    ]
    out = ["# Course map", "",
           f"How this guide lines up with the [LeetCode Interview Crash Course: Data Structures and Algorithms]({COURSE}). "
           "The course needs a LeetCode login and some lessons are premium. Explanations here are my own notes; "
           "the course is the place for the full lessons.", "",
           "Patterns not in the course (topological sort, union find, two heaps and k-way merge) are marked *added*.", ""]
    covered = set()
    for ch, ids in chapters:
        out += [f"## {ch}", "", "| Pattern | Lesson problems |", "|---|---|"]
        for pid in ids:
            covered.add(pid)
            les = [link(n, t) for n, t, s in P[pid]["problems"] if s == "L"]
            out.append(f"| [{P[pid]['title']}](../{FILE[pid]}) | {', '.join(les) or 'article only'} |")
        out.append("")
    added = [pid for pid in ORDER if pid not in covered]
    out += ["## Added in this guide", ""] + [f"- [{P[p]['title']}](../{FILE[p]}) *added*" for p in added] + [""]
    return "\n".join(out)


def plan_md():
    core = [
        ("two-pointers", [167, 15, 11]), ("sliding-window", [3, 424, 76]), ("prefix-sum", [560, 238]),
        ("hash-grouping", [49, 146]), ("hash-existence", [1, 128]), ("fast-slow-pointers", [141, 19]),
        ("list-reversal", [206, 92]), ("list-manipulation", [21, 23]), ("stack", [20, 394]),
        ("monotonic", [739, 84]), ("tree-dfs", [104, 236, 124]), ("tree-bfs", [102, 199]), ("bst", [98, 230]),
        ("graph-dfs", [200, 133]), ("graph-bfs", [994, 1091]), ("implicit-graphs", [127]),
        ("topological-sort", [207, 210]), ("union-find", [684]), ("dijkstra", [743]),
        ("top-k", [215, 347]), ("two-heaps-kway", [295]), ("intervals", [56, 435]), ("greedy", [55, 134]),
        ("binary-search-arrays", [33, 153]), ("binary-search-answer", [875, 410]),
        ("backtracking-generation", [78, 46]), ("backtracking-constrained", [39, 79]),
        ("dp-1d", [70, 198, 322, 300, 139]), ("dp-multi-state", [309, 416]), ("dp-grid-strings", [62, 1143, 72]),
        ("trie", [208, 212]),
    ]
    titles = {n: t for p in P.values() for n, t, _ in p["problems"]}
    out = ["# Study plan", "",
           "## Order", "",
           "1. Arrays, hashing, linked lists, stacks: the shapes every other pattern reuses.",
           "2. Trees, then graphs: DFS and BFS are the same idea on different inputs.",
           "3. Heaps, greedy, intervals, binary search: sort-then-sweep and search-the-answer.",
           "4. Backtracking, then DP: DP is backtracking with a memo.",
           "5. Bonus techniques last: tries, bits, difference arrays, modular math.",
           "",
           "## Per problem", "",
           "1. 5 minutes: name the pattern from the picker. Say brute force and its cost.",
           "2. 20 minutes: code from the template. Stop at 25 and read a solution if stuck.",
           "3. Same day: redo it from a blank file without looking.",
           "4. One week later: redo the ones you needed help on.",
           "",
           f"## Core list ({sum(len(v) for _, v in core)} problems)", "",
           "If time is short, do these. One or more per pattern, chosen because they come up a lot.", "",
           "| Pattern | Problems |", "|---|---|"]
    for pid, nums in core:
        out.append(f"| [{P[pid]['title']}](../{FILE[pid]}) | {', '.join(f'{n}. ' + link(n, titles[n]) for n in nums)} |")
    out.append("")
    return "\n".join(out)


def all_problems_md():
    by_num = {}
    for pid in ORDER:
        for n, t, s in P[pid]["problems"]:
            e = by_num.setdefault(n, {"t": t, "pats": [], "src": set()})
            e["pats"].append(pid)
            e["src"].add(s)
    out = [f"# All problems ({len(by_num)})", "",
           f"Every problem in the guide, by number, with the patterns that use it. "
           f"{sum(1 for e in by_num.values() if e['src'] & {'L', 'B'})} come from the course.", "",
           "| # | Problem | Patterns | Source |", "|---:|---|---|---|"]
    for n in sorted(by_num):
        e = by_num[n]
        src = "Course lesson" if "L" in e["src"] else "Course bonus" if "B" in e["src"] else "Extra"
        pats = ", ".join(f"[{P[p]['title']}]({FILE[p]})" for p in e["pats"])
        out.append(f"| {n} | {link(n, e['t'])} | {pats} | {src} |")
    out.append("")
    return "\n".join(out), len(by_num)


GUIDES = [
    ("pattern-picker", "pattern-picker.md", "Pattern picker", "Signal in the problem, pattern to try", picker_md),
    ("complexity", "complexity.md", "Big-O and constraints", "Input size to target complexity, costs table", complexity_md),
    ("study-plan", "study-plan.md", "Study plan", "Order, routine, and a short core list", plan_md),
    ("course-map", "course-map.md", "Course map", "How the guide lines up with the LeetCode course", course_md),
]


def readme_md(n_unique):
    out = ["# DSA patterns", "",
           f"{len(ORDER)} coding interview patterns, each with a diagram, a Python template, traps, and a problem list "
           f"({n_unique} unique LeetCode problems). Built from the structure of the "
           f"[LeetCode Interview Crash Course: DSA]({COURSE}), plus extra practice from common interview lists.", "",
           "## Guides", ""]
    out += [f"- [{t}](guides/{f}): {d}" for _, f, t, d, _ in GUIDES]
    out += ["- [All problems](all-problems.md): every problem by number", ""]
    for g, ids in GROUPS:
        out += [f"## {g}", ""] + [f"- [{P[p]['title']}]({FILE[p]}): {len(P[p]['problems'])} problems" for p in ids] + [""]
    out += ["Source tags: **Course lesson** = taught in the course, **Course bonus** = the course's bonus list, "
            "**Extra practice** = added from common interview lists.", ""]
    return "\n".join(out)


# ---------------- site ----------------

def adapt_index(html, n_unique):
    reps = [
        ("<title>System Design Prep</title>", "<title>DSA Patterns Prep</title>"),
        ('<a class="brand" href="#home">System Design Prep</a>', '<a class="brand" href="#home">DSA Patterns Prep</a>'),
        ('placeholder="Search all pages, e.g. fencing, quorum"', 'placeholder="Search, e.g. sliding window, 76, heap"'),
        ('["Clock","Numbers","Design","Deep dive","Trade-offs","Failure"]', '["Arrays","Hashing","Trees","Graphs","Search","DP"]'),
        ('aria-label="Study route: clock, numbers, design, deep dive, trade-offs, failure modes"',
         'aria-label="Study route: arrays, hashing, trees, graphs, binary search, dynamic programming"'),
        ('<h4>Concepts</h4><a href="#concepts" data-id="concepts">All 50 concepts (index)</a>',
         f'<h4>Index</h4><a href="#all-problems" data-id="all-problems">All {n_unique} problems</a>'),
        ("<h1>Staff system design, one route through it</h1><p>Guides for the last hour, 17 classic problems, and 50 concepts with references. Search from the bar at the top.</p>",
         f"<h1>Coding patterns, one route through them</h1><p>{len(ORDER)} patterns, each with a diagram, a template and {n_unique} problems in all. Search by name or problem number.</p>"),
        (">Concepts</h2>", ">Patterns</h2>"),
        ("Personal study notes. Reference links point to original papers, official docs and engineering blogs.",
         "Personal study notes, structured after the LeetCode Interview Crash Course (DSA). Problem links go to leetcode.com."),
        ("document.title = 'System Design Prep';", "document.title = 'DSA Patterns Prep';"),
        ("'concepts', ...nav.groups", "'all-problems', ...nav.groups"),
        ("titleOf['concepts'] = 'Concepts index';", "titleOf['all-problems'] = 'All problems';"),
        ("</style>", ".doc img{max-width:100%;height:auto;display:block;margin:18px 0}\n</style>"),
    ]
    for a, b in reps:
        if a not in html:
            raise SystemExit(f"index.html marker not found: {a[:60]}")
        html = html.replace(a, b, 1)
    return html


def main():
    vdir = os.path.join(DSA, "visuals")
    os.makedirs(vdir, exist_ok=True)
    for name, fn in VISUALS.items():
        open(os.path.join(vdir, f"{name}.svg"), "w").write(fn())

    os.makedirs(os.path.join(DSA, "guides"), exist_ok=True)
    md_files = {}
    for pid in ORDER:
        md_files[pid] = page_md(pid)
        open(os.path.join(DSA, FILE[pid]), "w").write(md_files[pid])
    for gid, f, _, _, fn in GUIDES:
        md_files[gid] = fn()
        open(os.path.join(DSA, "guides", f), "w").write(md_files[gid])
    allp, n_unique = all_problems_md()
    md_files["all-problems"] = allp
    open(os.path.join(DSA, "all-problems.md"), "w").write(allp)
    open(os.path.join(DSA, "README.md"), "w").write(readme_md(n_unique))

    # site
    if os.path.isdir(SITE):
        shutil.rmtree(SITE)
    os.makedirs(os.path.join(SITE, "pages"))
    shutil.copytree(vdir, os.path.join(SITE, "visuals"))
    fname_to_id = {FILE[p]: p for p in ORDER}
    fname_to_id.update({f: g for g, f, *_ in GUIDES})
    fname_to_id["all-problems.md"] = "all-problems"
    mdc = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists"])

    def convert(text):
        mdc.reset()
        out = mdc.convert(text)

        def fix(m):
            href = m.group(1)
            if re.match(r"https?://", href):
                return f'href="{href}" target="_blank" rel="noopener"'
            base = href.split("#")[0].split("/")[-1]
            return f'href="#{fname_to_id[base]}"' if base in fname_to_id else m.group(0)
        out = re.sub(r'href="([^"]+)"', fix, out)
        out = out.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
        out = re.sub(r"<p>(Previous|Next): .*?</p>\s*$", "", out)   # the site has its own pager
        return out

    nav = {"guides": [{"id": g, "t": t, "d": d} for g, _, t, d, _ in GUIDES], "groups": []}
    search = []
    for pid, text in md_files.items():
        open(os.path.join(SITE, "pages", f"{pid}.html"), "w").write(convert(text))
        title = P[pid]["title"] if pid in P else next((t for g, _, t, _, _ in GUIDES if g == pid), "All problems")
        search.append({"id": pid, "t": title, "x": re.sub(r"[#*`|>_\[\]()-]+", " ", re.sub(r"\(https?://[^)]*\)|\([^)]*\.md\)", " ", text)).lower()[:12000]})
    for g, ids in GROUPS:
        nav["groups"].append({"t": g, "items": [{"id": p, "t": P[p]["title"]} for p in ids]})
    json.dump(nav, open(os.path.join(SITE, "nav.json"), "w"))
    json.dump(search, open(os.path.join(SITE, "search.json"), "w"))
    open(os.path.join(SITE, "index.html"), "w").write(adapt_index(open(SRC_INDEX).read(), n_unique))
    print(f"patterns={len(ORDER)} visuals={len(VISUALS)} unique_problems={n_unique} pages={len(md_files)}")


if __name__ == "__main__":
    main()
