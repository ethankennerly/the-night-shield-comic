"""Mechanism storyboards: insecticide versus the mosquito's molecular machines.

No little people inside. Every machine is based on a real shape:
  gate     voltage-gated sodium channel, helices that splay open and pinch shut
  gold     alpha-cypermethrin (pyrethroid), two hexagons, a triangle, two chlorines
  1014     leucine (small fork) in Kisumu, phenylalanine (bulky ring) in Cove
  cutter   P450 enzyme, a pocket with a flat heme plate and one iron atom
  blue     chlorfenapyr, a capped molecule; uncapped it is tralopyril
  dam      inner mitochondrial membrane, protons, and ATP synthase, a real rotor

Usage: python3 mechanism.py OUT_DIR
"""
import math
import random
import sys
from html import escape
from pathlib import Path

import art_page04 as p4
import art_page08 as p8
import art_page09 as p9
from ink import INK, bez, brush, normals, poly
from mosquito_side import side

W, H, NOTES = 1320, 2040, 840

DEFS = '''<defs>
<radialGradient id="au" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fffbe0"/><stop offset=".45" stop-color="#ffc93c"/><stop offset="1" stop-color="#a3620c"/></radialGradient>
<radialGradient id="ash" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#cfc6b4"/><stop offset="1" stop-color="#5a5148"/></radialGradient>
<radialGradient id="na" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#ff9d4a"/><stop offset="1" stop-color="#c8401a"/></radialGradient>
<radialGradient id="hp" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#9dffd8"/><stop offset="1" stop-color="#1a9a7c"/></radialGradient>
<radialGradient id="ox" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset=".5" stop-color="#ff5a4a"/><stop offset="1" stop-color="#8c0f18"/></radialGradient>
<linearGradient id="kis" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0e3a44"/><stop offset="1" stop-color="#1f7a78"/></linearGradient>
<linearGradient id="cov" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b0f2e"/><stop offset="1" stop-color="#8a2436"/></linearGradient>
<radialGradient id="deep" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#5b2a68"/><stop offset="1" stop-color="#140a26"/></radialGradient>
<radialGradient id="bluedeep" cx=".5" cy=".5" r=".75"><stop offset="0" stop-color="#2459a8"/><stop offset="1" stop-color="#081233"/></radialGradient>
<linearGradient id="prot" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b987d8"/><stop offset=".5" stop-color="#6a3f94"/><stop offset="1" stop-color="#27123f"/></linearGradient>
<linearGradient id="tube" x1="0" x2="1"><stop offset="0" stop-color="#e8f3ff"/><stop offset=".35" stop-color="#7fb0d8"/><stop offset="1" stop-color="#24476e"/></linearGradient>
<linearGradient id="tubeOff" x1="0" x2="1"><stop offset="0" stop-color="#8d8f9c"/><stop offset="1" stop-color="#33343f"/></linearGradient>
</defs>'''


def ball(x, y, r, fill, label="", tcolor="#4a1604"):
    t = f'<text x="{x:.0f}" y="{y + r * .36:.0f}" font-family="Helvetica, Arial" font-weight="800" font-size="{r * .95:.0f}" text-anchor="middle" fill="{tcolor}">{label}</text>' if label else ""
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="url(#{fill})" stroke="{INK}" stroke-width="{max(3, r * .16):.1f}"/>'
            f'<ellipse cx="{x - r * .3:.1f}" cy="{y - r * .42:.1f}" rx="{r * .26:.1f}" ry="{r * .14:.1f}" fill="#fff" opacity=".9"/>{t}')


