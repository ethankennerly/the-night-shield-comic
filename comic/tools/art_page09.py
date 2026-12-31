"""Finished art, page 9: The trap. Usage: python3 art_page09.py OUT.svg

The molecule is drawn from chlorfenapyr's real structure. The Armorers (P450
enzymes) knock off its N-ethoxymethyl "cap", which is what arms it.
"""
import math
import random
import sys
from pathlib import Path

import art_page04 as p4
from ink import INK, bez, brush, feather, halftone, letters, poly, villain_balloon

W, H = 1320, 2040
rnd = random.Random(9)

PANELS = [
    [(48, 48), (1272, 48), (1272, 428), (48, 488)],
    [(48, 512), (480, 490), (420, 996), (48, 1016)],
    [(504, 488), (1272, 452), (1272, 952), (444, 994)],
    [(0, 1040), (1320, 976), (1320, 1600), (0, 1664)],
    [(48, 1690), (1272, 1630), (1272, 1992), (48, 1992)],
]

DEFS = f'''<defs>
<linearGradient id="night9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1236"/><stop offset="1" stop-color="#3a4f9a"/></linearGradient>
<radialGradient id="cell" cx=".5" cy=".55" r=".8"><stop offset="0" stop-color="#a23a5e"/><stop offset=".5" stop-color="#571c4c"/><stop offset="1" stop-color="#1b0a26"/></radialGradient>
<radialGradient id="blast"><stop offset="0" stop-color="#ffffff"/><stop offset=".22" stop-color="#d4f3ff"/><stop offset=".5" stop-color="#46b4ff"/><stop offset=".8" stop-color="#1650c8"/><stop offset="1" stop-color="#0a1650"/></radialGradient>
<radialGradient id="ballDull" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#b9cbd8"/><stop offset=".5" stop-color="#54728e"/><stop offset="1" stop-color="#1d2c44"/></radialGradient>
<radialGradient id="ballHot" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#8fe0ff"/><stop offset="1" stop-color="#1878e8"/></radialGradient>
<linearGradient id="steel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2694a"/><stop offset=".4" stop-color="#8e2734"/><stop offset="1" stop-color="#2c0c1e"/></linearGradient>
<linearGradient id="steelB" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#6d1f3a"/><stop offset=".55" stop-color="#3a1234"/><stop offset="1" stop-color="#120718"/></linearGradient>
<linearGradient id="iron" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#d9dbe6"/><stop offset=".45" stop-color="#757a94"/><stop offset="1" stop-color="#272a40"/></linearGradient>
<radialGradient id="heme"><stop offset="0" stop-color="#fff6cf"/><stop offset=".45" stop-color="#ffb13a"/><stop offset="1" stop-color="#e2401c"/></radialGradient>
<radialGradient id="mitoOn" cx=".45" cy=".35" r=".8"><stop offset="0" stop-color="#fff0b0"/><stop offset=".5" stop-color="#ffa52e"/><stop offset="1" stop-color="#c23c16"/></radialGradient>
<radialGradient id="mitoOff" cx=".45" cy=".35" r=".8"><stop offset="0" stop-color="#4a3a5c"/><stop offset="1" stop-color="#17101f"/></radialGradient>
<linearGradient id="husk" x1="0" x2="1"><stop offset="0" stop-color="#7a2a2c"/><stop offset=".45" stop-color="#34162e"/><stop offset="1" stop-color="#1a1230"/></linearGradient>
<filter id="g9" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="14"/></filter>
{halftone("dot9", "#12061c", 13, 4)}{halftone("dot9b", "#ffffff", 16, 3.4)}
</defs>'''


def zap(p, q, jag, w, color="#ffd23c", core="#fffbe0", n=9):
    """Jagged lightning: dark edge, color, hot core."""
    pts = [p]
    dx, dy = q[0] - p[0], q[1] - p[1]
    d = math.hypot(dx, dy)
    for i in range(1, n):
        t, k = i / n, (1 if i % 2 else -1) * jag * rnd.uniform(.5, 1)
        pts.append((p[0] + dx * t - dy / d * k, p[1] + dy * t + dx / d * k))
    pts.append(q)
    return brush(pts, w + 12, 7) + brush(pts, w, 2.5, color) + brush(pts, w * .4, 1, core)


