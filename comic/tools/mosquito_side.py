"""The Resistance, side view, facing right. Native size is about 1700 x 1500; scale to fit.

Needs art_page04.DEFS and art_page09.DEFS in the SVG. Origin is the front of the abdomen.
"""
import math
import random

import art_page04 as p4
import art_page09 as p9
from ink import INK, bez, brush, feather, normals, poly

LEGS = {
    "rest": [[(200, 110), (330, 330), (480, 450), (590, 612)], [(110, 120), (0, 330), (120, 480), (90, 622)], [(20, 90), (-260, 180), (-330, 420), (-470, 606)]],
    "fly": [[(200, 110), (400, 330), (610, 370), (760, 540)], [(110, 120), (70, 390), (-70, 520), (-30, 700)], [(20, 90), (-230, 230), (-480, 170), (-730, 300)]],
}


def wing(rot, opacity=1.0):
    return f'<g opacity="{opacity}" transform="rotate({rot} 60 -200) translate(-536 -845)">{p4.wing()}</g>'


def spike(line, half, i, h):
    """One horn on the ridge of the back, swept toward the tail."""
    (x, y), (nx, ny) = line[i], normals(line)[i]
    if ny > 0:
        nx, ny = -nx, -ny
    ang = math.degrees(math.atan2(nx, -ny))
    return p4.horn(x + nx * half[i], y + ny * half[i], ang - 24, h, h * .56)


def plates():
    """Bolted armor bands around the thorax, each lapping the next."""
    a = ['<clipPath id="hull"><path d="M-70,-30 C-90,-190 20,-290 150,-280 C290,-268 360,-160 340,-20 C322,90 230,160 110,150 C0,142 -60,80 -70,-30Z"/></clipPath><g clip-path="url(#hull)">']
    for x0, x1, bow in ((236, 300, 60), (74, 96, 10), (-34, -20, -44)):
        c = bez((x0, -310), (x0 + bow, -160), (x1 + bow, 20), (x1, 180), 18)
        far = [(x + 150, y) for x, y in c]
        a.append(poly(c + far[::-1], "url(#plate4)", 'opacity=".72"') + brush(c, 15, 15) + brush([(x + 12, y) for x, y in c], 6, 6, "#ffb06a"))
    a.append("</g>")
    return "".join(a) + "".join(p4.bolt(x, y, 17) for x, y in ((-24, 24), (106, 92), (296, 10), (120, -238), (286, -170)))


def tag():
    """A barcode label: raised in a lab."""
    bars = "".join(f'<rect x="{x}" y="-104" width="{w}" height="72" fill="{INK}"/>' for x, w in ((66, 12), (84, 6), (97, 16), (120, 6), (133, 10), (150, 5), (162, 16), (185, 7)))
    return f'<g transform="rotate(-6 130 -70)"><rect x="46" y="-126" width="168" height="116" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="11"/>{bars}</g>'


# Kisumu wears the same drawing in smooth teal
TEAL = {"url(#thorax)": "url(#thoraxK)", "url(#husk9)": "url(#huskK)", "url(#eye)": "url(#eyeK)", "url(#wing)": "url(#wingK)", "#3a1620": "#1f6a72", "#ff8a45": "#b9fff0",
        "#7c2a26": "#2f8f92", "#d0673a": "#7fe6d8", "#a2492f": "#3fa39c", "#2a0d16": "#17525a", "#1b0810": "#2b7f86", "#2a0510": "#6a3c08"}