# ---------- gold: alpha-cypermethrin ----------
def gold(cx, cy, s, rot=0, spent=False, tagged=False):
    at = {}
    for i in range(6):
        a = math.radians(60 * i)
        at[f"A{i}"] = (math.cos(a), math.sin(a), .34)
        at[f"B{i}"] = (-3.6 + math.cos(a), -.35 + math.sin(a), .34)
    at |= {"O1": (-1.85, -.55, .36), "CH": (1.4, 1.42, .36), "N1": (1.35, 2.35, .32), "N2": (1.3, 3.2, .4), "OE": (2.3, .95, .36), "CO": (3.2, 1.45, .34), "OD": (3.2, 2.4, .38),
           "T1": (4.15, .95, .4), "T2": (5.2, 1.35, .4), "T3": (4.95, .3, .4), "M1": (5.75, -.4, .36), "M2": (4.35, -.55, .36), "V1": (6.1, 1.95, .34), "V2": (7.05, 1.5, .34), "L1": (8.0, 2.15, .62), "L2": (7.15, .35, .62)}
    bonds = [(f"{r}{i}", f"{r}{(i + 1) % 6}") for r in "AB" for i in range(6)]
    bonds += [("B0", "O1"), ("O1", "A3"), ("A1", "CH"), ("CH", "N1"), ("N1", "N2"), ("CH", "OE"), ("OE", "CO"), ("CO", "OD"), ("CO", "T1"), ("T1", "T2"), ("T2", "T3"), ("T3", "T1"), ("T3", "M1"), ("T3", "M2"), ("T2", "V1"), ("V1", "V2"), ("V2", "L1"), ("V2", "L2")]
    if spent:
        bonds.remove(("B0", "O1"))
        for k in at:
            if k[0] == "B":
                at[k] = (at[k][0] - 1.3, at[k][1] - .9, at[k][2])
    ox = -1.7
    o = [f'<g transform="translate({cx} {cy}) rotate({rot})">']
    if not spent:
        o.append(f'<ellipse cx="0" cy="{.7 * s}" rx="{6.8 * s}" ry="{2.6 * s}" fill="#ffb52e" opacity=".5" filter="url(#g9)"/>')
    for w, c in ((.4, INK), (.2, "#b9ae9c" if spent else "#fff0b0")):
        for p, q in bonds:
            o.append(f'<line x1="{(at[p][0] + ox) * s:.1f}" y1="{at[p][1] * s:.1f}" x2="{(at[q][0] + ox) * s:.1f}" y2="{at[q][1] * s:.1f}" stroke="{c}" stroke-width="{w * s:.1f}" stroke-linecap="round"/>')
    for x, y, r in at.values():
        o.append(ball((x + ox) * s, y * s, r * s, "ash" if spent else "au"))
    if tagged or spent:
        x, y, _ = at["B3"]
        o.append(ball((x + ox - .8) * s, y * s, .55 * s, "ox"))
    return "".join(o) + "</g>"


# ---------- protein shapes ----------
def helix(p, q, r, turns, light="#c9a6ee", dark="#4b2a78", w=22):
    """Ribbon coil, the way biologists draw an alpha helix."""
    n = turns * 16
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    pt = [(p[0] + dx * i / n + nx * r * math.sin(i / 16 * math.tau), p[1] + dy * i / n + ny * r * math.sin(i / 16 * math.tau)) for i in range(n + 1)]
    back, front = [], []
    for k in range(turns * 2):
        seg = pt[max(0, k * 8 - 4):min(n, k * 8 + 4) + 1]
        (front if k % 2 else back).append(seg)
    tail = pt[n - 4:]
    out = [brush(s, w * .7 + 9, w * .7 + 9, INK) + brush(s, w * .7, w * .7, dark) for s in back + [tail] if len(s) > 1]
    for s in front:
        out.append(brush(s, w + 10, w + 10, INK) + brush(s, w, w, light) + brush([(x + dx / d * w * .22, y + dy / d * w * .22) for x, y in s], w * .28, w * .28, "#ffffff", extra='opacity=".55"'))
    return "".join(out)


def membrane(x0, x1, y, h, gaps=(), head="#e9c98e", tail="#8f6a4a"):
    o = []
    for i in range(int((x1 - x0) / 30) + 1):
        x = x0 + i * 30
        if any(a < x < b for a, b in gaps):
            continue
        for y0, s in ((y, 1), (y + h, -1)):
            for k in (-6, 6):
                o.append(brush(bez((x + k, y0), (x + k - 5, y0 + s * h * .15), (x + k + 5, y0 + s * h * .3), (x + k, y0 + s * h * .45), 8), 5, 3, tail))
            o.append(f'<circle cx="{x}" cy="{y0}" r="14" fill="{head}" stroke="{INK}" stroke-width="4"/><circle cx="{x - 4}" cy="{y0 - 5}" r="4" fill="#fff" opacity=".8"/>')
    return "".join(o)


def residue(x, y, kind, s=1.0, lit=True):
    """Position 1014: a small fork (leucine, L) or a bulky ring (phenylalanine, F)."""
    c = "#7fe3d0" if kind == "L" else "#ff4a2e"
    glow = f'<circle cx="{x + 34 * s}" cy="{y}" r="{52 * s}" fill="{c}" opacity=".55" filter="url(#g9)"/>' if lit else ""
    if kind == "L":
        lines, dots = [((0, 0), (24, 0)), ((24, 0), (42, -16)), ((24, 0), (42, 16))], [(24, 0), (42, -16), (42, 16)]
    else:
        ring = [(56 + 26 * math.cos(math.radians(60 * i)), 26 * math.sin(math.radians(60 * i))) for i in range(6)]
        lines, dots = [((0, 0), (30, 0))] + [(ring[i], ring[(i + 1) % 6]) for i in range(6)], ring
    o = glow
    for w, col in ((15, INK), (8, c)):
        o += "".join(f'<line x1="{x + a[0] * s:.1f}" y1="{y + a[1] * s:.1f}" x2="{x + b[0] * s:.1f}" y2="{y + b[1] * s:.1f}" stroke="{col}" stroke-width="{w * s:.1f}" stroke-linecap="round"/>' for a, b in lines)
    return o + "".join(f'<circle cx="{x + a * s:.1f}" cy="{y + b * s:.1f}" r="{9 * s:.1f}" fill="{c}" stroke="{INK}" stroke-width="{4 * s:.1f}"/>' for a, b in dots)