# ---------- the molecule ----------
def molecule(cx, cy, s, capped=True, hot=False, rot=0):
    fill = "url(#ballHot)" if hot else "url(#ballDull)"
    bond = "#e9fbff" if hot else "#8aa2b8"

    def at(deg, d, ox=0, oy=0):
        a = math.radians(deg)
        return ox + math.cos(a) * d * s, oy + math.sin(a) * d * s

    ring = {n: at(a, 1) for n, a in (("N1", 90), ("C2", 162), ("C3", 234), ("C4", 306), ("C5", 18))}
    atoms = {**{k: (*v, .42) for k, v in ring.items()}}
    bonds = [("N1", "C2"), ("C2", "C3"), ("C3", "C4"), ("C4", "C5"), ("C5", "N1")]
    hx, hy = at(162, 3.05)  # chlorophenyl ring on C2
    for i in range(6):
        atoms[f"P{i}"] = (*at(162 + 60 * i, 1, hx, hy), .38)
        bonds.append((f"P{i}", f"P{(i + 1) % 6}"))
    bonds.append(("C2", "P3"))
    atoms["CL"] = (*at(162, 5.15), .56)
    bonds.append(("P0", "CL"))
    atoms["CX"], atoms["NX"] = (*at(234, 2.05), .36), (*at(234, 2.95), .42)  # nitrile
    bonds += [("C3", "CX"), ("CX", "NX")]
    atoms["BR"] = (*at(306, 2.35), .72)
    bonds.append(("C4", "BR"))
    fx, fy = at(18, 2.15)  # CF3
    atoms["CF"] = (fx, fy, .38)
    bonds.append(("C5", "CF"))
    for i, a in enumerate((-62, 18, 98)):
        atoms[f"F{i}"] = (*at(a, .95, fx, fy), .4)
        bonds.append(("CF", f"F{i}"))
    if capped:
        a = at(90, 2)
        b = at(40, 1, *a)
        c = at(100, 1, *b)
        d = at(40, 1, *c)
        for k, p in zip(("K1", "K2", "K3", "K4"), (a, b, c, d)):
            atoms[k] = (*p, .4)
        bonds += [("N1", "K1"), ("K1", "K2"), ("K2", "K3"), ("K3", "K4")]
    out = []
    for w, color in ((.34, INK), (.17, bond)):
        for p, q in bonds:
            (x0, y0, _), (x1, y1, _) = atoms[p], atoms[q]
            out.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{color}" stroke-width="{w * s:.1f}" stroke-linecap="round"/>')
    for k, (x, y, r) in atoms.items():
        f = "url(#iron)" if k[0] == "K" else fill
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r * s:.1f}" fill="{f}" stroke="{INK}" stroke-width="{max(3, s * .08):.1f}"/>'
                   f'<ellipse cx="{x - r * s * .32:.1f}" cy="{y - r * s * .38:.1f}" rx="{r * s * .24:.1f}" ry="{r * s * .15:.1f}" fill="#fff" opacity=".85"/>')
    return f'<g transform="translate({cx} {cy}) rotate({rot})">{"".join(out)}</g>'


def loose_cap(x, y, s, rot):
    pts = [(0, 0), (.77, .64), (.6, 1.62), (1.37, 2.26)]
    line = " ".join(f"{a * s:.1f},{b * s:.1f}" for a, b in pts)
    return (f'<g transform="translate({x} {y}) rotate({rot})"><polyline points="{line}" fill="none" stroke="{INK}" stroke-width="{s * .34}"/><polyline points="{line}" fill="none" stroke="#c9d3e0" stroke-width="{s * .17}"/>'
            + "".join(f'<circle cx="{a * s:.1f}" cy="{b * s:.1f}" r="{s * .4:.1f}" fill="url(#iron)" stroke="{INK}" stroke-width="5"/>' for a, b in pts) + "</g>")


# ---------- The Armorers ----------
def plate(p, q, w0, w1, rim, fill="url(#steel)"):
    dx, dy = q[0] - p[0], q[1] - p[1]
    c = bez(p, (p[0] + dx * .3, p[1] + dy * .3), (p[0] + dx * .7, p[1] + dy * .7), q, 14)
    d = math.hypot(dx, dy)
    nx, ny = -dy / d, dx / d
    lit = [(x - nx * w0 * .3, y - ny * w0 * .3) for x, y in c[1:-1]]
    dark = [(x + nx * w0 * .22, y + ny * w0 * .22) for x, y in c]
    return (brush(c, w0 + 14, w1 + 14, INK, 16) + brush(c, w0, w1, fill, 14) + brush(dark, w0 * .4, w1 * .4, "#1c0918", 9, 'opacity=".75"')
            + brush(lit, 3, 2, rim, 7) + feather(dark, w0 * .42, -1, 1, 5))


