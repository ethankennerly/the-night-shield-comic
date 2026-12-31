"""Finished art, page 12: The dam. Usage: python3 art_page12.py OUT.svg

Readable without words. The physics:
  high water behind a wall pours through wheels; the wheels make power
  the blue orb is a bucket: it fills, slips through the wall, spills, returns
  the water evens out, so nothing flows, so the wheels stop
  with no power, both mosquitoes fall
"""
import math
import random
import sys
from pathlib import Path

import art_page04 as p4
import art_page05 as p5
import art_page06 as p6
import art_page08 as p8
import art_page09 as p9
import art_page11 as p11
import mechanism as m
from ink import INK, bez, brush, poly

W, H = 1320, 2040
box = p6.box
PANELS = [
    box(48, 48, 410, 610), box(430, 48, 1272, 610),
    box(48, 630, 443, 960), box(463, 630, 857, 960), box(877, 630, 1272, 960),
    box(48, 980, 1272, 1480),
    box(48, 1500, 560, 1992), box(580, 1500, 1272, 1992),
]

DEFS = '''<defs>
<linearGradient id="water12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8dffd9"/><stop offset=".18" stop-color="#26d3a0"/><stop offset="1" stop-color="#04584f"/></linearGradient>
<linearGradient id="dull12" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb5a8"/><stop offset=".2" stop-color="#36776d"/><stop offset="1" stop-color="#0b2f35"/></linearGradient>
<radialGradient id="warm12" cx=".7" cy=".5" r=".8"><stop offset="0" stop-color="#ffd98a"/><stop offset=".45" stop-color="#c25a34"/><stop offset="1" stop-color="#2a0d2c"/></radialGradient>
<radialGradient id="dead12" cx=".6" cy=".4" r=".9"><stop offset="0" stop-color="#39415e"/><stop offset="1" stop-color="#0a0c1a"/></radialGradient>
<radialGradient id="lobeA"><stop offset="0" stop-color="#fff0a8"/><stop offset=".6" stop-color="#ffb21f"/><stop offset="1" stop-color="#b5600a"/></radialGradient>
<radialGradient id="lobeB"><stop offset="0" stop-color="#ffb59a"/><stop offset=".6" stop-color="#ee4b2b"/><stop offset="1" stop-color="#8a1518"/></radialGradient>
<radialGradient id="lobeC"><stop offset="0" stop-color="#9a9cae"/><stop offset=".6" stop-color="#5b5d70"/><stop offset="1" stop-color="#2a2b3a"/></radialGradient>
<clipPath id="ballClip"><circle r="94"/></clipPath>
</defs>'''