def gate(cx, cy, is_open, kind, light="#c9a6ee", dark="#4b2a78"):
    """Side cutaway of the sodium channel. Membrane centre is cy."""
    b = 82 if is_open else 17
    o = []
    for s in (-1, 1):
        o.append(helix((cx + s * 196, cy - 130), (cx + s * 190, cy + 120), 24, 5, light, dark, 20))
        o.append(helix((cx + s * 196, cy + 158), (cx + s * (b + 34), cy + 176), 17, 3, "#f0b7d4", "#7a2c56", 15))
        cup = [(cx + s * 34, cy - 74), (cx + s * 26, cy - 126), (cx + s * 58, cy - 190), (cx + s * 150, cy - 196), (cx + s * 172, cy - 140), (cx + s * 104, cy - 116), (cx + s * 72, cy - 70)]
        o.append(poly(cup, "url(#prot)", f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"') + brush([(cx + s * 66, cy - 176), (cx + s * 144, cy - 182)], 7, 4, "#f1dcff"))
        o.append(helix((cx + s * 92, cy - 112), (cx + s * b, cy + 158), 26, 6, light, dark, 22))
    o.append(residue(cx + (92 + b) / 2 + 24, cy + 22, kind))
    return "".join(o)


def ions(points, r=24):
    return "".join(ball(x, y, r, "na") for x, y in points)


def heme(cx, cy, s, hot=True):
    """Flat porphyrin plate in perspective, one iron atom in the middle."""
    c, o = ("#ff8b3d" if hot else "#7a5a5a"), []
    if hot:
        o.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{s * 1.9}" ry="{s * .95}" fill="#ff7a2a" opacity=".7" filter="url(#g9)"/>')
    pts = [(cx + math.cos(math.radians(a)) * s * 1.35, cy + math.sin(math.radians(a)) * s * .6) for a in (0, 90, 180, 270)]
    rings = []
    for (x, y), a in zip(pts, (0, 90, 180, 270)):
        rings.append([(x + math.cos(math.radians(a + 180 + 72 * k)) * s * .42, y + math.sin(math.radians(a + 180 + 72 * k)) * s * .22) for k in range(5)])
    for i in range(4):
        p, q = rings[i][4 if i % 2 == 0 else 1], rings[(i + 1) % 4][1 if i % 2 == 0 else 4]
        o.append(brush([p, q], 20, 20) + brush([p, q], 10, 10, c))
    for r in rings:
        o.append(poly(r, "#3a0f1c", f'stroke="{INK}" stroke-width="20" stroke-linejoin="round"') + poly(r, "#3a0f1c", f'stroke="{c}" stroke-width="10" stroke-linejoin="round"'))
        o.append(brush([r[0], (cx, cy)], 13, 13) + brush([r[0], (cx, cy)], 6, 6, c))
    return "".join(o) + ball(cx, cy, s * .34, "heme")


def cutter(cx, cy, s, hot=True, small=False):
    """P450 enzyme: a knot of helices around a pocket, heme plate at the bottom."""
    out = [(cx + math.cos(i / 40 * math.tau) * 330 * s * (1 + .06 * math.sin(i * .95) + .04 * math.sin(i * 2.3)), cy + math.sin(i / 40 * math.tau) * 290 * s * (1 + .05 * math.sin(i * 1.4))) for i in range(40)]
    o = [poly(out, "url(#prot)", f'stroke="{INK}" stroke-width="{max(6, 15 * s):.0f}" stroke-linejoin="round"')]
    if not small:
        for p, q, t in (((-270, -90), (-190, 170), 4), ((-150, 215), (110, 240), 4), ((200, 200), (285, -20), 4), ((-240, -170), (-70, -240), 3), ((275, -90), (215, -190), 2)):
            o.append(helix((cx + p[0] * s, cy + p[1] * s), (cx + q[0] * s, cy + q[1] * s), 28 * s, t, "#dcb9f7", "#4b2a78", 24 * s))
    hole = [(cx + x * s, cy + y * s) for x, y in ((-60, -300), (-20, -160), (-185, -70), (-190, 90), (-90, 165), (100, 165), (190, 80), (180, -80), (70, -165), (110, -300))]
    o.append(poly(hole, "#1a0818", f'stroke="{INK}" stroke-width="{max(4, 12 * s):.0f}" stroke-linejoin="round"'))
    return "".join(o) + heme(cx, cy + 95 * s, 88 * s, hot)


def blue(cx, cy, s, capped=True, hot=False, rot=0, proton=False):
    x = p9.molecule(cx, cy, s, capped, hot, rot)
    if hot:
        x = f'<ellipse cx="{cx - s}" cy="{cy}" rx="{s * 5.6}" ry="{s * 3.6}" fill="#46b4ff" opacity=".65" filter="url(#g9)"/>' + x
    return x + (ball(cx, cy + s * 1.75, s * .7, "hp") if proton else "")


def rotor(cx, y, h, on=True, s=1.0):
    """ATP synthase: ring in the membrane, shaft, three-lobed head below."""
    tube, a = "tube" if on else "tubeOff", "#ffb52e" if on else "#5d5d6b"
    o = [f'<rect x="{cx - 13 * s}" y="{y + h - 10}" width="{26 * s}" height="{120 * s}" fill="url(#{tube})" stroke="{INK}" stroke-width="7"/>']
    for i in range(6):
        x = cx - 78 * s + i * 26 * s
        o.append(f'<rect x="{x}" y="{y - 26}" width="{26 * s}" height="{h + 52}" rx="{12 * s}" fill="url(#{tube})" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<rect x="{cx + 84 * s}" y="{y - 38}" width="{46 * s}" height="{h + 70}" rx="{18 * s}" fill="url(#prot)" stroke="{INK}" stroke-width="7"/>')
    hy = y + h + 172 * s
    for dx, c in ((-74, a), (74, a), (0, "#e2533a" if on else "#4a4a57")):
        o.append(f'<ellipse cx="{cx + dx * s}" cy="{hy}" rx="{58 * s}" ry="{90 * s}" fill="{c}" stroke="{INK}" stroke-width="9"/><ellipse cx="{cx + (dx - 18) * s}" cy="{hy - 36 * s}" rx="{13 * s}" ry="{26 * s}" fill="#fff" opacity="{.7 if on else .2}"/>')
    if on:
        for k, yy in enumerate((y - 62, hy + 112 * s)):
            o.append(f'<path d="M{cx - 96 * s},{yy} q{96 * s},{(-34, 34)[k]} {192 * s},0" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><path d="M{cx + 104 * s},{yy + (6, -6)[k]} l-32,{(-22, -12)[k]} M{cx + 104 * s},{yy + (6, -6)[k]} l-34,{(14, 22)[k]}" stroke="#fff" stroke-width="9" stroke-linecap="round"/>')
    return "".join(o)


def protons(pts, r=23):
    return "".join(ball(x, y, r, "hp") for x, y in pts)


def scatter(seed, n, x0, x1, y0, y1, gap=50):
    r, out = random.Random(seed), []
    for _ in range(n * 60):
        p = (r.uniform(x0, x1), r.uniform(y0, y1))
        if all(math.dist(p, q) > gap for q in out):
            out.append(p)
        if len(out) == n:
            break
    return out


def arrow(pts, color="#fff", w=13):
    (x0, y0), (x1, y1) = pts[-3], pts[-1]
    a = math.atan2(y1 - y0, x1 - x0)
    tip = [(x1 + math.cos(a) * 30, y1 + math.sin(a) * 30)] + [(x1 + math.cos(a + k) * 26, y1 + math.sin(a + k) * 26) for k in (2.2, -2.2)]
    return brush(pts, w + 11, w + 11) + poly(tip, INK, f'stroke="{INK}" stroke-width="13" stroke-linejoin="round"') + brush(pts, w * .6, w, color) + poly(tip, color)


def tag(x, y, text, size=27, fill="#fff"):
    w = len(text) * size * .54 + 26
    return (f'<rect x="{x - w / 2:.0f}" y="{y - size}" width="{w:.0f}" height="{size * 1.42:.0f}" rx="9" fill="{INK}" opacity=".9"/>'
            f'<text x="{x}" y="{y}" font-family="Helvetica, Arial" font-size="{size}" font-weight="800" text-anchor="middle" fill="{fill}">{escape(text)}</text>')


def skeeter(x, y, s, cove, pose="fly", lit=6, rot=0, flip=False):
    g = side(pose, lit, "#ffb45e", cove, flip, (720, 470), False, "cove" if cove else "kisumu")
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})">{g}</g>'