def armorer(pose="swing", rim="#ffb45e", flip=False):
    """Hulking insect knight. Origin at the hips, facing right, about 560 tall."""
    a = []
    if pose == "swing":
        legs = [((-34, 0), (-108, 112), (-140, 262)), ((36, 0), (112, 92), (108, 262))]
        arms = [((-96, -176), (24, -92), (168, -132)), ((104, -180), (214, -224), (250, -150))]
        hammer = ((96, -98), (318, -186), -22)
    else:  # thrown back
        legs = [((-34, 0), (60, 96), (30, 232)), ((36, 0), (150, 34), (232, 142))]
        arms = [((-100, -176), (-220, -236), (-250, -372)), ((104, -180), (232, -232), (330, -330))]
        hammer = None

    def limb(j, w):
        return plate(j[0], j[1], w, w * .78, rim) + plate(j[1], j[2], w * .86, w * .62, rim) + (
            f'<circle cx="{j[1][0]}" cy="{j[1][1]}" r="{w * .5}" fill="url(#iron)" stroke="{INK}" stroke-width="7"/><circle cx="{j[1][0] - 5}" cy="{j[1][1] - 6}" r="{w * .16}" fill="#fff" opacity=".7"/>')

    def boot(j):
        x, y = j[2]
        return f'<path d="M{x - 38},{y - 26} L{x + 26},{y - 28} L{x + 76},{y + 16} L{x + 74},{y + 32} L{x - 44},{y + 32}Z" fill="url(#steelB)" stroke="{INK}" stroke-width="8"/><path d="M{x - 30},{y - 16} L{x + 22},{y - 18} L{x + 58},{y + 12}" fill="none" stroke="{rim}" stroke-width="5"/>'

    a += [limb(legs[0], 62), boot(legs[0]), limb(arms[0], 52), limb(legs[1], 68), boot(legs[1])]
    # torso
    a.append(f'<path d="M-104,-200 L104,-206 L88,-84 L58,24 L-54,24 L-84,-80Z" fill="url(#steel)" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    a.append('<path d="M20,-204 L104,-206 L88,-84 L58,24 L6,24 C46,-50 52,-130 20,-204Z" fill="#1c0918" opacity=".62"/>')
    for y, w in ((-66, 74), (-36, 64), (-8, 56)):
        a.append(brush(bez((-w, y - 6), (-20, y + 12), (20, y + 12), (w, y - 6)), 4, 4, INK, 7) + brush(bez((-w + 8, y + 5), (-30, y + 19), (-10, y + 21), (0, y + 21)), 2, 1, rim, 4))
    a.append(feather(bez((92, -190), (84, -120), (74, -60), (52, 14)), 54, 1, 1, 7))
    a.append(brush(bez((-96, -192), (-90, -140), (-80, -90), (-72, -60)), 3, 3, rim, 8))
    a.append(f'<circle cy="-128" r="52" fill="#ff9a2e" filter="url(#g9)" opacity=".9"/><circle cy="-128" r="33" fill="url(#heme)" stroke="{INK}" stroke-width="8"/>'
             f'<text y="-116" transform="scale({-1 if flip else 1} 1)" font-family="Impact, sans-serif" font-size="32" text-anchor="middle" fill="#6a1408">Fe</text>')
    a.append(f'<path d="M-62,14 L64,14 L52,58 L0,82 L-50,58Z" fill="url(#steelB)" stroke="{INK}" stroke-width="8"/>')
    # helmet: beetle jaw, glowing slit
    a.append(f'<path d="M-22,-306 C-60,-372 -96,-384 -134,-370 C-100,-364 -80,-340 -62,-288Z M34,-310 C60,-388 100,-404 142,-388 C104,-380 86,-350 70,-290Z" fill="url(#steelB)" stroke="{INK}" stroke-width="7"/>')
    a.append(f'<path d="M-58,-236 C-72,-306 -34,-340 8,-342 C58,-342 86,-304 78,-242 L62,-204 L22,-186 L-32,-196Z" fill="url(#steel)" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>')
    a.append('<path d="M22,-341 C62,-338 86,-304 78,-242 L62,-204 L36,-192 C58,-240 56,-300 22,-341Z" fill="#1c0918" opacity=".6"/>')
    a.append(f'<path d="M-34,-268 L16,-254 L76,-276 L68,-248 L18,-230 L-30,-244Z" fill="{INK}"/><path d="M-22,-258 L14,-246 L12,-240 L-20,-248Z M24,-246 L66,-264 L62,-254 L26,-240Z" fill="#ffe08a"/>')
    a.append(brush(bez((-50, -250), (-58, -300), (-30, -328), (6, -332)), 3, 2, rim, 9))
    for x in (-20, -4, 12, 28, 44):
        a.append(f'<path d="M{x},-222 l5,24" stroke="{INK}" stroke-width="5"/>')
    if hammer:
        (hx, hy), (kx, ky), ang = hammer
        a.append(brush(bez((hx, hy), (hx + 60, hy - 24), (kx - 60, ky + 24), (kx, ky)), 26, 26) + brush(bez((hx, hy), (hx + 60, hy - 24), (kx - 60, ky + 24), (kx, ky)), 13, 13, "#b07a45"))
        a.append(hammerhead(kx, ky, ang))
    a.append(limb(arms[1], 58))
    for j in arms:
        x, y = j[2]
        a.append(f'<rect x="{x - 30}" y="{y - 28}" width="60" height="54" rx="17" fill="url(#steelB)" stroke="{INK}" stroke-width="8"/>' + "".join(f'<path d="M{x - 14 + k * 14},{y - 24} v28" stroke="{INK}" stroke-width="4"/>' for k in range(3)))
    for sx, k in ((-112, 1), (116, 1)):  # pauldrons last, on top
        a.append(f'<path d="M{sx - 62},-160 C{sx - 70},-226 {sx - 26},-252 {sx + 6},-250 C{sx + 52},-248 {sx + 74},-204 {sx + 62},-156 C{sx + 30},-178 {sx - 28},-180 {sx - 62},-160Z" fill="url(#steel)" stroke="{INK}" stroke-width="9"/>'
                 + brush(bez((sx - 52, -180), (sx - 46, -226), (sx - 16, -240), (sx + 14, -238)), 3, 2, rim, 9)
                 + brush(bez((sx - 60, -178), (sx - 20, -206), (sx + 30, -204), (sx + 62, -176)), 4, 4, INK, 6)
                 + feather(bez((sx + 58, -168), (sx + 64, -200), (sx + 46, -236), (sx + 12, -246)), 40, -1, 2, 6))
        a.append(f'<path d="M{sx - 12},-248 L{sx + 2},-300 L{sx + 20},-246Z" fill="url(#iron)" stroke="{INK}" stroke-width="7"/>')
    return "".join(a)


def hammerhead(x, y, ang):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><path d="M-30,-78 L30,-78 L44,-56 L44,56 L30,78 L-30,78 L-44,56 L-44,-56Z" fill="url(#iron)" stroke="{INK}" stroke-width="10"/>'
            f'<path d="M10,-74 L28,-74 L40,-54 L40,54 L28,74 L10,74Z" fill="#15162a" opacity=".5"/><path d="M-34,-50 L-34,50" stroke="#fff" stroke-width="6" opacity=".8"/><path d="M-44,-32 h88 M-44,32 h88" stroke="{INK}" stroke-width="6"/></g>')