def abdomen(lit, rim, look):
    line = bez((0, -20), (-240, -40), (-560, -190), (-830, -400), 42)
    ns = normals(line)
    half = [122 * (1 - .78 * (i / 42) ** 2.6) + 8 * math.sin(i / 42 * math.pi) for i in range(43)]
    a = []
    for k in reversed(range(7)):
        i0, i1 = k * 6, k * 6 + 6
        puff = [0, 5, 9, 10, 9, 5, 0]
        up = [(line[i][0] + ns[i][0] * (half[i] + puff[i - i0]), line[i][1] + ns[i][1] * (half[i] + puff[i - i0])) for i in range(i0, i1 + 1)]
        dn = [(line[i][0] - ns[i][0] * (half[i] + puff[i - i0]), line[i][1] - ns[i][1] * (half[i] + puff[i - i0])) for i in range(i0, i1 + 1)]
        top, bot = (up, dn) if up[3][1] < dn[3][1] else (dn, up)
        a.append(poly(top + bot[::-1], "url(#husk9)", f'stroke="{INK}" stroke-width="12" stroke-linejoin="round"'))
        cx, cy = line[i0 + 3]
        shade = [(x + (cx - x) * .5, y + (cy - y) * .5) for x, y in bot]
        a.append(poly(bot + shade[::-1], "#12071a", 'opacity=".7"') + feather(shade, 30, 1, 1, 7))
        if look == "cove":  # overlapping scales, locked tight
            low = [(cx + (x - cx) * .5, cy + (y - cy) * .34) for x, y in top]
            a.append(poly(top + low[::-1], "url(#plate4)", f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"'))
        elif k:  # soft skin shows between the segments
            seam = [up[0], ((up[0][0] + dn[0][0]) / 2 + 8, (up[0][1] + dn[0][1]) / 2), dn[0]]
            a.append(brush(seam, 34, 34) + brush(seam, 21, 21, "#ffd9c4"))
        gleam = [(x + (cx - x) * .16, y + (cy - y) * .16) for x, y in top]
        a.append(brush(gleam[1:-1], 3, 3, rim, 11))
        if k < 6:
            r = half[i0 + 3]
            a.append("" if look != "cove" else spike(line, half, i0 + 5, 96 - k * 8))
            a.append(p9.mito(round(cx), round(cy + 4), round(min(50, r * .5)), round(r * .4), k < lit, 24))
    return "".join(a)


def thorax(rim, brand, flip, look):
    a = []
    if look == "cove":
        hump = bez((-60, -130), (0, -270), (200, -330), (330, -130), 50)
        a += [p4.horn(*hump[i], ang, h, 74) for i, ang, h in ((3, -62, 124), (13, -40, 158), (24, -18, 172), (35, 2, 148), (44, 24, 108))]
    a += [f'<path d="M-70,-30 C-90,-190 20,-290 150,-280 C290,-268 360,-160 340,-20 C322,90 230,160 110,150 C0,142 -60,80 -70,-30Z" fill="url(#thorax)" stroke="{INK}" stroke-width="14"/>']
    a.append(f'<path d="M-62,20 C-40,96 20,140 110,150 C230,160 322,90 340,-20 C300,60 210,90 110,82 C30,76 -30,60 -62,20Z" fill="#12071a" opacity=".75"/>')
    for c, ln in ((bez((40, -262), (0, -180), (0, -60), (50, 60)), 44), (bez((190, -274), (170, -180), (180, -60), (220, 60)), 50)):
        a.append(brush(c, 5, 5, INK, 14) + feather(c, ln, 1, 1, 8))
    a.append(feather(bez((-40, 60), (30, 110), (200, 118), (320, 30)), 60, 1, 1, 9))
    a.append(brush(bez((-46, -110), (-20, -210), (60, -262), (160, -262)), 4, 4, rim, 17) + brush(bez((230, -246), (290, -216), (318, -160), (322, -100)), 3, 2, rim, 9))
    r = random.Random(5)
    for _ in range(60 if look == "cove" else 0):  # bristles over the hump
        t = r.random()
        x, y = bez((-60, -130), (0, -270), (200, -330), (330, -130), 50)[int(t * 50)]
        dx = (t - .5) * 60
        a.append(brush(bez((x, y), (x + dx * .3, y - 26), (x + dx - 14, y - 50), (x + dx - 34, y - r.randint(56, 96)), 5), 6, .7))
    if look != "cove":  # an open seam where the shell doesn't meet
        seam = bez((246, -262), (214, -170), (214, -40), (262, 98), 16)
        a.append(brush(seam, 36, 36, INK, 14) + brush(seam, 21, 21, "#ffd9c4", 14))
        if look == "kisumu":
            a.append(tag())
        if look == "mutant":  # one new part closes the gap
            a += [f'<circle cx="{x}" cy="{y}" r="64" fill="#ff3a1e" opacity=".55" filter="url(#b18)"/>' + p4.bolt(x, y, 34) for x, y in ((228, -176), (222, -60), (240, 50))]
    else:
        a.append(plates())
    if brand:
        t = 'x="130" y="-70" text-anchor="middle" font-family="Impact, Arial Narrow, sans-serif" font-size="104"'
        g = f'<text {t} fill="#ff6a2a" filter="url(#b18)">1014F</text><text {t} fill="#ff6a2a" filter="url(#b6)">1014F</text><text {t} fill="#fff0c8" stroke="#ff7a30" stroke-width="3">1014F</text>'
        a.append(f'<g transform="translate(260 0) scale(-1 1)">{g}</g>' if flip else g)
    return "".join(a)


def head(rim, asleep, tip, look):
    x1, y1 = tip
    a = []
    for off, w in (((0, 0), 40), ((26, -22), 30)):  # palp, then proboscis
        p = (500 + off[0], 140 + off[1])
        end = (x1 - 60 + off[0], y1 - 90 + off[1]) if w == 30 else (x1, y1)
        c = bez(p, (p[0] + (end[0] - p[0]) * .3, p[1] + 30), (p[0] + (end[0] - p[0]) * .7, end[1] - 70), end)
        a.append(brush(c, w + 12, 8) + brush(c, w * .62, 2, "#7c2a26") + brush([(x, y - w * .12) for x, y in c], w * .2, 1, rim))
        if w == 30:
            a += [brush(c[i:i + 3], 25, 22, "#f0d2a8") for i in (10, 17, 24)]
    ant = bez((470, -40), (560, -190), (700, -210), (800, -80))
    ns = normals(ant)
    for i in range(3, 28, 3):
        (x, y), (nx, ny) = ant[i], ns[i]
        for s in (-1, 1):
            a.append(brush(bez((x, y), (x + s * nx * 24, y + s * ny * 24), (x + s * nx * 44 + 10, y + s * ny * 44 + 8), (x + s * nx * 60 + 24, y + s * ny * 60 + 18), 6), 5, .7))
    a.append(brush(ant, 24, 7) + brush(ant, 10, 3, "#d0673a"))
    a.append(f'<ellipse cx="410" cy="58" rx="126" ry="122" fill="url(#thorax)" stroke="{INK}" stroke-width="13"/>' + feather(bez((300, 90), (330, 160), (400, 186), (470, 168)), 46, 1, 1, 8))
    a.append(f'<g transform="translate(-118 -808)">{p4.eye()}</g>')
    if look == "cove":  # gnashers on both sides of the needle
        a.insert(0, p4.gnasher(bez((400, 150), (372, 290), (440, 400), (566, 420), 24), 44, -1))
        a.append(p4.gnasher(bez((506, 118), (640, 128), (716, 236), (668, 372), 24), 46, 1))
    if asleep:  # a heavy lid
        a.append(f'<path d="M346,56 C346,-20 392,-64 448,-64 C506,-64 550,-18 550,60 C500,92 400,92 346,56Z" fill="#6d4a4a" stroke="{INK}" stroke-width="10"/>' + brush(bez((366, 20), (388, -30), (430, -46), (470, -40)), 3, 2, "#e8d2b8", 8))
    elif look != "cove":  # calm, wide open
        a.append(brush(bez((350, -14), (394, -72), (490, -74), (540, -14)), 3, 3, INK, 13))
    else:  # an angry brow
        a.append(brush(bez((342, -8), (400, -70), (480, -56), (560, 22)), 12, 5, INK, 34) + brush(bez((360, -34), (410, -80), (470, -78), (530, -36)), 3, 2, rim, 7))
    return "".join(a)


def side(pose="fly", lit=6, rim="#ff9a4d", brand=True, flip=False, tip=(780, 500), asleep=None, look="cove"):
    legs = "".join(p4.leg(p, 30, True, look == "cove") for p in LEGS[pose])
    far = f'<g opacity=".6" transform="translate(84 -34)">{legs}</g>'
    if pose == "fly":
        wings = wing(52, .22) + wing(34, .4) + wing(16, .65)
        near = wing(0)
    else:
        wings, near = wing(-9, .55), wing(-19, .92)
    if look != "cove":
        rim = "#eafff9"
    art = f"{far}{wings}{abdomen(lit, rim, look)}{legs}{thorax(rim, brand, flip, look)}{near}{head(rim, pose == 'rest' if asleep is None else asleep, tip, look)}"
    if look != "cove":
        for old, new in TEAL.items():
            art = art.replace(old, new)
    return art