def netting(x0, x1, y0, y1, blue_too, step=38):
    o = []
    for i, x in enumerate(range(int(x0) - 200, int(x1) + 200, step)):
        c = "#4fb8ff" if blue_too and i % 2 else "#ffcb45"
        o.append(brush([(x, y1), (x + 60, y0)], 10, 8) + brush([(x, y1), (x + 60, y0)], 5, 4, c))
    for i, y in enumerate(range(int(y0) + 14, int(y1), step)):
        c = "#4fb8ff" if blue_too and i % 2 else "#ffcb45"
        pts = [(x, y + 5 * math.sin(x / 50)) for x in range(int(x0) - 10, int(x1) + 20, 24)]
        o.append(brush(pts, 9, 9) + brush(pts, 4.5, 4.5, c))
    return "".join(o)


def bg(p, fill):
    return f'<rect x="{p[0]}" y="{p[1]}" width="{p[2]}" height="{p[3]}" fill="{fill}"/><rect x="{p[0]}" y="{p[1] + p[3] * .55}" width="{p[2]}" height="{p[3] * .45}" fill="url(#dot9)" opacity=".4"/>'


SFX = p9.sfx
CAP = p9.caption


# ---------- sheets ----------
def sheet1():
    """Gold key versus the nerve gate, Kisumu and Cove side by side."""
    L, R, w = 48, 670, 602
    rows = [(48, 330), (396, 520), (934, 640), (1592, 400)]
    b = [(x, y, w, h) for y, h in rows for x in (L, R)]
    art = []
    for i, p in enumerate(b[:2]):
        art.append(bg(p, "url(#kis)" if i == 0 else "url(#cov)") + netting(p[0], p[0] + w, 290, 380, False) + skeeter(p[0] + 330, 206, .23, i == 1, "rest"))
    for i, p in enumerate(b[2:4]):
        cx, cy = p[0] + 290, 690
        art.append(bg(p, "url(#kis)" if i == 0 else "url(#cov)") + membrane(p[0], p[0] + w, cy - 100, 200, [(cx - 225, cx + 225)]) + gate(cx, cy, False, "LF"[i])
                   + ions([(cx - 170 + k * 62, 452 + (k % 2) * 34) for k in range(6)]) + gold(p[0] + 540, 764, 15, 68))
    k, c = b[4], b[5]
    cx, cy = k[0] + 280, 1240
    flow = ions([(cx - 6, 1010), (cx + 8, 1068), (cx - 4, 1128), (cx + 4, 1190), (cx - 6, 1252), (cx + 6, 1316), (cx - 24, 1384), (cx + 34, 1410), (cx - 90, 1440), (cx + 94, 1470), (cx, 1480), (cx - 170, 1500), (cx + 176, 1520)], 27)
    art.append(bg(k, "url(#kis)") + membrane(k[0], k[0] + w, cy - 100, 200, [(cx - 225, cx + 225)]) + gate(cx, cy, True, "L") + gold(cx + 142, cy + 26, 21, 82) + flow
               + p9.zap((60, 1500), (240, 1420), 20, 15) + p9.zap((640, 1540), (480, 1440), 20, 15))
    cx = c[0] + 260
    art.append(bg(c, "url(#cov)") + membrane(c[0], c[0] + w, cy - 100, 200, [(cx - 225, cx + 225)]) + gate(cx, cy, False, "F")
               + ions([(cx - 150 + j * 60, 1000 + (j % 2) * 30) for j in range(6)], 27) + p9.star(cx + 142, cy + 26, 40, 106, 11, "#fff3b0", 6, 1) + residue(cx + 82, cy + 22, "F", 1.25)
               + arrow(bez((cx + 190, cy + 70), (cx + 260, cy + 120), (cx + 284, cy + 130), (cx + 280, cy + 150)), "#ffd23c") + gold(cx + 196, cy + 228, 18, 12))
    art.append(bg(b[6], "url(#kis)") + "".join(p9.zap((x, 1600), (x + d, 1985), 30, 17) for x, d in ((120, 70), (330, -50), (560, 40))) + skeeter(300, 1770, .3, False, "fly", 6, 152))
    art.append(bg(b[7], "url(#cov)") + p9.star(970, 1770, 150, 330, 16, "#c0392b", 9, .7) + skeeter(950, 1775, .3, True))
    let = (CAP(66, 62, ["Kisumu: raised in a lab"], 30, "#bff3ea") + CAP(688, 62, ["Cové: born in the wild"], 30, "#ffc7b8")
           + CAP(66, 834, ["Every nerve has gates."], 30) + CAP(688, 834, ["One part has changed."], 30)
           + CAP(66, 1512, ["The key jams the gate open."], 30) + CAP(688, 1512, ["The key can't get a grip."], 30)
           + SFX(176, 1046, "KLAK", 84, -8, "#ffffff", "#138a86") + SFX(1120, 1130, "KLANG", 78, 7, "#fff3b0", "#c62f22")
           + SFX(500, 1704, "100%", 92, -5, "#ffffff", "#138a86") + tag(478, 1744, "killed, 3-minute test") + SFX(1120, 1704, "12%", 92, -5, "#ffffff", "#c62f22") + tag(1100, 1744, "killed, 3-minute test")
           + CAP(66, 1914, ["Her nerves burn out."], 30) + CAP(688, 1914, ["Her nerves stay calm."], 30))
    notes = [("Row 1. Same net, two mosquitoes", "Kisumu on the left, Cové on the right. Each keeps her color all the way down, so the reader compares them in pairs."),
             ("Row 2. The gate, closed", "Coiled helices pinch the bottom shut. Sparks crowd above. The gold key drifts in. Position 1014 glows: a small fork or a bulky ring."),
             ("Row 3. The clash", "Left: the gold key wedges beside the helix, the gate can't close, and sparks flood in. Right: the ring crowds the pocket, the key bounces off, and the gate shuts."),
             ("Row 4. The outcome", "Kisumu's nerves fire nonstop and she falls. Cové flies on. The numbers are real results with the old net.")]
    return "The gate", "Mirror columns: two locks, one key. The reader solves the puzzle by spotting what differs.", b, art, let, notes, [(350, 200), (960, 200), (350, 640), (960, 640), (350, 1240), (960, 1240), (350, 1780), (960, 1780)]


