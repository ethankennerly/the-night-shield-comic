"""Finished art, page 5: The gate. Usage: python3 art_page05.py OUT.svg

Readable without words. The physics:
  sparks press on a hinged gate; each time it opens, one burst gets through
  when a gate arm swings open, its tail lifts and leaves a gap
  gold is a doorstop: it slides into the gap, and the gate can't shut
  in Cove a red bolt already fills the gap, so gold skids off
"""
import math
import random
import sys
from pathlib import Path

import art_page04 as p4
import art_page08 as p8
import art_page09 as p9
import mechanism as m
from ink import INK, bez, brush, feather, poly
from mosquito_side import LEGS

W, H = 1320, 2040
PANELS = [
    [(48, 48), (650, 48), (650, 400), (48, 400)], [(670, 48), (1272, 48), (1272, 400), (670, 400)],
    [(48, 420), (1272, 420), (1272, 760), (48, 760)],
    [(48, 780), (704, 780), (612, 1130), (694, 1152), (604, 1530), (48, 1530)],
    [(726, 780), (1272, 780), (1272, 1530), (626, 1530), (718, 1138), (636, 1116)],
    [(48, 1550), (650, 1550), (650, 1992), (48, 1992)], [(670, 1550), (1272, 1550), (1272, 1992), (670, 1992)],
]
SIDE = ({"bg": "kis5", "lite": "#8ff5e2"}, {"bg": "cov5", "lite": "#ff9c84"}, {"bg": "deep", "lite": "#c9a6ee"})
OPEN = 32  # degrees each arm swings

DEFS = '''<defs>
<radialGradient id="kis5" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#2fa39a"/><stop offset=".5" stop-color="#13565e"/><stop offset="1" stop-color="#051d26"/></radialGradient>
<radialGradient id="cov5" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#b8344a"/><stop offset=".5" stop-color="#5a1836"/><stop offset="1" stop-color="#17061a"/></radialGradient>
<linearGradient id="pour" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe9b0" stop-opacity=".25"/><stop offset=".45" stop-color="#ffd27a" stop-opacity="1"/><stop offset="1" stop-color="#ff6a2a" stop-opacity="0"/></linearGradient>
<linearGradient id="arm" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9b8f5"/><stop offset=".45" stop-color="#8453b4"/><stop offset="1" stop-color="#331850"/></linearGradient>
<linearGradient id="block" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f86a8"/><stop offset=".4" stop-color="#4e4668"/><stop offset="1" stop-color="#1d182e"/></linearGradient>
<linearGradient id="stopper" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c0"/><stop offset=".4" stop-color="#ffc52e"/><stop offset="1" stop-color="#b0690a"/></linearGradient>
<radialGradient id="bolt5" cx=".38" cy=".3" r=".85"><stop offset="0" stop-color="#ffc9b0"/><stop offset=".4" stop-color="#ff4326"/><stop offset="1" stop-color="#7a0a18"/></radialGradient>
</defs>'''


def at(x, y, s, art, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{art}</g>'


def turn(p, deg, o):
    a = math.radians(deg)
    x, y = p[0] - o[0], p[1] - o[1]
    return o[0] + x * math.cos(a) - y * math.sin(a), o[1] + x * math.sin(a) + y * math.cos(a)


# ---------- the parts ----------
def spark(x, y, r, seed=0):
    """A mote of electricity: halo, jagged star, white core."""
    q = random.Random(seed * 31 + int(x) * 7 + int(y))
    pts = []
    for i in range(14):
        d = r * (q.uniform(1.25, 1.75) if i % 2 else .72)
        t = i / 14 * math.tau + q.random() * .2
        pts.append((x + math.cos(t) * d, y + math.sin(t) * d))
    return (f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * 2.3:.0f}" fill="#ff9a2e" opacity=".3"/>' + poly(pts, "#ffb52e", f'stroke="{INK}" stroke-width="{max(2.5, r * .16):.1f}" stroke-linejoin="round"')
            + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r * .55:.1f}" fill="#fffbe2"/>')


