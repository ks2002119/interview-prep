"""Tiny SVG drawing helpers for the DSA pattern visuals.

Every visual is a self-contained SVG card with its own light/dark styling, so it
renders the same inside the site, on GitHub, or opened on its own.
"""
from html import escape

GREEN = "#00463c"
TEAL = "#0b8a73"
LIME = "#e6f5c8"
CORAL = "#ff6f59"
AMBER = "#f2b134"
BLUE = "#4a7fd4"
GREY = "#c9d3ce"
LIGHT = (LIME, AMBER, GREY, "#fff", "#ffffff")

STYLE = """<style>
.bg{fill:#f4f8f5}.ink{fill:#14201c}.mute{fill:#55645e}.cell{fill:#fff;stroke:#9fb1a8}
.ln{stroke:#55645e}.t{font-family:Inter,system-ui,sans-serif}
.mono{font-family:'JetBrains Mono',ui-monospace,monospace}
@media (prefers-color-scheme: dark){.bg{fill:#15211c}.ink{fill:#e7efe9}.mute{fill:#9fb1a8}
.cell{fill:#0f1714;stroke:#3a4d45}.ln{stroke:#9fb1a8}}
</style>"""


class Svg:
    def __init__(self, w, h, label):
        self.w, self.h, self.label = w, h, label
        self.parts = []
        self.light = []   # boxes with a light fill: text inside them must stay dark in dark mode

    def add(self, s):
        self.parts.append(s)
        return self

    def text(self, x, y, s, size=14, cls="ink", anchor="middle", weight=400, mono=False, fill=None):
        if fill is None and cls == "ink" and any(x0 <= x <= x1 and y0 <= y <= y1 for x0, y0, x1, y1 in self.light):
            fill = "#14201c"
        f = f' style="fill:{fill}"' if fill else ""
        c = f'{cls} {"mono" if mono else "t"}'
        return self.add(f'<text x="{x}" y="{y}" class="{c}"{f} font-size="{size}" font-weight="{weight}" '
                        f'text-anchor="{anchor}" dominant-baseline="middle">{escape(str(s))}</text>')

    def rect(self, x, y, w, h, fill=None, cls="cell", r=6, stroke=None, sw=1.5, opacity=1):
        f = f' style="fill:{fill}"' if fill else ""
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        op = f' opacity="{opacity}"' if opacity != 1 else ""
        if fill in LIGHT and opacity > 0.5:
            self.light.append((x, y, x + w, y + h))
        return self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" class="{cls}"{f}{st}{op}/>')

    def line(self, x1, y1, x2, y2, color=None, sw=2, dash=None, arrow=False, cls="ln"):
        col = f' style="stroke:{color}"' if color else ""
        d = f' stroke-dasharray="{dash}"' if dash else ""
        m = ' marker-end="url(#ah)"' if arrow else ""
        return self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"{col} stroke-width="{sw}"{d}{m}/>')

    def path(self, d, color=None, sw=2, arrow=False, dash=None):
        col = f' style="stroke:{color}"' if color else ""
        m = ' marker-end="url(#ah)"' if arrow else ""
        da = f' stroke-dasharray="{dash}"' if dash else ""
        return self.add(f'<path d="{d}" fill="none" class="ln"{col} stroke-width="{sw}"{m}{da}/>')

    def circle(self, x, y, r, fill=None, cls="cell", stroke=None, sw=2):
        f = f' style="fill:{fill}"' if fill else ""
        st = f' stroke="{stroke}" stroke-width="{sw}"' if stroke else ""
        if fill in LIGHT:
            self.light.append((x - r, y - r, x + r, y + r))
        return self.add(f'<circle cx="{x}" cy="{y}" r="{r}" class="{cls}"{f}{st}/>')

    def render(self):
        defs = ('<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#55645e"/></marker></defs>')
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-label="{escape(self.label)}">')
        bg = f'<rect width="{self.w}" height="{self.h}" rx="12" class="bg"/>'
        return head + STYLE + defs + bg + "".join(self.parts) + "</svg>"


# ---------- composite helpers ----------

def array(s, x, y, vals, cw=44, ch=40, fills=None, idx=True, mono=True, size=15):
    """Draw a row of cells. fills: {i: colour}. Returns centre x of each cell."""
    fills = fills or {}
    centres = []
    for i, v in enumerate(vals):
        cx = x + i * cw
        s.rect(cx, y, cw - 4, ch, fill=fills.get(i), r=6)
        dark = fills.get(i) in (GREEN, TEAL, CORAL, BLUE)
        s.text(cx + (cw - 4) / 2, y + ch / 2, v, size=size, mono=mono,
               fill="#fff" if dark else ("#14201c" if fills.get(i) else None))
        if idx:
            s.text(cx + (cw - 4) / 2, y + ch + 13, i, size=11, cls="mute", mono=True)
        centres.append(cx + (cw - 4) / 2)
    return centres


def pointer(s, cx, y, label, color=CORAL, up=True):
    """Arrow under (up=True) or above a cell pointing at it."""
    if up:
        s.line(cx, y + 30, cx, y + 4, color=color, sw=2.5, arrow=True)
        s.text(cx, y + 42, label, size=13, weight=600, fill=color)
    else:
        s.line(cx, y - 30, cx, y - 4, color=color, sw=2.5, arrow=True)
        s.text(cx, y - 40, label, size=13, weight=600, fill=color)


def bracket(s, x1, x2, y, label, color=TEAL):
    s.path(f"M{x1} {y + 8} L{x1} {y} L{x2} {y} L{x2} {y + 8}", color=color, sw=2.5)
    s.text((x1 + x2) / 2, y - 12, label, size=13, weight=600, fill=color)


def node(s, x, y, label, fill=None, r=19, size=14):
    s.circle(x, y, r, fill=fill, stroke=GREEN if not fill else None)
    dark = fill in (GREEN, TEAL, CORAL, BLUE)
    s.text(x, y, label, size=size, weight=600, fill="#fff" if dark else ("#14201c" if fill else None))


def edge(s, x1, y1, x2, y2, r=19, arrow=False, color=None, sw=2, dash=None, label=None):
    import math
    dx, dy = x2 - x1, y2 - y1
    d = math.hypot(dx, dy) or 1
    ux, uy = dx / d, dy / d
    s.line(x1 + ux * r, y1 + uy * r, x2 - ux * (r + (2 if arrow else 0)), y2 - uy * (r + (2 if arrow else 0)),
           color=color, sw=sw, arrow=arrow, dash=dash)
    if label is not None:
        s.text((x1 + x2) / 2 - uy * 12, (y1 + y2) / 2 + ux * 12, label, size=12, weight=600, fill=color or "#55645e")


def legend(s, x, y, items):
    """items: [(colour, text)]"""
    cx = x
    for col, t in items:
        s.rect(cx, y - 8, 16, 16, fill=col, r=4)
        s.text(cx + 22, y, t, size=12.5, cls="mute", anchor="start")
        cx += 30 + len(t) * 7.2