def sheet2():
    """Cove's second defense: the cutter."""
    b = [(48, 48, 1224, 420), (48, 488, 1224, 860), (48, 1368, 602, 624), (670, 1368, 602, 624)]
    a1 = bg(b[0], "url(#cov)") + membrane(48, 1290, 372, 60)
    for i in range(7):
        a1 += cutter(140 + i * 176, 280 + (i % 2) * 24, .28, True, True)
    a1 += gold(300, 128, 11, 12) + gold(640, 158, 12, -10) + gold(1010, 122, 11, 18)
    cx, cy = 660, 930
    a2 = bg(b[1], "url(#deep)")
    for i in range(28):
        t = i / 28 * math.tau
        a2 += poly([(cx + math.cos(t) * 420, cy + math.sin(t) * 380), (cx + math.cos(t - .03) * 1000, cy + math.sin(t - .03) * 1000), (cx + math.cos(t + .03) * 1000, cy + math.sin(t + .03) * 1000)], "#0d0620", 'opacity=".6"')
    a2 += cutter(cx, cy, 1.24) + arrow(bez((850, 612), (812, 588), (744, 600), (718, 664)), "#ffd23c") + gold(cx + 6, cy - 36, 25, 10) + ball(cx, cy + 62, 24, "ox")
    a3 = bg(b[2], "url(#cov)") + p9.star(349, 1690, 150, 330, 16, "#ff6a2a", 3, 1) + p9.star(349, 1690, 90, 210, 14, "#fff3b0", 8, 1) + gold(372, 1640, 26, -6, False, True) + heme(349, 1862, 96)
    a4 = bg(b[3], "url(#cov)") + gold(990, 1590, 23, 24, True) + gold(860, 1800, 15, -30, True) + gold(1130, 1830, 15, 60, True) + cutter(1190, 1440, .3, True, True)
    let = (CAP(70, 66, ["Cové has another trick: cutters."], 34)
           + CAP(70, 508, ["At its heart, a blade of fire."], 34)
           + SFX(349, 1480, "SSSNAP", 96, -6, "#ffffff", "#c62f22") + CAP(66, 1930, ["Gold goes in."], 30) + CAP(690, 1930, ["Ash comes out."], 30))
    notes = [("1. Wide. A forest of cutters", "Rows of enzymes stud a membrane inside Cové's cells. Gold molecules drift in. Kisumu has far fewer."),
             ("2. Big reveal. One cutter, cut open", "A knot of coils around a dark pocket. A flat glowing plate waits at the bottom with an iron atom in the center. The gold is pulled in."),
             ("3. Close. The strike", "Iron hands the gold an oxygen atom. A flash. This is the enzyme's real trick."),
             ("4. Close. What's left", "The gold turns gray and drifts apart. More of it is already going in.")]
    return "The cutter", "One huge machine in the middle. Glow only at the iron heart, so the eye falls into the pocket.", b, [a1, a2, a3, a4], let, notes, [(300, 130), (1010, 130), (716, 640), (660, 1040), (349, 1690), (990, 1600)]


