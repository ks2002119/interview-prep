"""Draws the diagrams for the daily lessons. Run: python3 source/daily/tools/make_visuals.py"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "visuals"
LIME, CORAL = "#e6f5c8", "#ff6f59"
STYLE = """<style>
.bg{fill:#f4f8f5}.ink{fill:#14201c}.mute{fill:#55645e}.cell{fill:#fff;stroke:#9fb1a8}
.t{font-family:Inter,system-ui,sans-serif}.mono{font-family:'JetBrains Mono',ui-monospace,monospace}
@media (prefers-color-scheme: dark){.bg{fill:#15211c}.ink{fill:#e7efe9}.mute{fill:#9fb1a8}
.cell{fill:#0f1714;stroke:#3a4d45}}
</style>"""


def text(x, y, s, cls="ink t", size=14, weight=400, anchor="start", style=""):
    st = f' style="{style}"' if style else ""
    return (f'<text x="{x}" y="{y}" class="{cls}"{st} font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" dominant-baseline="middle">{s}</text>')


def cell(x, y, w, h, s, fill=None, stroke=None, size=15):
    st = ""
    if fill:
        st += f"fill:{fill};"
    if stroke:
        st += f"stroke:{stroke};stroke-width:2;"
    rect = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" class="cell"' + (f' style="{st}"' if st else "") + "/>"
    tstyle = "fill:#14201c" if fill else ""
    return rect + text(x + w / 2, y + h / 2, s, "ink mono", size, 400, "middle", tstyle)


def svg(name, w, h, label, body):
    doc = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
           f'role="img" aria-label="{label}">{STYLE}<rect width="{w}" height="{h}" rx="12" class="bg"/>'
           + "".join(body) + "</svg>\n")
    (OUT / name).write_text(doc)


def bloom():
    b = [text(24, 26, "Bloom filter: add sets 3 bits, check reads 3 bits", size=15, weight=600)]
    on = {2, 4, 7, 11, 13}
    for i in range(16):
        x = 24 + i * 42
        b.append(cell(x, 50, 38, 38, "1" if i in on else "0", LIME if i in on else None, CORAL if i == 5 else None))
        b.append(text(x + 19, 100, str(i), "mute mono", 11, anchor="middle"))
    rows = [("add cat", "sets bits 2, 7, 11", ""),
            ("add fox", "sets bits 4, 7, 13", ""),
            ("check dog", "reads bits 2, 5, 13", "bit 5 is 0: definitely not added"),
            ("check owl", "reads bits 4, 11, 13", "all 1: probably yes. Wrong, owl was never added")]
    for n, (a, c, d) in enumerate(rows):
        y = 134 + n * 28
        b.append(text(24, y, a, "ink mono", 14))
        b.append(text(130, y, c, "mute mono", 13))
        b.append(text(330, y, d, "ink t", 13))
    svg("bloom_filter.svg", 720, 240, "Bloom filter with 16 bits. Two words are added and two are checked.", b)


def count_min():
    b = [text(24, 26, "Count-min sketch: one counter per row goes up, the estimate is the smallest", size=15, weight=600)]
    grid = [[2, 0, 7, 1, 0, 4, 0, 3], [0, 5, 1, 0, 3, 0, 6, 2], [4, 0, 0, 6, 1, 3, 0, 1]]
    hit = [2, 4, 5]
    for r in range(3):
        y = 52 + r * 46
        b.append(text(24, y + 20, f"hash {r + 1}", "mute mono", 13))
        for c in range(8):
            x = 110 + c * 56
            is_hit = hit[r] == c
            b.append(cell(x, y, 52, 40, str(grid[r][c]), LIME if is_hit else None))
    b.append(text(24, 206, "Word x lands on the green cells: 7, 3 and 3.", size=13))
    b.append(text(24, 230, "Estimate = smallest = 3. True count is 3.", size=13, weight=600))
    b.append(text(24, 254, "The 7 is too high because other words share that counter. It can be too high, never too low.", "mute t", 13))
    svg("count_min_sketch.svg", 720, 280, "Count-min sketch with 3 rows of 8 counters. The estimate for a word is the smallest of its three counters.", b)


def sparse():
    b = [text(24, 26, "Sparse matrix: keep only the filled cells (compressed sparse row)", size=15, weight=600)]
    m = {(0, 1): 5, (0, 4): 8, (2, 0): 3, (3, 2): 6, (3, 5): 2}
    b.append(text(24, 52, "Dense: 24 cells stored", "mute t", 13))
    for r in range(4):
        b.append(text(24, 86 + r * 38, f"row {r}", "mute mono", 12))
        for c in range(6):
            v = m.get((r, c))
            b.append(cell(84 + c * 38, 68 + r * 38, 34, 34, str(v) if v else "", LIME if v else None, size=14))
    for c in range(6):
        b.append(text(101 + c * 38, 232, str(c), "mute mono", 11, anchor="middle"))
    b.append(text(380, 52, "Compressed: 5 values, 5 columns, 5 row starts", "mute t", 13))
    arrays = [("values", [5, 8, 3, 6, 2], True), ("column", [1, 4, 0, 2, 5], False), ("row_start", [0, 2, 2, 3, 5], False)]
    for n, (name, vals, green) in enumerate(arrays):
        y = 68 + n * 50
        b.append(text(380, y + 17, name, "ink mono", 13))
        for i, v in enumerate(vals):
            b.append(cell(480 + i * 42, y, 38, 34, str(v), LIME if green else None, size=14))
    b.append(text(380, 222, "Row 3 is values[3:5]. Row 1 is values[2:2], empty.", "ink t", 13))
    svg("sparse_matrix_csr.svg", 720, 250, "A 4 by 6 matrix with 5 filled cells, and the same data as three short arrays.", b)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    bloom()
    count_min()
    sparse()