# ---------- scenery ----------
def mito(x, y, rx, ry, on, rot=0):
    fold = "M" + " L".join(f"{-rx * .78 + rx * 1.56 * i / 40:.1f},{math.sin(i / 40 * math.pi * 7) * ry * .55:.1f}" for i in range(41))
    glow = f'<ellipse rx="{rx * 1.25}" ry="{ry * 1.4}" fill="#ff9a2e" filter="url(#g9)" opacity=".75"/>' if on else ""
    return (f'<g transform="translate({x} {y}) rotate({rot})">{glow}<ellipse rx="{rx}" ry="{ry}" fill="url(#{"mitoOn" if on else "mitoOff"})" stroke="{INK}" stroke-width="9"/>'
            f'<path d="{fold}" fill="none" stroke="{INK}" stroke-width="{ry * .3:.1f}" stroke-linejoin="round"/><path d="{fold}" fill="none" stroke="{"#fff6cf" if on else "#6a5880"}" stroke-width="{ry * .15:.1f}" stroke-linejoin="round"/>'
            f'<path d="M{-rx * .7:.1f},{-ry * .55:.1f} Q0,{-ry * 1.12:.1f} {rx * .6:.1f},{-ry * .62:.1f}" fill="none" stroke="#fff" stroke-width="5" opacity="{.8 if on else .22}"/></g>')