def sheet3():
    """The blue thread: the cutter arms it."""
    b = [(48, 48, 602, 420), (670, 48, 602, 420), (48, 488, 1224, 640), (48, 1148, 500, 844), (568, 1148, 704, 844)]
    a = []
    for i, p in enumerate(b[:2]):
        cx, cy = p[0] + 210, 270
        a.append(bg(p, "url(#kis)" if i == 0 else "url(#cov)") + f'<g transform="translate({cx} {cy}) scale(.72)">{membrane(-300, 560, -100, 200, [(-225, 225)])}{gate(0, 0, False, "LF"[i])}</g>'
                 + arrow(bez((p[0] + 470, 90), (p[0] + 540, 160), (p[0] + 540, 300), (p[0] + 470, 410)), "#8fd4ff") + blue(p[0] + 500, 236, 21, rot=-20))
    cx, cy = 660, 830
    a3 = bg(b[2], "url(#deep)") + cutter(cx, cy, .98) + blue(cx + 34, cy - 40, 30, rot=0) + arrow(bez((820, 606), (786, 580), (724, 590), (704, 642)), "#8fd4ff")
    for x, f in ((190, 0), (1130, 1)):
        a3 += gold(x, 700 + f * 90, 13, 30 - f * 70, True)
    a4 = bg(b[3], "url(#deep)") + p9.star(298, 1580, 130, 300, 15, "#ff6a2a", 5, 1.1) + p9.star(298, 1560, 80, 190, 13, "#fff3b0", 7, 1) + blue(330, 1480, 34, False, False) + p9.loose_cap(326, 1610, 34, 18) + heme(298, 1850, 92)
    x, y = 930, 1580
    a5 = bg(b[4], "url(#bluedeep)") + p9.star(x, y, 270, 470, 20, "#1b62da", 1, 1.05) + p9.krackle(x, y, 230, 330, 22, 6) + p9.star(x, y, 190, 340, 16, "#8fe0ff", 2, 1.05) + p9.star(x, y, 130, 240, 14, "#ffffff", 3, 1) + blue(x + 50, y + 10, 45, False, True, -8)
    let = (CAP(66, 66, ["Blue ignores the gate."], 30, "#bff3ea") + CAP(688, 66, ["The mutation can't help."], 30, "#ffc7b8")
           + CAP(70, 508, ["The cutter does what it always does."], 34) + tag(660, 1108, "Night: the cutters run at full speed")
           + SFX(298, 1270, "SNIK", 124, -8, "#ffffff", "#c62f22") + CAP(62, 1934, ["It cuts off the safety cap."], 25)
           + SFX(925, 1290, "VMMMM", 128, -4, "#ffffff", "#1d6cf0") + CAP(586, 1872, ["She didn't destroy the poison.", "She built it."], 32))
    notes = [("1 and 2. Same gate, wrong puzzle", "The blue molecule passes both gates without touching them. L or F no longer matters."),
             ("3. The cutter again", "Same framing as the last page, so the reader expects blue to be destroyed. Gray gold ash floats at the sides."),
             ("4. The cut", "The iron plate clips off the small gray tail. That tail was the safety cap."),
             ("5. The reversal", "The same molecule, minus its cap, blazes. Its new name is tralopyril. Her best defense has just armed it.")]
    return "The trap", "Repeat the last page's framing, then break the pattern. The surprise comes from the reader's own prediction.", b, a + [a3, a4, a5], let, notes, [(540, 240), (1170, 240), (704, 600), (660, 920), (298, 1590), (930, 1580), (900, 1900)]