def crowd(n, x0, x1, y0, y1, r, seed, gap=None):
    return "".join(spark(x, y, r * (1 + .25 * math.sin(i * 2.1)), i) for i, (x, y) in enumerate(m.scatter(seed, n, x0, x1, y0, y1, gap or r * 1.9)))


def doorstop(x, y, s, rot=0, tall=1.0):
    """The gold insecticide: a wedge, with its real molecule glowing inside."""
    body = [(0, -3), (60, -34), (150, -92), (214, -112), (238, -92), (238, 18), (222, 30), (20, 12)]
    art = (f'<path d="M-10,0 L230,-120 L262,30Z" fill="#ffb52e" opacity=".55" filter="url(#g9)"/>' + poly(body, "url(#stopper)", f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"')
           + poly([(20, 4), (232, 10), (230, 22), (22, 9)], "#8a4c06", 'opacity=".7"') + brush([(26, -12), (90, -46), (156, -84), (212, -104)], 3, 7, "#fffbe6")
           + f'<g opacity=".95">{m.gold(152, -34, 9.6, -14)}</g>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s} {s * tall})">{art}</g>'


def hexbolt(x, y, r):
    ring = [(x + math.cos(math.radians(60 * i + 30)) * r, y + math.sin(math.radians(60 * i + 30)) * r) for i in range(6)]
    inner = [(x + math.cos(math.radians(60 * i + 30)) * r * .52, y + math.sin(math.radians(60 * i + 30)) * r * .52) for i in range(6)]
    return (f'<circle cx="{x}" cy="{y}" r="{r * 1.8}" fill="#ff3a1e" opacity=".6" filter="url(#g9)"/>' + poly(ring, "url(#bolt5)", f'stroke="{INK}" stroke-width="{r * .2:.1f}" stroke-linejoin="round"')
            + poly(inner, "#5c0a14", f'stroke="{INK}" stroke-width="{r * .1:.1f}"') + brush([(ring[3][0] + r * .16, ring[3][1] + r * .1), (ring[4][0], ring[4][1] + r * .2)], 3, r * .14, "#ffe9dc"))


HINGE = (112, 10)


def half_gate(deg, bolt):
    """Right half. Origin is the middle of the pore. Positive deg = swung open."""
    h = HINGE
    cup = [(30, -126), (22, -176), (62, -236), (176, -246), (262, -206), (258, -150), (150, -138), (84, -112)]
    a = [poly(cup, "url(#block)", f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"') + brush([(70, -222), (174, -231), (244, -200)], 5, 9, "#cfc4ee") + feather([(150, -140), (200, -146), (256, -152)], 26, 1, 1, 8)]
    # ledge the tail rests on
    a.append(f'<path d="M92,46 L268,46 L268,150 L212,172 L150,166 L104,110Z" fill="url(#block)" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>' + brush([(104, 56), (258, 56)], 6, 6, "#cfc4ee") + feather([(264, 60), (264, 100), (258, 146)], 40, 1, 1, 9))
    tip, tail = turn((10, 142), -deg, h), turn((262, 16), -deg, h)
    mid = turn((58, 78), -deg, h)
    arm = [h, ((h[0] + mid[0]) / 2, (h[1] + mid[1]) / 2), mid, ((mid[0] + tip[0]) / 2, (mid[1] + tip[1]) / 2), tip]
    if bolt:
        bx, by = turn((196, 46), -deg, h)
        a.append(hexbolt(round(bx), round(by + (8 if deg else 14)), 33))
    for pts, w0, w1 in ((arm, 66, 46), ([h, tail], 50, 34)):
        a.append(brush(pts, w0 + 20, w1 + 20) + brush(pts, w0, w1, "url(#arm)"))
    a.append(m.helix(h, tip, 21, 4, "#ecd6ff", "#5b3488", 17) + m.helix((h[0] + (tail[0] - h[0]) * .24, h[1] + (tail[1] - h[1]) * .24), tail, 14, 3, "#ecd6ff", "#5b3488", 13))
    a.append(f'<circle cx="{h[0]}" cy="{h[1]}" r="37" fill="url(#iron)" stroke="{INK}" stroke-width="10"/><circle cx="{h[0]}" cy="{h[1]}" r="14" fill="{INK}"/><path d="M{h[0] - 24},{h[1] - 14} a28,28 0 0 1 26,-15" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/>')
    return "".join(a)


def gate(deg=0, bolt=False, stops=False, wall=430):
    half = half_gate(deg, bolt) + (doorstop(136, 26, .84, 0, 1.28) if stops else "")
    return m.membrane(-wall, wall, -120, 200, [(-282, 282)]) + f'<g transform="scale(-1 1)">{half}</g>' + half


# ---------- backdrops ----------
def scene(box, i, seed):
    xs, ys = [p[0] for p in box], [p[1] for p in box]
    x, y, w, h = min(xs), min(ys), max(xs) - min(xs), max(ys) - min(ys)
    r, c = random.Random(seed), SIDE[i]
    a = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{c["bg"]})"/>']
    for _ in range(9):
        x0 = x + r.random() * w
        a.append(poly([(x0, y - 10), (x0 + r.randint(20, 60), y - 10), (x0 + r.randint(-120, 20), y + h), (x0 - r.randint(140, 220), y + h)], c["lite"], 'opacity=".07"'))
    for _ in range(30):
        a.append(f'<circle cx="{x + r.random() * w:.0f}" cy="{y + r.random() * h:.0f}" r="{r.uniform(2, 8):.1f}" fill="{c["lite"]}" opacity="{r.uniform(.12, .4):.2f}"/>')
    return "".join(a) + f'<rect x="{x}" y="{y + h * .6}" width="{w}" height="{h * .4}" fill="url(#dot9)" opacity=".5"/>'


# ---------- panels ----------
def landing(i):
    x = PANELS[i][0][0]
    sx, sy, s = x + 318, 214, .225
    a = scene(PANELS[i], i, 10 + i) + f'<circle cx="{x + 506}" cy="128" r="58" fill="#fbf3d2" opacity=".9"/>' + m.netting(x, x + 602, 336, 420, False, 34) + m.skeeter(sx, sy, s, i == 1, "rest")
    r = random.Random(3)
    for leg in LEGS["rest"]:  # gold rubs off the net and climbs her legs
        path = leg[::-1]
        for k in range(15):
            t = k / 15 * 2.6
            p, q = path[int(t)], path[int(t) + 1]
            f = t - int(t)
            gx, gy = sx + (p[0] + (q[0] - p[0]) * f) * s + r.uniform(-5, 5), sy + (p[1] + (q[1] - p[1]) * f) * s
            a += f'<circle cx="{gx:.0f}" cy="{gy:.0f}" r="{13 - k * .45:.1f}" fill="#ffc52e" opacity=".35"/><circle cx="{gx:.0f}" cy="{gy:.0f}" r="{6.5 - k * .24:.1f}" fill="#fff3b0" stroke="#b0690a" stroke-width="1.6"/>'
    return a


def heartbeat():
    """Shut, open, shut: teach the machine before breaking it."""
    a = scene(PANELS[2], 2, 21)
    s, y = .5, 632
    a += m.membrane(54, 1290, y - 50, 86, [(100, 404), (508, 812), (916, 1220)])
    for x, deg in ((252, 0), (660, OPEN), (1068, 0)):
        a += at(x, y, s, gate(deg, wall=0))
    a += crowd(22, 130, 376, 438, 498, 12, 4, 23) + crowd(9, 540, 632, 438, 498, 12, 5, 23) + crowd(9, 690, 782, 438, 498, 12, 6, 23) + crowd(22, 946, 1192, 438, 498, 12, 7, 23)
    a += "".join(spark(660 + 5 * math.sin(k * 2), 470 + k * 31, 13, k) for k in range(8))
    return a + p9.zap((660, 712), (596, 772), 8, 9, n=5) + p9.zap((660, 712), (728, 772), 8, 9, n=5)


def jammed():
    cx, cy, s = 332, 1144, .82
    a = scene(PANELS[3], 0, 31)
    a += poly([(cx - 40, 800), (cx + 40, 800), (cx + 70, 1200), (cx + 300, 1540), (cx - 300, 1540), (cx - 70, 1200)], "url(#pour)")
    a += crowd(40, 70, 280, 800, 922, 20, 8, 34) + crowd(38, 384, 650, 800, 922, 20, 9, 34)
    a += at(cx, cy, s, gate(OPEN, False, True))
    a += "".join(spark(cx + 26 * math.sin(k * 1.9), 850 + k * 38, 23 + k * .5, k) for k in range(14))
    a += crowd(16, 130, 520, 1376, 1500, 25, 12, 56)
    for p, q in (((cx, 1330), (80, 1510)), ((cx, 1330), (560, 1500)), ((cx, 1370), (210, 1540)), ((cx, 1370), (420, 1540))):
        a += p9.zap(p, q, 28, 24)
    return a


def blocked():
    cx, cy, s = 976, 1144, .82
    a = scene(PANELS[4], 1, 32)
    a += crowd(80, 730, 1256, 796, 926, 20, 10, 36) + "".join(spark(cx + 14 * math.sin(k * 2), 890 + k * 36, 20, k) for k in range(5))
    a += at(cx, cy, s, gate(0, True))
    x, y = cx + 262 * s, cy + 40
    for i in range(16):
        t = i / 16 * math.tau
        a += poly([(x + math.cos(t) * 60, y + math.sin(t) * 60), (x + math.cos(t - .06) * 200, y + math.sin(t - .06) * 200), (x + math.cos(t + .06) * 200, y + math.sin(t + .06) * 200)], "#ffe9b0", 'opacity=".5"')
    return a + p9.star(x, y, 34, 92, 11, "#fff3b0", 8, 1) + at(cx, cy, s, hexbolt(196, 60, 38))


def falls():
    a = scene(PANELS[5], 0, 41) + p9.star(330, 1766, 170, 380, 18, "#0c3b44", 5, .8)
    for p, q in (((90, 1560), (250, 1740)), ((420, 1555), (356, 1700)), ((630, 1660), (470, 1770)), ((70, 1890), (200, 1800)), ((560, 1960), (420, 1830))):
        a += p9.zap(p, q, 24, 17)
    a += m.skeeter(330, 1768, .33, False, "fly", 6, 150)
    return a + "".join(p9.zap((330 + dx, 1768 + dy), (330 + dx * 2.1, 1768 + dy * 2.1), 12, 8, n=5) for dx, dy in ((-60, -40), (40, -60), (70, 30), (-30, 60)))


def flies():
    a = scene(PANELS[6], 1, 42)
    for i in range(44):
        t = i / 44 * math.tau
        a += poly([(1060 + math.cos(t) * 190, 1740 + math.sin(t) * 150), (1060 + math.cos(t - .025) * 700, 1740 + math.sin(t - .025) * 700), (1060 + math.cos(t + .025) * 700, 1740 + math.sin(t + .025) * 700)], "#17061a", 'opacity=".6"')
    return a + '<circle cx="1060" cy="1740" r="190" fill="#ff7a4a" opacity=".55" filter="url(#b18)"/>' + at(1060 - 660 * .42, 1740 - 868 * .42, .42, p4.resistance())


def main(out):
    arts = [landing(0), landing(1), heartbeat(), jammed(), blocked(), falls(), flies()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    # the doorstop tumbles out of its panel
    o.append(m.arrow(bez((1246, 1204), (1290, 1250), (1284, 1300), (1240, 1336)), "#ffd23c") + doorstop(960, 1386, 1.1, 20))
    cap, sfx = p9.caption, p9.sfx
    o += [cap(66, 64, ["Kisumu: The Vulnerable"], 28, "#bff3ea"), cap(688, 64, ["Cové: The Resistance"], 28, "#ffc7b8"),
          cap(70, 704, ["Shut."], 27), cap(478, 704, ["Open."], 27), cap(886, 704, ["Shut."], 27),
          sfx(190, 1010, "KLAK", 100, -9, "#ffffff", "#0f7f7a"), sfx(1100, 1040, "KLANG", 88, 6, "#fff3b0", "#c62f22"),
          cap(66, 1484, ["Gold jams it open."], 32), cap(660, 1484, ["One new part. No gap."], 32),
          cap(66, 1920, ["Her nerves burn out."], 30), cap(688, 1920, ["She feels nothing."], 30)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