# ---------- the parts ----------
def water(x0, x1, top, bottom, seed, live=True):
    r = random.Random(seed)
    n = max(4, int((x1 - x0) / 60))
    crest = [(x0 + (x1 - x0) * i / n, top + (9 if i % 2 else -9)) for i in range(n + 1)]
    pts = [crest[0]]
    for a, b in zip(crest, crest[1:]):
        pts += bez(a, (a[0] + (b[0] - a[0]) * .5, a[1]), (a[0] + (b[0] - a[0]) * .5, b[1]), b, 6)[1:]
    a = [poly(pts + [(x1, bottom), (x0, bottom)], f'url(#{"water12" if live else "dull12"})', f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"')]
    a.append(brush([(x, y + 12) for x, y in pts], 7, 7, "#eafff7", extra='opacity=".85"'))
    for _ in range(int((x1 - x0) * (bottom - top) / 9000)):
        x, y = r.uniform(x0 + 14, x1 - 60), r.uniform(top + 40, bottom - 10)
        a.append(brush([(x, y), (x + r.uniform(24, 46), y + r.uniform(-4, 4))], 1, 5, "#c9fff0", extra='opacity=".55"') if r.random() < .6 else f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(4, 10):.1f}" fill="none" stroke="#c9fff0" stroke-width="3" opacity=".7"/>')
    return "".join(a)


def wall(x, y0, y1, holes=(), thick=92):
    """The cell's inner membrane, stood on end as a dam."""
    gaps = [(h - y0 - 26, h - y0 + 26) for h in holes]
    a = [f'<rect x="{x - thick / 2}" y="{y0 - 10}" width="{thick}" height="{y1 - y0 + 20}" fill="#4a2a34" stroke="{INK}" stroke-width="8"/>']
    a += [f'<rect x="{x - thick / 2 - 6}" y="{h - 24}" width="{thick + 12}" height="48" fill="#0d3f3c" stroke="{INK}" stroke-width="7"/>' for h in holes]
    return "".join(a) + f'<g transform="translate({x} {y0}) rotate(90)">{m.membrane(0, y1 - y0 + 20, -thick / 2, thick, gaps)}</g>'


def wheel(x, y, r, on=True, turn=0):
    """ATP synthase seen end-on: six lobes, two kinds, around a shaft."""
    a = [f'<circle cx="{x}" cy="{y}" r="{r * 1.75}" fill="#ffd84a" opacity=".5" filter="url(#b18)"/>'] if on else []
    for i in range(6):  # paddles behind the lobes
        t = math.radians(turn + 60 * i + 30)
        c, s = math.cos(t), math.sin(t)
        a.append(poly([(x + c * r * .5 - s * 7, y + s * r * .5 + c * 7), (x + c * r * 1.34 - s * 15, y + s * r * 1.34 + c * 15), (x + c * r * 1.34 + s * 15, y + s * r * 1.34 - c * 15), (x + c * r * .5 + s * 7, y + s * r * .5 - c * 7)], "#c9d3e0" if on else "#5a6074", f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"'))
    for i in range(6):
        t = math.radians(turn + 60 * i)
        g = ("lobeA" if i % 2 else "lobeB") if on else "lobeC"
        px, py = x + math.cos(t) * r * .62, y + math.sin(t) * r * .62
        a.append(f'<ellipse cx="{px:.0f}" cy="{py:.0f}" rx="{r * .42:.0f}" ry="{r * .34:.0f}" transform="rotate({turn + 60 * i} {px:.0f} {py:.0f})" fill="url(#{g})" stroke="{INK}" stroke-width="6"/>')
    a.append(f'<circle cx="{x}" cy="{y}" r="{r * .3:.0f}" fill="url(#iron)" stroke="{INK}" stroke-width="7"/><circle cx="{x}" cy="{y}" r="{r * .1:.0f}" fill="{INK}"/>')
    if on:
        for t0 in (-.5, 1.6, 3.7):
            a.append(brush([(x + math.cos(t0 + j * .16) * r * 1.6, y + math.sin(t0 + j * .16) * r * 1.6) for j in range(8)], 1, 10, "#fff6cf"))
    return "".join(a)


def jet(x, y, reach, drop, w=30):
    """Water shooting out of a hole and arcing down."""
    p = bez((x, y), (x + reach * .6, y - 6), (x + reach, y + drop * .3), (x + reach * 1.08, y + drop), 12)
    a = brush(p, w + 12, w * 1.5 + 14) + brush(p, w, w * 1.5, "#26d3a0") + brush([(u, v - w * .22) for u, v in p], w * .24, w * .3, "#d8fff2")
    r = random.Random(int(x + y))
    ex, ey = p[-1]
    return a + "".join(drip(ex + r.uniform(-50, 50), ey + r.uniform(-46, 10), r.uniform(6, 12)) for _ in range(7))


def drip(x, y, r):
    return f'<path d="M{x:.0f},{y - r * 1.9:.0f} C{x + r * .5:.0f},{y - r * .8:.0f} {x + r:.0f},{y - r * .4:.0f} {x + r:.0f},{y:.0f} A{r:.0f},{r:.0f} 0 1 1 {x - r:.0f},{y:.0f} C{x - r:.0f},{y - r * .4:.0f} {x - r * .5:.0f},{y - r * .8:.0f} {x:.0f},{y - r * 1.9:.0f}Z" fill="#5cf0c2" stroke="{INK}" stroke-width="{max(2.5, r * .3):.1f}"/>'


def bucket(x, y, s, rot=0, fill=1.0):
    """The uncapped orb, carrying water. The waterline stays level however it tilts."""
    a = f'<g transform="translate({x} {y}) scale({s})">'
    if fill:
        top = 94 - 150 * fill
        a = a + '<circle r="210" fill="url(#halo11)"/></g>' + p11.orb(x, y, s, rot, False, True) + a
        a += f'<g clip-path="url(#ballClip)"><path d="M-110,{top} Q-55,{top - 16} 0,{top} T110,{top} L110,110 L-110,110Z" fill="#2be0a8" opacity=".72" stroke="#eafff7" stroke-width="7"/></g>'
    else:
        a += "</g>" + p11.orb(x, y, s, rot, False, True) + "<g>"
    return a + "</g>"


# ---------- panels ----------
def flying():
    a = '<rect x="48" y="48" width="362" height="562" fill="url(#night11)"/><circle cx="250" cy="236" r="128" fill="#fbf6df"/><circle cx="206" cy="196" r="20" fill="#d9d2b4"/><circle cx="296" cy="276" r="28" fill="#d9d2b4"/>'
    r = random.Random(9)
    a += "".join(f'<circle cx="{r.uniform(56, 402):.0f}" cy="{r.uniform(120, 590):.0f}" r="{r.uniform(1.5, 4):.1f}" fill="#fff"/>' for _ in range(34))
    return a + m.skeeter(252, 352, .27, True, "fly", 6, -24) + '<circle cx="158" cy="348" r="46" fill="none" stroke="#fff" stroke-width="8"/>'


def full_power():
    x0, y0, x1, y1 = 430, 48, 1272, 610
    wx, holes = 760, (190, 352, 514)
    a = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#warm12)"/>' + p6.rays(1010, 340, 60, 800, 26, "#ffe9b0", .22)
    a += water(x0 - 20, wx, 138, y1 + 20, 4)
    for k in range(6):  # the push
        y = 200 + k * 68
        a += m.arrow([(590, y), (633, y), (676, y)], "#eafff7") if k % 2 == 0 else ""
    a += wall(wx, y0, y1, holes)
    a += water(wx + 46, x1 + 20, 584, y1 + 30, 5)
    for i, h in enumerate(holes):
        a += jet(wx + 40, h, 96, 44) + wheel(960, h + 26, 54, True, 14 + i * 22)
    for i, h in enumerate(holes):
        a += p9.zap((1036, h + 26), (1290, h - 30 + i * 30), 18, 18)
    return a


def beat(i):
    x0 = PANELS[2 + i][0][0]
    wx, y0, y1 = x0 + 212, 630, 960
    a = p5.scene(PANELS[2 + i], 2, 90 + i) + water(x0 - 20, wx, 664, y1 + 20, 6 + i)
    if i < 2:
        a += wall(wx, y0, y1)
    if i == 0:
        a += bucket(x0 + 96, 800, .72, 0, .8) + m.arrow(bez((x0 + 40, 696), (x0 + 60, 672), (x0 + 86, 676), (x0 + 94, 708)), "#eafff7")
    elif i == 1:
        a += "".join(brush([(x0 + 26, y), (x0 + 120, y)], 1, 9, "#eafff7", extra='opacity=".9"') for y in (756, 796, 836))
        a += bucket(wx, 796, .72, 0, .8)
    else:
        a += wall(wx, y0, y1) + water(wx + 46, x0 + 420, 912, y1 + 20, 12)
        a += jet(x0 + 338, 792, 24, 104, 34) + bucket(x0 + 312, 752, .62, 74, .35)
        a += m.arrow(bez((x0 + 300, 672), (x0 + 250, 640), (x0 + 160, 640), (x0 + 116, 700)), "#7fd0ff")
    return a


def drained():
    x0, y0, x1, y1 = 48, 980, 1272, 1480
    wx, holes, level = 520, (1126, 1262, 1398), 1236
    a = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="url(#dead12)"/>'
    a += '<g opacity=".5">' + "".join(brush([(x, y0), (x - 90, y1)], 40, 90, "#6d86c8", extra='opacity=".14"') for x in (260, 620, 900, 1180)) + "</g>"
    a += water(x0 - 20, wx, level, y1 + 20, 21, False) + water(wx, x1 + 20, level, y1 + 20, 22, False) + wall(wx, y0, y1, holes)
    # the old waterline stains the wall
    a += brush([(x0, 1072), (wx - 46, 1072)], 6, 6, "#7fb5a8", extra='opacity=".7" stroke-dasharray="4 4"') + "".join(drip(x, 1072 + 30 + (x % 5) * 14, 8) for x in (120, 214, 330, 428))
    for i, h in enumerate(holes):
        a += wheel(740 + (i % 2) * 40, h + 14, 48, False, 8 + i * 17)
    for x, y, s, rot, f in ((150, 1330, .42, 0, .8), (300, 1404, .34, 0, .8), (384, 1300, .36, 0, .8), (520, 1194, .4, 0, .8), (520, 1330, .4, 0, .8), (960, 1330, .42, 70, .3), (1110, 1400, .36, 40, .4), (1190, 1296, .34, 84, .3)):
        a += bucket(x, y, s, rot, f)
    return a


def falling(i):
    p = PANELS[6 + i]
    x0, x1 = p[0][0], p[1][0]
    a = p5.scene(p, i, 95 + i) + f'<rect x="{x0}" y="1500" width="{x1 - x0}" height="492" fill="#05071a" opacity=".42"/>'
    cx, cy, s, rot = (300, 1748, .33, 158) if i == 0 else (960, 1806, .43, 194)
    r = random.Random(7 + i)
    for _ in range(16):
        x, y = r.uniform(x0 + 20, x1 - 20), r.uniform(1510, 1700)
        a += brush([(x, y), (x, y + r.uniform(90, 200))], 1, r.uniform(4, 9), "#bfe6ff", extra='opacity=".45"')
    a += f'<circle cx="{cx}" cy="{cy}" r="{520 * s}" fill="url(#halo11)" opacity=".6"/>' + m.netting(x0, x1, 1920, 2010, True, 34)
    return a + m.skeeter(cx, cy, s, i == 1, "fly", 0, rot)


def main(out):
    arts = [flying(), full_power(), beat(0), beat(1), beat(2), drained(), falling(0), falling(1)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    o.append(brush([(186, 312), (430, 132)], 6, 6, "#fff") + brush([(186, 384), (430, 606)], 6, 6, "#fff"))
    cap, sfx = p9.caption, p9.sfx
    o += [cap(64, 64, ["What keeps her", "in the air?"], 27, "#bfe6ff"), cap(446, 64, ["A dam. Water turns the wheels."], 27),
          sfx(1150, 574, "VRRRM", 62, -4, "#fff3b0", "#c62f22"),
          cap(62, 908, ["Fill."], 28, "#bfe6ff"), cap(478, 908, ["Slip through."], 28, "#bfe6ff"), cap(892, 908, ["Spill."], 28, "#bfe6ff"),
          cap(66, 998, ["No pressure. No power."], 32),
          sfx(900, 1130, "vmm...", 62, -3, "#c9d3e0", "#3b4560"), sfx(1130, 1190, "mm...", 40, 3, "#9aa6ba", "#30384e"),
          cap(66, 1518, ["The Vulnerable falls."], 28, "#bff3ea"), cap(598, 1518, ["And this time,", "so does The Resistance."], 32, "#ffc7b8")]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