def sheet4():
    """The dam: protons, the rotor, and the leak."""
    b = [(48, 48, 1224, 640), (48, 708, 1224, 480), (48, 1208, 1224, 400), (48, 1628, 602, 364), (670, 1628, 602, 364)]
    y, h = 300, 110
    a1 = bg(b[0], "url(#bluedeep)") + membrane(48, 1290, y, h, [(240, 440), (560, 800), (900, 1130)], "#ffb48a", "#a04a3a")
    a1 += protons(scatter(4, 62, 80, 1240, 90, 262, 52)) + "".join(rotor(x, y, h, True, .84) for x in (330, 670, 1005))
    for x in (330, 670, 1005):
        for k, (dx, dy) in enumerate(((150, 210), (176, 290), (-160, 250))):
            a1 += p9.star(x + dx, y + dy, 15, 38, 8, "#fff3b0", x + k, 1)
    y = 900
    a2 = bg(b[1], "url(#bluedeep)") + membrane(48, 1290, y, h, [], "#ffb48a", "#a04a3a") + protons(scatter(5, 30, 80, 1240, 800, 868, 50))
    a2 += blue(270, 796, 25, False, True, 0, True) + blue(660, 948, 25, False, True, 0, True) + blue(1060, 1098, 25, False, True) + protons([(1216, 1150), (900, 1150), (760, 1140), (1230, 1060)])
    a2 += arrow(bez((370, 856), (430, 880), (480, 900), (520, 926)), "#8fe0ff") + arrow(bez((770, 990), (830, 1010), (880, 1030), (920, 1062)), "#8fe0ff")
    y = 1330
    a3 = bg(b[2], "#17142b") + membrane(48, 1290, y, 90, [(240, 440), (560, 800), (900, 1130)], "#77707c", "#3f3a48") + "".join(rotor(x, y, 90, False, .8) for x in (330, 670, 1005)) + protons(scatter(6, 9, 90, 1230, 1240, 1290, 80) + scatter(7, 9, 90, 230, 1460, 1580, 60) + scatter(8, 6, 1130, 1240, 1450, 1580, 60), 20)
    a3 += blue(500, 1500, 17, False, True) + blue(850, 1520, 17, False, True)
    a4 = bg(b[3], "url(#kis)") + netting(48, 650, 1900, 1992, True) + skeeter(300, 1770, .25, False, "fly", 0, 158)
    a5 = bg(b[4], "url(#cov)") + netting(670, 1272, 1900, 1992, True) + skeeter(920, 1770, .25, True, "fly", 1, 150)
    let = (CAP(70, 634, ["Every cell runs on a dam. Pressure turns the rotors."], 27) + tag(1160, 88, "pressure") + tag(1170, 668, "power")
           + CAP(70, 1078, ["Blue leaks the pressure", "straight through the wall."], 30) + tag(270, 1054, "1. Grab") + tag(660, 1060, "2. Slip through") + tag(1070, 1174, "3. Drop, go back")
           + SFX(1040, 1292, "vmm… mm…", 62, 0, "#c9cde8", "#4a4c5e") + CAP(70, 1226, ["No pressure. No power."], 34)
           + SFX(500, 1736, "94%+", 78, -5, "#ffffff", "#138a86") + tag(478, 1778, "killed, overnight test") + SFX(1120, 1736, "82%", 86, -5, "#ffffff", "#c62f22") + tag(1100, 1778, "killed, overnight test")
           + CAP(178, 1920, ["1014F guards her nerves. It can't guard her power."], 28))
    notes = [("1. Wide. The dam", "Protons pile up above a wall. They can only fall through the rotors, which spin and throw off sparks of energy. The rotor is a real machine in every cell."),
             ("2. Three beats in one panel. The leak", "Armed blue molecules pick up a proton, slip through the wall, drop it and return. No explosion: a quiet, unstoppable leak."),
             ("3. Same framing as panel 1, drained", "Protons are level on both sides. The rotors stop. Color drains from the page."),
             ("4 and 5. Both fall", "Kisumu and Cové are side by side again, with the same fate. These are real overnight results with the new net.")]
    return "The dam", "Same shot twice: full, then drained. The horror is stillness, not a blast.", b, [a1, a2, a3, a4, a5], let, notes, [(660, 180), (670, 560), (270, 820), (660, 950), (1060, 1100), (670, 1370), (300, 1780), (940, 1780)]


