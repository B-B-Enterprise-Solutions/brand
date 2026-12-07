"""Builds every B|B mark file of this repository from the brand font's "B" outline.

The "B" is the real outline of the brand font, Code Light, extracted with fontTools into
B.path (SVG path in font units) and B.bounds (x0 y0 x1 y1). The font file itself is not
in this repository. Proportions were measured on the official logo (bnb-eu.com/logos-03.png,
2084 px wide): left B box x80 y342 h962; right B = left B turned 180 degrees and 19% of
the letter height lower; divider x1023 y91 w13 h1647 (1.71x the letter height).

Run from this folder: python3 build.py   (writes into ../logo and ../favicon)
"""
from pathlib import Path

here = Path(__file__).parent
d = (here / "B.path").read_text().strip()
x0, y0, x1, y1 = map(float, (here / "B.bounds").read_text().split())
s = 962 / (y1 - y0)                       # font units -> logo px
L = f'<path d="{d}" transform="translate({80 - x0 * s:.3f} {342 + y1 * s:.3f}) scale({s:.5f} {-s:.5f})"/>'
R = f'<path d="{d}" transform="translate({1985 + x0 * s:.3f} {1487 - y1 * s:.3f}) scale({-s:.5f} {s:.5f})"/>'
MX, MY, MW, MH = 80, 91, 1905, 1647       # outline of the whole mark
DIV = '<rect x="1022.5" y="91" width="13" height="1647"/>'
TITLE = "<title>B&amp;B Enterprise Solutions</title>"

def mark(fill=None, extra=0):
    """extra = additional outline weight in logo px (optical boldening for small sizes)."""
    f = f' fill="{fill}"' if fill else ""
    if not extra:
        return f'<g{f}>{L}{R}{DIV}</g>'
    st = f' stroke="{fill}" stroke-width="{extra}" stroke-linejoin="round"'
    div = f'<rect x="{1029 - (13 + extra) / 2}" y="{91 - extra / 2}" width="{13 + extra}" height="{1647 + extra}"/>'
    return f'<g{f}><g{st}>{L}{R}</g>{div}</g>'

def svg(vb, body, extra=""):
    x, y, w, h = vb
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x:.1f} {y:.1f} {w:.1f} {h:.1f}" '
            f'role="img" aria-label="B&amp;B Enterprise Solutions">{TITLE}{extra}{body}</svg>\n')

pad = 20
vb = (MX - pad, MY - pad, MW + 2 * pad, MH + 2 * pad)
out = here.parent
(out / "logo/bnb-mark-black.svg").write_text(svg(vb, mark("#000")))
(out / "logo/bnb-mark-white.svg").write_text(svg(vb, mark("#fff")))
# Follows the viewer's system theme (black on light, white on dark).
style = "<style>g{fill:#000}@media (prefers-color-scheme:dark){g{fill:#fff}}</style>"
(out / "logo/bnb-mark.svg").write_text(svg(vb, mark(), style))

# Header variants (shell bars, SAP Build Work Zone): tight box and an explicit
# intrinsic size, 32 px high. Without width/height an SVG in a flex header with
# max-width:100% can collapse to zero width.
hb = (MX, MY, MW, MH)
hh = 32
hw = round(hh * MW / MH, 1)
def sized(vbox, body, w, h):
    return svg(vbox, body).replace('<svg xmlns="http://www.w3.org/2000/svg" ',
                                   f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" ', 1)
(out / "logo/bnb-mark-header-black.svg").write_text(sized(hb, mark("#000"), hw, hh))
(out / "logo/bnb-mark-header-white.svg").write_text(sized(hb, mark("#fff"), hw, hh))
# Bold header variants: same drawing with the strokes thickened by 60 logo px, so the
# mark keeps the visual weight of a bold title at 32 px (the brand stroke is under 1 px there).
BOLD = 60
bb = (MX - BOLD / 2, MY - BOLD / 2, MW + BOLD, MH + BOLD)
bw = round(hh * bb[2] / bb[3], 1)
(out / "logo/bnb-mark-header-bold-black.svg").write_text(sized(bb, mark("#000", BOLD), bw, hh))
(out / "logo/bnb-mark-header-bold-white.svg").write_text(sized(bb, mark("#fff", BOLD), bw, hh))

# Favicon / app icon: white mark on a black rounded square, mark at 66% of the width.
fill = 0.66
side = max(MW / fill, MH / (fill * 0.95))
cx, cy = MX + MW / 2, MY + MH / 2
fx, fy = cx - side / 2, cy - side / 2
bg = f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{side:.1f}" height="{side:.1f}" rx="{side * 0.14:.1f}" fill="#000"/>'
(out / "favicon/favicon.svg").write_text(svg((fx, fy, side, side), mark("#fff"), bg))
# App icon: same, square corners (iOS and Android apply their own mask).
sq = f'<rect x="{fx:.1f}" y="{fy:.1f}" width="{side:.1f}" height="{side:.1f}" fill="#000"/>'
(out / "favicon/app-icon.svg").write_text(svg((fx, fy, side, side), mark("#fff"), sq))
# Header badge (shell bars on any theme): the white mark on a black rounded square, 32 x 32 px declared.
# A dark square reads well on light and dark themes alike, so one file serves both. Tried in Work Zone's
# shell bar on 2026-12-07: a stroke of +90 looked heavy, the plain brand stroke and +45 too faint, +70 and +60 slightly heavy; +50 was chosen.
# The mark fills more of the square (74%) than in the favicon, so it stays legible at 32 px.
BADGE_BOLD, badge_fill = 50, 0.74
bside = max((MW + BADGE_BOLD) / badge_fill, (MH + BADGE_BOLD) / (badge_fill * 0.95))
bx, by = cx - bside / 2, cy - bside / 2
bbg = f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bside:.1f}" height="{bside:.1f}" rx="{bside * 0.14:.1f}" fill="#000"/>'
(out / "logo/bnb-mark-header-badge.svg").write_text(
    sized((bx, by, bside, bside), mark("#fff", BADGE_BOLD), hh, hh).replace(TITLE, TITLE + bbg, 1))
print("ok")