def cell_scene(x, y, w, h, seed):
    r = random.Random(seed)
    a = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#cell)"/>']
    for i in range(6):  # membranes hung like curtains
        y0 = y + h * (.05 + i * .17)
        c = bez((x - 20, y0 + r.randint(-30, 30)), (x + w * .3, y0 + r.randint(-70, 50)), (x + w * .7, y0 + r.randint(-50, 70)), (x + w + 20, y0 + r.randint(-30, 30)))
        a.append(brush(c, 8, 8, "#2a0f33", 16, 'opacity=".75"') + brush([(px, py - 7) for px, py in c], 2, 2, "#e0708a", 4, 'opacity=".5"'))
    for _ in range(26):
        a.append(f'<circle cx="{x + r.random() * w:.0f}" cy="{y + r.random() * h:.0f}" r="{r.uniform(3, 13):.1f}" fill="#e78aa0" opacity="{r.uniform(.15, .5):.2f}"/>')
    a.append(f'<rect x="{x}" y="{y + h * .5}" width="{w}" height="{h * .5}" fill="url(#dot9)" opacity=".55"/>')
    return "".join(a)


def krackle(cx, cy, r0, r1, n, seed):
    r, a = random.Random(seed), []
    for _ in range(n):
        t, d = r.random() * math.tau, r.uniform(r0, r1)
        x, y = cx + math.cos(t) * d * 1.5, cy + math.sin(t) * d * .72
        for _ in range(5):
            a.append(f'<circle cx="{x + r.uniform(-34, 34):.0f}" cy="{y + r.uniform(-24, 24):.0f}" r="{r.uniform(4, 21):.1f}" fill="#070a26"/>')
    return "".join(a)