def wrap(text, n):
    lines, line = [], ""
    for word in text.split():
        if line and len(line) + 1 + len(word) > n:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    return lines + [line]


def render(code, sheet):
    title, idea, boxes, arts, let, notes, eye = sheet
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W + NOTES} {H}" width="{W + NOTES}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{DEFS}<rect width="{W + NOTES}" height="{H}" fill="#fbfaf5"/><rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, ((x, y, w, h), art) in enumerate(zip(boxes, arts)):
        o.append(f'<clipPath id="m{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#m{i})">{art}</g><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="9"/>')
    o.append(let)
    d = "M" + " L".join(f"{a},{b}" for a, b in eye)
    o.append(f'<path d="{d}" fill="none" stroke="none"/><path d="{d}" fill="none" stroke="#e2362b" stroke-width="5" stroke-dasharray="17 15" opacity=".8"/>')
    y = 78

    def put(text, size, n, weight, fill, gap):
        nonlocal y
        for line in wrap(text, n):
            o.append(f'<text x="{W + 44}" y="{y:.0f}" font-family="Helvetica, Arial" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(line)}</text>')
            y += size * 1.3
        y += gap

    put(f"MECHANISM {code}. {title}", 42, 32, "800", INK, 12)
    put(f"Composition: {idea}", 27, 54, "700", "#a3271f", 26)
    for head, body in notes:
        put(head, 29, 48, "800", INK, 2)
        put(body, 26, 58, "400", INK, 24)
    put("Red dashes = eye path. Shapes follow the real molecules, simplified.", 22, 68, "400", "#666", 0)
    return "".join(o) + "</svg>"


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for code, fn in zip("ABCD", (sheet1, sheet2, sheet3, sheet4)):
        f = out / f"mechanism-{code.lower()}.svg"
        f.write_text(render(code, fn()))
        print(f)
