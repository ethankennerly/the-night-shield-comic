"""Finished art, page 6: The cutter. Usage: python3 art_page06.py OUT.svg

Readable without words. The physics:
  gold drifts into open jaws; the jaws shut; a burning blade cuts it
  gray crumbs come out, and the jaws open for more
  Kisumu has a few jaws and is buried in gold; Cove has rows of them
"""
import math
import random
import sys
from pathlib import Path

import art_page04 as p4
import art_page05 as p5
import art_page08 as p8
import art_page09 as p9
import mechanism as m
from ink import INK, brush, feather, poly

W, H = 1320, 2040


def box(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


PANELS = [
    box(48, 48, 440, 380), box(460, 48, 1272, 380),
    box(48, 400, 1272, 1130),
    box(48, 1150, 443, 1500), box(463, 1150, 857, 1500), box(877, 1150, 1272, 1500),
    box(48, 1520, 650, 1992), box(670, 1520, 1272, 1992),
]
HINGE = (70, 190)

DEFS = '''<defs>
<linearGradient id="jaw6" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b98ae0"/><stop offset=".45" stop-color="#6b3a9c"/><stop offset="1" stop-color="#251040"/></linearGradient>
<radialGradient id="pit6" cx=".5" cy=".78" r=".75"><stop offset="0" stop-color="#ffb43a"/><stop offset=".28" stop-color="#d9481c"/><stop offset=".62" stop-color="#4a0f2c"/><stop offset="1" stop-color="#12051c"/></radialGradient>
<radialGradient id="cold6" cx=".5" cy=".78" r=".75"><stop offset="0" stop-color="#8a3a1c"/><stop offset=".4" stop-color="#3a1026"/><stop offset="1" stop-color="#0d0416"/></radialGradient>
<radialGradient id="core6"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#fff0a0"/><stop offset="1" stop-color="#ff8a1e"/></radialGradient>
<linearGradient id="ash6" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d5d2da"/><stop offset=".5" stop-color="#8b8794"/><stop offset="1" stop-color="#3f3b48"/></linearGradient>
</defs>'''


# ---------- the parts ----------
def smooth(pts, fill, extra=""):
    """Closed curve through every point."""
    n, d = len(pts), [f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"]
    for i in range(n):
        a, b, c, e = pts[i - 1], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        d.append(f"C{b[0] + (c[0] - a[0]) / 6:.1f},{b[1] + (c[1] - a[1]) / 6:.1f} {c[0] - (e[0] - b[0]) / 6:.1f},{c[1] - (e[1] - b[1]) / 6:.1f} {c[0]:.1f},{c[1]:.1f}")
    return f'<path d="{" ".join(d)}Z" fill="{fill}" {extra}/>'


def flame(x, y, w, h, lean, fill, line=0):
    pts = [(x - w * .5, y), (x - w * .46, y - h * .34), (x - w * .1 + lean * .5, y - h * .6), (x + lean, y - h), (x + w * .24 + lean * .4, y - h * .55), (x + w * .5, y - h * .28), (x + w * .42, y)]
    return smooth(pts, fill, f'stroke="{INK}" stroke-width="{line}" stroke-linejoin="round"' if line else "")


def blade(lit=1.0):
    """The heme: a flat four-lobed plate, hot iron at its center, seen at an angle."""
    a = [f'<ellipse cx="0" cy="128" rx="{180 * lit:.0f}" ry="{90 * lit:.0f}" fill="#ff8a1e" opacity=".6" filter="url(#b18)"/>']
    teeth = []
    for i in range(48):
        r, t = (1.0 if i % 2 else .84), i / 48 * math.tau
        teeth.append((math.cos(t) * 128 * r, 132 + math.sin(t) * 46 * r))
    a.append(poly(teeth, "#ff7a1e", f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"'))
    a.append(f'<ellipse cx="0" cy="130" rx="92" ry="31" fill="#ffc23a" stroke="{INK}" stroke-width="5"/>')
    for k in range(16):  # slots like a circular saw
        t = k / 16 * math.tau
        a.append(brush([(math.cos(t) * 40, 130 + math.sin(t) * 13), (math.cos(t + .3) * 88, 130 + math.sin(t + .3) * 29)], 3, 7, "#7a1c10"))
    for r, t0 in ((150, .25), (166, 1.9)):  # it spins
        a.append(brush([(math.cos(t0 + j * .16) * r, 134 + math.sin(t0 + j * .16) * r * .37) for j in range(7)], 1, 9, "#fff3b0"))
    if lit > .5:
        for x, w, h, lean in ((-62, 60, 84, -16), (62, 60, 78, 16), (0, 86, 142 * lit, 6)):
            a.append(flame(x, 126, w, h, lean, "#ff5a1e", 6))
        for x, w, h, lean in ((-58, 32, 48, -8), (58, 32, 44, 8), (0, 50, 96 * lit, 4)):
            a.append(flame(x, 126, w, h, lean, "#ffd84a"))
    a.append(f'<ellipse cx="0" cy="128" rx="27" ry="15" fill="url(#core6)" stroke="{INK}" stroke-width="6"/>')
    return "".join(a)


def half_jaw(deg):
    t = lambda p: p5.turn(p, deg, HINGE)
    shell = [(44, 216), (166, 226), (272, 134), (304, -20), (256, -172), (146, -250), (30, -270), (26, -222), (112, -186), (184, -108), (208, -6), (182, 84), (116, 130), (46, 146)]
    a = []
    # fangs on the biting edge
    for p, q, tip in (((36, -232), (84, -206), (8, -168)), ((92, -200), (136, -170), (56, -128)), ((144, -164), (180, -118), (104, -92)), ((184, -106), (204, -54), (140, -44))):
        a.append(poly([t(p), t(tip), t(q)], "#f3e6ff", f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"'))
    a.append(smooth([t(p) for p in shell], "url(#jaw6)", f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'))
    a.append(brush([t(p) for p in ((284, 40), (284, -40), (240, -160), (150, -232))], 3, 11, "#ecd6ff"))
    # coils: the protein's real helices, worn as ribs
    for p, q, n in (((96, 184), (198, 156), 3), ((228, 118), (256, 4), 4), ((254, -36), (214, -146), 4), ((184, -182), (80, -234), 4)):
        a.append(m.helix(t(p), t(q), 25, n, "#ecd6ff", "#45206e", 17))
    a.append(feather([t(p) for p in ((190, 210), (262, 140), (292, 40))], 34, 1, 1, 10))
    x, y = HINGE
    return "".join(a) + f'<circle cx="{x}" cy="{y}" r="35" fill="url(#iron)" stroke="{INK}" stroke-width="10"/><circle cx="{x}" cy="{y}" r="13" fill="{INK}"/>'


def cutter(deg=30, lit=1.0, inside=""):
    """Origin is the middle of the mouth. `inside` sits between the pit and the jaws."""
    half = half_jaw(deg)
    w = 1 + deg / 75
    pit = smooth([(-60, 208), (-190 * w, 110), (-232 * w, -20), (-180 * w, -130), (0, -170 + deg * 3), (180 * w, -130), (232 * w, -20), (190 * w, 110), (60, 208)], "url(#pit6)" if lit > .5 else "url(#cold6)", f'stroke="{INK}" stroke-width="10"')
    return pit + f'<g transform="translate(0 -44)">{blade(lit)}</g>' + inside + f'<g transform="scale(-1 1)">{half}</g>' + half


def snapped():
    """The gold, bitten in two, its broken edge already going gray."""
    line = f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"'
    left = poly([(-150, -20), (-36, -92), (-12, -52), (-40, -20), (-16, 14), (-120, 8)], "url(#stopper)", line) + poly([(-36, -92), (-12, -52), (-40, -20), (-16, 14), (-46, 12), (-66, -20), (-44, -52), (-56, -80)], "url(#ash6)", line)
    right = poly([(24, -108), (120, -128), (150, -96), (140, 4), (44, 10), (18, -20), (48, -58)], "url(#stopper)", line) + poly([(24, -108), (48, -58), (18, -20), (44, 10), (72, 8), (48, -22), (78, -60), (56, -114)], "url(#ash6)", line)
    return p9.star(0, -44, 60, 150, 12, "#fff6c0", 9, 1) + left + right


def crumb(x, y, r, seed):
    q = random.Random(seed)
    pts = [(x + math.cos(i / 7 * math.tau) * r * q.uniform(.65, 1.15), y + math.sin(i / 7 * math.tau) * r * q.uniform(.55, 1)) for i in range(7)]
    return poly(pts, "url(#ash6)", f'stroke="{INK}" stroke-width="{max(2.5, r * .17):.1f}" stroke-linejoin="round"') + brush([pts[4], pts[5]], 1, max(2, r * .14), "#f4f2f8")


def crumbs(pts, r, seed):
    q = random.Random(seed)
    return "".join(crumb(x, y, r * q.uniform(.55, 1.25), seed * 99 + i) for i, (x, y) in enumerate(pts))


def heap(x0, x1, top, bottom, r, seed):
    """A pile, highest in the middle."""
    q, a = random.Random(seed), []
    y = top
    while y < bottom + r:
        f = min(1, .3 + .8 * (y - top) / max(1, bottom - top))
        mid, half = (x0 + x1) / 2, (x1 - x0) / 2 * f
        x = mid - half
        while x < mid + half:
            a.append((x + q.uniform(-r, r) * .5, y + q.uniform(-r, r) * .4))
            x += r * 1.35
        y += r * .95
    return a


def rays(cx, cy, r0, r1, n, fill, op):
    a = []
    for i in range(n):
        t, d = i / n * math.tau, .32 * math.tau / n
        a.append(poly([(cx + math.cos(t) * r0, cy + math.sin(t) * r0), (cx + math.cos(t - d) * r1, cy + math.sin(t - d) * r1), (cx + math.cos(t + d) * r1, cy + math.sin(t + d) * r1)], fill, f'opacity="{op}"'))
    return "".join(a)


def fall(x, y, length, n=3, gap=26):
    """Speed lines above something dropping."""
    return "".join(brush([(x + (i - (n - 1) / 2) * gap, y - length * (1 - .25 * abs(i - (n - 1) / 2))), (x + (i - (n - 1) / 2) * gap, y)], 1, 7, "#fff3cf", extra='opacity=".8"') for i in range(n))


# ---------- panels ----------
def outside():
    a = p5.scene(PANELS[0], 1, 61) + m.netting(48, 440, 316, 400, False, 34)
    return a + m.skeeter(262, 204, .2, True, "rest") + '<circle cx="188" cy="176" r="46" fill="none" stroke="#fff" stroke-width="7"/>'


def lair():
    """The jaws in a row, embers in the dark, gold drifting in."""
    a = p5.scene(PANELS[1], 2, 62)
    a += '<g opacity=".45">' + "".join(p5.at(x, 232, .17, cutter(20, .4)) for x in (520, 650, 780, 910, 1040, 1170, 1290)) + "</g>"
    a += "".join(p5.at(x, 312, .28, cutter(24, .8)) for x in (566, 780, 994, 1208))
    return a + p5.doorstop(706, 176, .42, 24) + p5.doorstop(900, 150, .36, -14) + p5.doorstop(1090, 180, .42, 32)


def reveal():
    cx, cy, s = 660, 822, 1.12
    a = p5.scene(PANELS[2], 1, 63) + rays(cx, cy + 90, 150, 1000, 30, "#ff8a3a", .2)
    a += p5.at(cx, cy, s, cutter(32, 1.15))
    a += fall(560, 520, 110) + fall(650, 500, 90) + fall(740, 520, 110)
    a += p5.doorstop(530, 610, 1.12, 14)
    r = random.Random(5)
    for _ in range(26):  # embers rising off the blade
        x, y = cx + r.uniform(-230, 230), r.uniform(600, 940)
        a += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(3, 8):.1f}" fill="#ffd84a" stroke="#d9481c" stroke-width="2"/>'
    return a


def beat(i):
    x0 = PANELS[3 + i][0][0]
    cx, cy, s = x0 + 197, 1352, .53
    a = p5.scene(PANELS[3 + i], 1, 64 + i)
    if i == 0:
        return a + p5.at(cx, cy, s, cutter(15, 1, p5.doorstop(-122, 20, 1.02, 4)))
    if i == 1:
        a += rays(cx, cy - 20, 60, 420, 22, "#ffd84a", .55) + p9.star(cx, cy - 20, 140, 232, 16, "#ff6a1e", 6, 1)
        a += p5.at(cx, cy + 22, .5, cutter(0, .9, snapped()))
        q = random.Random(8)
        for k in range(12):  # gold turning gray as it flies
            t = math.radians(-165 + k * 14)
            d = q.uniform(165, 215)
            px, py = cx + math.cos(t) * d, cy - 40 + math.sin(t) * d * .8
            a += crumb(px, py, q.uniform(9, 15), k) if k % 2 else poly([(px - 11, py + 6), (px + 2, py - 12), (px + 13, py + 7)], "url(#stopper)", f'stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"')
        return a
    a += p5.at(cx, cy, s, cutter(30, .9))
    up = [(cx + dx, cy + dy) for dx, dy in ((-10, -36), (-44, -74), (34, -72), (-6, -112), (-76, -120), (64, -122), (-124, -104), (122, -98), (-160, -50), (164, -40), (-168, 14), (170, 26), (-150, 82), (156, 92), (-176, 124), (172, 130))]
    return a + crumbs(up, 24, 7)


def few():
    a = p5.scene(PANELS[6], 0, 71)
    q = random.Random(4)
    for x, y, s, rot in ((70, 1700, .6, 30), (470, 1680, .62, -24), (250, 1640, .5, 12)):
        a += p5.doorstop(x, y, s, rot)
    a += p5.at(350, 1790, .62, cutter(24, .9, p5.doorstop(-150, 10, .95, -16) + p5.doorstop(-60, -70, .95, 24)))
    pile = [(20, 1880), (150, 1900), (440, 1884), (540, 1862), (60, 1950), (220, 1956), (360, 1950), (500, 1946), (-20, 1800), (560, 1780), (130, 1996), (300, 2004), (450, 2000)]
    return a + "".join(p5.doorstop(x, y, q.uniform(.6, .74), q.randint(-28, 28)) for x, y in pile)


def many():
    a = p5.scene(PANELS[7], 1, 72)
    for x, y in ((760, 1590), (950, 1584), (1170, 1592)):
        a += p5.doorstop(x - 40, y, .4, 20)
    a += '<g opacity=".7">' + "".join(p5.at(x, 1672, .165, cutter(24, .8)) for x in (720, 846, 972, 1098, 1224)) + "</g>"
    a += "".join(p5.at(x, 1756, .225, cutter(6 if k % 2 else 26, 1)) for k, x in enumerate((700, 880, 1060, 1240)))
    a += "".join(p5.at(x, 1866, .27, cutter(6 if k % 2 else 26, 1)) for k, x in enumerate((756, 971, 1186)))
    return a + crumbs(heap(640, 1300, 1944, 2000, 17, 5), 19, 3)


def main(out):
    arts = [outside(), lair(), reveal(), beat(0), beat(1), beat(2), few(), many()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    # zoom from her body into the next panel
    o.append(brush([(232, 162), (460, 132)], 6, 6, "#fff") + brush([(232, 192), (460, 370)], 6, 6, "#fff"))
    cap, sfx = p9.caption, p9.sfx
    o += [cap(64, 64, ["Deep inside Cové..."], 25, "#ffc7b8"), cap(476, 64, ["...something is hungry."], 27),
          cap(66, 418, ["A second defense."], 32),
          cap(62, 1450, ["Gold goes in."], 26), sfx(660, 1238, "KRUNCH", 76, -5, "#fff3b0", "#c62f22"), cap(892, 1450, ["Crumbs come out."], 26),
          cap(66, 1536, ["Kisumu has a few."], 30, "#bff3ea"), cap(688, 1536, ["Cové has rows and rows."], 30, "#ffc7b8")]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