def star(cx, cy, r0, r1, n, fill, seed, sq=.62):
    r = random.Random(seed)
    pts = []
    for i in range(2 * n):
        d = r1 * r.uniform(.78, 1.15) if i % 2 else r0 * r.uniform(.9, 1.1)
        pts.append((cx + math.cos(i * math.pi / n) * d, cy + math.sin(i * math.pi / n) * d * sq))
    return poly(pts, fill, f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"')


def caption(x, y, lines, size, fill="#ffe27a"):
    w = max(map(len, lines)) * size * .66 + size * 1.3
    h = len(lines) * size * 1.12 + size * .75
    return (f'<rect x="{x + 7}" y="{y + 8}" width="{w}" height="{h:.0f}" fill="{INK}"/><rect x="{x}" y="{y}" width="{w}" height="{h:.0f}" fill="{fill}" stroke="{INK}" stroke-width="6"/>'
            + letters(x + w / 2, y + size * 1.2, lines, size))


def sfx(x, y, text, size, rot, fill, edge):
    base = f'x="{x}" y="{y}" text-anchor="middle" font-family="Impact, Anton, sans-serif" font-size="{size}" font-style="italic" letter-spacing="4"'
    return (f'<g transform="rotate({rot} {x} {y})"><text {base} fill="{INK}" stroke="{INK}" stroke-width="{size * .16:.0f}" stroke-linejoin="round" transform="translate({size * .05:.0f} {size * .06:.0f})">{text}</text>'
            f'<text {base} fill="{edge}" stroke="{edge}" stroke-width="{size * .1:.0f}" stroke-linejoin="round">{text}</text><text {base} fill="{fill}" stroke="{fill}" stroke-width="{size * .02:.1f}">{text}</text></g>')


# ---------- panels ----------
def panel1():
    a = ['<rect width="1320" height="520" fill="url(#night9)"/><circle cx="1010" cy="150" r="118" fill="#f6efcf"/><circle cx="975" cy="120" r="20" fill="#d9d0a8"/><circle cx="1050" cy="190" r="28" fill="#d9d0a8"/>']
    for i in range(-14, 15):  # net roof in perspective
        c = "#4fb8ff" if i % 2 else "#ffcb45"
        a.append(brush([(620 + i * 46, 318), (620 + i * 128, 520)], 5, 12) + brush([(620 + i * 46, 318), (620 + i * 128, 520)], 2, 5.5, c))
    for i in range(8):
        y, c = 318 + 26 * i + i * i * .9, "#4fb8ff" if i % 2 else "#ffcb45"
        pts = [(x, y + 6 * math.sin(x / 70 + i)) for x in range(-10, 1340, 30)]
        a.append(brush(pts, 6 + i, 6 + i) + brush(pts, 3 + i * .4, 3 + i * .4, c))
    a.append(f'<g transform="translate(338 -176) scale(.425)">{p4.resistance()}</g>')
    for p, q in (((90, 470), (512, 70)), ((250, 480), (520, 160)), ((1190, 440), (742, 70)), ((960, 450), (735, 170))):
        a.append(zap(p, q, 26, 17))
        ex = -1 if p[0] < 600 else 1  # glancing off
        a.append(zap(q, (q[0] + ex * 130, q[1] - 90), 16, 9, n=5) + star(q[0], q[1], 14, 40, 7, "#fff3b0", int(p[0]), 1))
    return "".join(a)


def panel2():
    a = [cell_scene(40, 480, 460, 550, 2)]
    a.append('<path d="M40,480 L500,480 L500,560 C380,640 200,560 40,650Z" fill="#250d30"/>' + brush(bez((40, 650), (200, 560), (380, 640), (500, 560)), 10, 10, INK, 12) + brush(bez((40, 662), (200, 572), (380, 652), (500, 572)), 4, 4, "#ff8a9e", 5))
    for i in range(5):
        a.append(brush(bez((236 + i * 14, 596), (234 + i * 12, 640), (240 + i * 9, 680), (250 + i * 6, 716)), 5, .5, "#bfe4ff", extra='opacity=".6"'))
    a.append(molecule(282, 796, 33, rot=-14))
    return "".join(a)


def panel3():
    a = [cell_scene(430, 440, 860, 570, 3)]
    for i in range(34):
        t = i / 34 * math.tau
        a.append(poly([(872 + math.cos(t) * 190, 742 + math.sin(t) * 130), (872 + math.cos(t - .035) * 700, 742 + math.sin(t - .035) * 700), (872 + math.cos(t + .035) * 700, 742 + math.sin(t + .035) * 700)], "#16081f", 'opacity=".5"'))
    a.append(f'<g transform="translate(556 896) scale(.78)">{armorer()}</g><g transform="translate(1196 886) scale(-.78 .78)">{armorer(flip=True)}</g>')
    for x in (838, 914):
        a.append(star(x, 742, 16, 52, 8, "#fff3b0", x, 1))
    a.append(molecule(884, 748, 25, rot=8))
    return "".join(a)


def panel4():
    cx, cy = 660, 1330
    a = [f'<rect y="960" width="1320" height="720" fill="#0a1650"/><ellipse cx="{cx}" cy="{cy}" rx="900" ry="480" fill="url(#blast)"/>']
    a += [star(cx, cy, 520, 860, 26, "#1b62da", 1), star(cx, cy, 380, 640, 22, "#45b2ff", 2), krackle(cx, cy, 330, 520, 44, 5), star(cx, cy, 270, 430, 18, "#c6efff", 3), star(cx, cy, 190, 300, 14, "#ffffff", 4)]
    a.append('<rect y="960" width="1320" height="720" fill="url(#dot9b)" opacity=".16"/>')
    for q in ((120, 1130), (1210, 1110), (210, 1590), (1130, 1560), (400, 1050), (960, 1600)):
        a.append(zap((cx + (q[0] - cx) * .3, cy + (q[1] - cy) * .3), q, 26, 18, "#7fdcff", "#ffffff"))
    a.append(f'<g transform="translate(150 1500) rotate(-38) scale(-.74 .74)">{armorer("thrown", "#9fe6ff", True)}</g><g transform="translate(1180 1470) rotate(36) scale(.74)">{armorer("thrown", "#9fe6ff")}</g>')
    a.append(hammerhead(330, 1130, 40) + hammerhead(1010, 1560, -60))
    a.append(sfx(660, 1200, "FWOOOM", 208, -5, "#ffffff", "#1d6cf0"))
    a.append(f'<ellipse cx="{cx}" cy="1385" rx="330" ry="150" fill="#ffffff" filter="url(#g9)" opacity=".9"/>' + molecule(cx + 40, 1385, 52, False, True, -8))
    a.append(loose_cap(706, 1496, 30, -14))
    for i in range(16):  # shards of the broken bond
        t = rnd.random() * math.tau
        x, y = 712 + math.cos(t) * rnd.uniform(30, 110), 1475 + math.sin(t) * rnd.uniform(20, 70)
        a.append(poly([(x, y), (x + rnd.uniform(6, 20), y + rnd.uniform(-10, 10)), (x + rnd.uniform(0, 10), y + rnd.uniform(8, 22))], "#fff", f'stroke="{INK}" stroke-width="3"'))
    return "".join(a)


def panel5():
    a = ['<rect x="40" y="1620" width="1240" height="390" fill="#36407e"/><circle cx="1130" cy="1700" r="70" fill="#c9cde8" opacity=".55"/><rect x="40" y="1620" width="1240" height="390" fill="url(#dot9)" opacity=".5"/>']
    for w in (((800, 1790), (640, 1700), (420, 1690), (250, 1735)), ((810, 1784), (720, 1700), (560, 1660), (420, 1668))):  # limp wings
        c = bez(*w)
        back = bez(w[3], (w[2][0] + 20, w[2][1] + 70), (w[1][0] + 30, w[1][1] + 86), (w[0][0], w[0][1] + 10))
        a.append(poly(c + back, "#b9c6ea", f'opacity=".3" stroke="{INK}" stroke-width="6"') + brush(c, 9, 4, "#0c0a1c", 4))
    for k, (hip, knee, foot) in enumerate((((730, 1890), (640, 1770), (560, 1985)), ((790, 1900), (760, 1800), (700, 1990)), ((850, 1890), (920, 1800), (900, 1990)))):
        a.append(brush([hip, knee], 17, 13) + brush([knee, foot], 13, 6) + brush([hip, knee], 6, 4, "#5a3350") + brush([knee, foot], 4, 2, "#5a3350"))
    body = "M96,1892 C180,1800 420,1770 690,1790 C740,1748 850,1752 880,1812 C894,1860 868,1908 800,1922 C740,1930 700,1920 676,1900 C440,1960 200,1950 96,1892Z"
    a.append(f'<path d="{body}" fill="url(#husk)" stroke="{INK}" stroke-width="13"/>')
    a.append(brush(bez((130, 1868), (260, 1806), (470, 1792), (680, 1802)), 3, 3, "#ff9a5a", 6))
    for i, x in enumerate((196, 306, 420, 534, 640)):
        a.append(brush(bez((x + 54, 1800), (x + 66, 1840), (x + 64, 1890), (x + 50, 1930)), 4, 4, INK, 6))
        a.append(mito(x, 1868 - i * 3, 46, 30 + (i > 0) * 5, i < 2, -4))
    a.append(mito(784, 1840, 62, 42, False, 6))
    a.append(f'<ellipse cx="926" cy="1846" rx="58" ry="54" fill="#1d1230" stroke="{INK}" stroke-width="11"/><ellipse cx="942" cy="1836" rx="37" ry="41" fill="#5c1f35" stroke="{INK}" stroke-width="6"/><path d="M914,1822 Q944,1806 974,1828 L972,1840 Q944,1824 914,1836Z" fill="#1d1230"/><circle cx="954" cy="1852" r="6" fill="#ff8a6a" opacity=".7"/>')
    a.append(brush(bez((968, 1876), (1020, 1896), (1060, 1902), (1100, 1896)), 17, 4) + brush(bez((950, 1800), (990, 1770), (1030, 1786), (1050, 1822)), 7, 2))
    return "".join(a)


def main(out):
    arts = [panel1(), panel2(), panel3(), panel4(), panel5()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="k{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#k{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9"/>')
    o.append(villain_balloon(1080, 330, 112, 66, ["Ha!"], 62, (800, 238)))
    o.append(villain_balloon(872, 556, 290, 82, ["I break every", "poison you send me."], 38, (1290, 610)))
    o.append(caption(56, 1530, ["Not this one."], 38) + caption(236, 1598, ["This one, you arm yourself."], 38))
    o.append(caption(690, 1912, ["The harder she hunts,", "the faster she falls."], 32))
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
