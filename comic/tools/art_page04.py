"""Finished art, page 4 splash: The Resistance. Usage: python3 art_page04.py OUT.svg"""
import math
import random
import sys
from pathlib import Path

from ink import INK, bez, brush, feather, halftone, poly, villain_balloon

W, H, CX = 1320, 2040, 660
rnd = random.Random(1014)
o = []


def mirror(fn):
    """Draw the left half, then flip it."""
    art = fn()
    return art + f'<g transform="translate({2 * CX} 0) scale(-1 1)">{art}</g>'


DEFS = f'''<defs>
<radialGradient id="sky" cx=".5" cy=".3" r=".85"><stop offset="0" stop-color="#8e1f22"/><stop offset=".45" stop-color="#4a1230"/><stop offset="1" stop-color="#0c0b1f"/></radialGradient>
<radialGradient id="moon" cx=".42" cy=".36" r=".7"><stop offset="0" stop-color="#ffd890"/><stop offset=".5" stop-color="#ff8b3d"/><stop offset="1" stop-color="#c62f22"/></radialGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset=".55" stop-color="#ff7a35" stop-opacity=".75"/><stop offset="1" stop-color="#ff5a2a" stop-opacity="0"/></radialGradient>
<radialGradient id="eye" cx=".38" cy=".28" r=".85"><stop offset="0" stop-color="#ffb36b"/><stop offset=".3" stop-color="#f23a22"/><stop offset=".75" stop-color="#8c0f18"/><stop offset="1" stop-color="#2a0510"/></radialGradient>
<linearGradient id="wing" x1="1" y1="1" x2=".1" y2="0"><stop offset="0" stop-color="#ffb27a" stop-opacity=".5"/><stop offset=".55" stop-color="#ffdcb8" stop-opacity=".3"/><stop offset="1" stop-color="#fff2df" stop-opacity=".55"/></linearGradient>
<radialGradient id="thorax" cx=".5" cy=".28" r=".8"><stop offset="0" stop-color="#a2492f"/><stop offset=".45" stop-color="#5b2026"/><stop offset="1" stop-color="#1a0b18"/></radialGradient>
<linearGradient id="abd" x1="0" x2="1"><stop offset="0" stop-color="#e0623a"/><stop offset=".22" stop-color="#5a1c25"/><stop offset=".5" stop-color="#23101d"/><stop offset=".78" stop-color="#5a1c25"/><stop offset="1" stop-color="#e0623a"/></linearGradient>
<linearGradient id="bedlight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd76a" stop-opacity=".05"/><stop offset="1" stop-color="#ffc84a" stop-opacity=".16"/></linearGradient>
<radialGradient id="lamp" cx=".5" cy=".75" r=".6"><stop offset="0" stop-color="#ffe08a" stop-opacity=".85"/><stop offset="1" stop-color="#ffb53c" stop-opacity="0"/></radialGradient>
<linearGradient id="blanket" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6fb0d8"/><stop offset="1" stop-color="#1f4778"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<radialGradient id="edge" cx=".5" cy=".5" r=".72"><stop offset=".5" stop-color="#000"/><stop offset="1" stop-color="#fff"/></radialGradient>
<mask id="mEdge"><rect width="{W}" height="{H}" fill="url(#edge)"/></mask>
<linearGradient id="plate4" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff9a6a"/><stop offset=".28" stop-color="#b03434"/><stop offset=".7" stop-color="#4a1226"/><stop offset="1" stop-color="#1c0815"/></linearGradient>
<clipPath id="chest4"><path d="M660,470 C810,470 878,590 856,716 C840,812 756,850 660,850 C564,850 480,812 464,716 C442,590 510,470 660,470Z"/></clipPath>
<linearGradient id="horn" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#4a1422"/><stop offset=".5" stop-color="#b5352a"/><stop offset="1" stop-color="#ffc45a"/></linearGradient>
<radialGradient id="thoraxK" cx=".5" cy=".28" r=".8"><stop offset="0" stop-color="#b9fff0"/><stop offset=".45" stop-color="#3faea6"/><stop offset="1" stop-color="#0f4650"/></radialGradient>
<linearGradient id="huskK" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9fff0"/><stop offset=".5" stop-color="#3a9d98"/><stop offset="1" stop-color="#0f4650"/></linearGradient>
<radialGradient id="eyeK" cx=".38" cy=".28" r=".85"><stop offset="0" stop-color="#fff6c8"/><stop offset=".4" stop-color="#f2c14a"/><stop offset="1" stop-color="#7a4a10"/></radialGradient>
<linearGradient id="wingK" x1="1" y1="1" x2=".1" y2="0"><stop offset="0" stop-color="#c8fff4" stop-opacity=".6"/><stop offset="1" stop-color="#f2fffc" stop-opacity=".6"/></linearGradient>
<filter id="b6"><feGaussianBlur stdDeviation="6"/></filter><filter id="b18" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
{halftone("dotK", "#07060f", 13, 4.2)}{halftone("dotR", "#c62f22", 14, 4)}{halftone("dotS", "#0a0810", 9, 2.7, 45)}
<g id="mozz"><path d="M0,0 C-10,-26 -34,-40 -40,-34 C-40,-22 -18,-6 0,0Z M2,0 C10,-28 30,-44 37,-38 C38,-24 18,-6 2,0Z" fill="#160a16" fill-opacity=".62"/>
<path d="M-3,-3 C-14,2 -26,14 -30,24 C-18,22 -6,12 2,4Z" fill="#0c0710"/><ellipse cx="2" cy="0" rx="7" ry="6" fill="#0c0710"/><circle cx="10" cy="4" r="4.5" fill="#0c0710"/>
<path d="M12,7 L24,20 M0,5 L-8,14 L-10,32 M3,6 L4,18 L0,36 M6,5 L15,14 L16,34" stroke="#0c0710" stroke-width="1.7" fill="none"/></g></defs>'''


# ---------- sky, moon, swarm ----------
def background():
    a = [f'<rect width="{W}" height="{H}" fill="url(#sky)"/>']
    for i in range(110):  # speed lines, all aimed at her head
        t = i / 110 * math.tau + rnd.uniform(-.02, .02)
        r0, r1, w = rnd.uniform(620, 900), 1700, rnd.uniform(.004, .014)
        a.append(poly([(CX + math.cos(t) * r0, 640 + math.sin(t) * r0), (CX + math.cos(t - w) * r1, 640 + math.sin(t - w) * r1),
                       (CX + math.cos(t + w) * r1, 640 + math.sin(t + w) * r1)], "#0b0818", 'opacity=".55"'))
    a.append(f'<circle cx="{CX}" cy="600" r="760" fill="url(#halo)"/><circle cx="{CX}" cy="600" r="500" fill="url(#moon)"/>')
    for x, y, r in ((420, 420, 62), (900, 760, 80), (860, 300, 40), (380, 800, 46), (560, 1000, 38), (1010, 520, 34)):
        a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#b53a22" opacity=".38"/><path d="M{x - r},{y} a{r},{r} 0 0 1 {r * 1.5:.0f},{-r * .85:.0f}" fill="none" stroke="#7d1b1c" stroke-width="5" opacity=".6"/>')
    a.append(f'<path d="M{CX},100 A500,500 0 0 1 {CX},1100 A640,640 0 0 0 {CX},100Z" fill="url(#dotR)" opacity=".85"/>')
    a.append(f'<rect width="{W}" height="{H}" fill="url(#dotK)" mask="url(#mEdge)" opacity=".75"/>')
    for layer, (n, lo, hi) in enumerate(((260, .28, .5), (90, .6, 1.0), (22, 1.3, 2.1))):
        for _ in range(n):
            t, r = rnd.random() * math.tau, rnd.uniform(360, 1000) + layer * 60
            x, y = CX + math.cos(t) * r, 580 + math.sin(t) * r * .95
            if y > 1330 or (abs(x - CX) < 330 and y > 380):
                continue
            s, f = rnd.uniform(lo, hi), rnd.choice((-1, 1))
            a.append(f'<use href="#mozz" transform="translate({x:.0f} {y:.0f}) rotate({rnd.randint(-35, 35)}) scale({s * f:.2f} {s:.2f})"/>')
            if layer:
                a.append(f'<circle cx="{x + 11 * s * f:.0f}" cy="{y + 3 * s:.0f}" r="{2.6 * s:.1f}" fill="#ff5b2e"/>')
    return "".join(a)


# ---------- the net and the sleeping child ----------
TOP, BOT = 1500, 2060


def edge(t):  # top rim sags between the corners
    return 230 + 860 * t, TOP + 46 * math.sin(math.pi * t)


def net():
    a = [f'<ellipse cx="{CX}" cy="1900" rx="640" ry="330" fill="url(#lamp)"/>']
    # pillow, child, blanket
    a.append('<path d="M330,1862 C320,1800 380,1776 470,1782 C570,1776 640,1800 632,1868 C628,1920 560,1936 470,1932 C380,1934 338,1916 330,1862Z" fill="#f3e6cf" stroke="#0a0810" stroke-width="7"/>')
    a.append(feather(bez((352, 1900), (400, 1936), (560, 1936), (618, 1896)), 46, -1, 1, 6))
    a.append('<ellipse cx="500" cy="1812" rx="82" ry="76" fill="#1a1014"/>')  # hair
    a.append('<path d="M440,1822 C440,1778 478,1762 512,1766 C556,1770 578,1800 576,1838 C574,1880 540,1902 506,1900 C466,1898 440,1866 440,1822Z" fill="#8a5233" stroke="#0a0810" stroke-width="6"/>')
    a.append('<path d="M524,1768 C566,1778 580,1808 575,1842 C571,1876 546,1896 516,1900 C548,1876 552,1812 524,1768Z" fill="#d98b4e"/>')
    a.append('<path d="M436,1822 C436,1770 478,1744 522,1752 C560,1758 582,1784 580,1806 C552,1782 520,1784 492,1790 C466,1796 450,1808 436,1822Z" fill="#1a1014"/>')
    a.append(brush(bez((458, 1836), (468, 1850), (486, 1850), (494, 1838)), 4, 3, belly=5) + brush(bez((526, 1838), (536, 1850), (552, 1848), (560, 1834)), 4, 3, belly=5))
    a.append(brush(bez((510, 1838), (516, 1852), (520, 1858), (508, 1862)), 3, 4) + brush(bez((490, 1878), (502, 1886), (520, 1886), (530, 1876)), 3, 2, belly=4))
    a.append(brush(bez((456, 1822), (466, 1814), (484, 1814), (494, 1820)), 3, 3, belly=4) + brush(bez((526, 1820), (538, 1812), (552, 1812), (562, 1818)), 3, 3, belly=4))
    a.append('<path d="M420,2060 C420,1950 470,1896 560,1892 C700,1880 760,1850 860,1880 C980,1916 1040,1980 1050,2060Z" fill="url(#blanket)" stroke="#0a0810" stroke-width="8"/>')
    for p in (((560, 1896), (600, 1950), (600, 2000), (570, 2050)), ((700, 1880), (690, 1940), (730, 1990), (720, 2050)), ((850, 1880), (820, 1940), (880, 1990), (870, 2050))):
        c = bez(*p)
        a.append(brush(c, 3, 3, belly=13) + feather(c, 58, -1, 2, 6))
    a.append(brush(bez((566, 1894), (690, 1884), (760, 1856), (850, 1880)), 4, 2, "#e9f6ff", 8))
    # cloth sides
    a.append(f'<path d="M230,{TOP} Q660,{TOP + 92} 1090,{TOP} L1290,{BOT} L30,{BOT}Z" fill="url(#bedlight)"/>')

    def thread(pts, w):
        return brush(pts, w, w * 1.5, "#7a4a12") + brush(pts, w * .55, w * .8, "#ffd257")

    cols = 27
    for i in range(cols + 1):
        t = i / cols
        x, y = edge(t)
        xb = 30 + 1260 * t
        a.append(thread(bez((x, y), (x + (xb - x) * .2, y + 200), (xb, BOT - 190), (xb, BOT), 12), 3.4))
    for j in range(1, 14):
        k = (j / 14) ** 1.12
        pts = []
        for i in range(41):
            t = i / 40
            x, y = edge(t)
            xb = 30 + 1260 * t
            pts.append((x + (xb - x) * k ** .85, y + (BOT - y) * k + 10 * math.sin(t * math.pi * 5 + j)))
        a.append(thread(pts, 2.8))
    rim = [edge(i / 40) for i in range(41)]
    a.append(brush(rim, 26, 26, INK) + brush(rim, 15, 15, "#e2a02c") + brush([(x, y - 4) for x, y in rim], 4, 4, "#fff0b0"))
    a.append(brush(bez((230, TOP), (170, TOP - 60), (90, TOP - 120), (-20, TOP - 170)), 9, 5) + brush(bez((1090, TOP), (1150, TOP - 60), (1230, TOP - 120), (1340, TOP - 170)), 9, 5))
    return "".join(a)


# ---------- The Resistance ----------
def wing():
    lead = bez((600, 600), (430, 330), (150, 60), (-10, 70))
    trail = bez((-10, 70), (-60, 190), (230, 560), (590, 700))
    a = [poly(lead + trail, "url(#wing)")]
    root = (596, 645)
    tips = [bez((-10, 70), (-40, 160), (60, 330), (300, 540))[i] for i in (2, 6, 10, 14, 18, 22, 26)]
    for k, tip in enumerate(tips):
        mid = (root[0] + (tip[0] - root[0]) * .5 + 26 - k * 5, root[1] + (tip[1] - root[1]) * .5 - 34 + k * 7)
        a.append(brush(bez(root, mid, mid, tip), 9, 2.4, "#2a0d16"))
    for u in (.3, .46, .62, .76, .88):  # cross veins
        p, q = lead[int(u * 28)], trail[int((1 - u) * 28)]
        m = ((p[0] + q[0]) / 2 - 16, (p[1] + q[1]) / 2 + 14)
        a.append(brush(bez(p, m, m, q), 3, 3, "#2a0d16", extra='opacity=".7"'))
    for i in (5, 9, 13, 17, 21, 24):  # dark Anopheles wing spots
        a.append(brush(lead[i:i + 3], 12, 12, "#1b0810", 16))
    a.append(brush(lead, 17, 7) + brush(trail, 5, 11) + brush([(x + 9, y + 9) for x, y in lead[3:26]], 3, 2, "#ffe7c4", 3))
    a.append(feather(trail[4:24], 34, 1, 1, 3, "#2a0d16"))  # fringe
    return "".join(a)


def horn(x, y, ang, h, w):
    """An ember-tipped spike growing from (x, y). ang 0 points up, positive leans right."""
    art = poly([(-w / 2, 8), (-w * .34, -h * .5), (-w * .02, -h), (w * .3, -h * .42), (w / 2, 8)], "url(#horn)", f'stroke="{INK}" stroke-width="9" stroke-linejoin="round"')
    return f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f})">{art}{brush([(-w * .2, -4), (-w * .16, -h * .5), (-w * .03, -h * .86)], 6, 2, "#ffb06a")}</g>'


def bolt(x, y, r):
    """The same red bolt that fills the gap in her nerve gates."""
    ring = [(x + math.cos(math.radians(60 * i + 30)) * r, y + math.sin(math.radians(60 * i + 30)) * r) for i in range(6)]
    core = [(x + (px - x) * .48, y + (py - y) * .48) for px, py in ring]
    return poly(ring, "#ff4a2c", f'stroke="{INK}" stroke-width="{r * .3:.1f}" stroke-linejoin="round"') + poly(core, "#5c0a14")


def gnasher(curve, w, inward, teeth=6):
    """A curved, toothed jaw blade. inward (1 or -1) picks the biting side."""
    ns, n = normals_of(curve), len(curve) - 1
    a = []
    for k in range(teeth):
        i = round(n * (.2 + .7 * k / (teeth - 1)))
        (x, y), (nx, ny) = curve[i], ns[i]
        tx, ty, h = ny, -nx, w * (1.25 - .5 * k / teeth)
        nx, ny = nx * inward, ny * inward
        a.append(poly([(x + tx * w * .36, y + ty * w * .36), (x + nx * h, y + ny * h), (x - tx * w * .36, y - ty * w * .36)], "#fff1d8", f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"'))
    lit = [(x - nx * inward * w * .2, y - ny * inward * w * .2) for (x, y), (nx, ny) in zip(curve, ns)]
    return "".join(a) + brush(curve, w + 16, 9) + brush(curve, w, 1, "#b03434") + brush(lit[2:-3], w * .24, 1, "#ffc08a")


def leg(points, w, bands=True, spines=True):
    a, segs = [], []
    for i in range(len(points) - 1):
        p, q = points[i], points[i + 1]
        dx, dy = q[0] - p[0], q[1] - p[1]
        bow = .05 if i % 2 else -.05
        c = bez(p, (p[0] + dx * .33 - dy * bow, p[1] + dy * .33 + dx * bow), (p[0] + dx * .66 - dy * bow, p[1] + dy * .66 + dx * bow), q, 24)
        segs.append((c, w * (1 - i * .24), w * (1 - (i + 1) * .24)))
    for c, a0, a1 in segs:
        a.append(brush(c, a0 + 12, a1 + 12, INK, 7))
    for k, (c, a0, a1) in enumerate(segs):
        a.append(brush(c, a0, a1, "#3a1620", 6))
        ns = normals_of(c)
        lit = [(x + nx * a0 * .26, y + ny * a0 * .26) for (x, y), (nx, ny) in zip(c, ns)]
        a.append(brush(lit, a0 * .3, a1 * .2, "#ff8a45"))
        if bands:
            for i in (6, 17):
                a.append(brush(c[i:i + 3], a0 * .9, a0 * .86, "#f0d2a8"))
        for i in range(2, 24, 2) if spines else ():  # spines
            (x, y), (nx, ny) = c[i], ns[i]
            for s in (-1, 1):
                a.append(poly([(x + s * nx * a0 * .5, y + s * ny * a0 * .5), (x + s * nx * a0 * .5 + 5, y + s * ny * a0 * .5 + 5), (x + s * nx * (a0 * .5 + 24) + 8, y + s * ny * (a0 * .5 + 24) + 12)], INK))
    for x, y in points[1:-1]:
        a.append(f'<circle cx="{x}" cy="{y}" r="{w * .6:.0f}" fill="{INK}"/><circle cx="{x - 3}" cy="{y - 4}" r="{w * .34:.0f}" fill="#a2492f"/>')
    x, y = points[-1]
    a.append(brush(bez((x, y), (x - 16, y + 16), (x - 30, y + 14), (x - 36, y - 4)), 11, 2) + brush(bez((x, y), (x + 10, y + 20), (x + 24, y + 20), (x + 30, y + 4)), 10, 2))
    return "".join(a)


def normals_of(c):
    from ink import normals
    return normals(c)


def abdomen():
    a = []
    for i in range(7):  # drawn far to near, raised behind her
        t = i / 6
        y, rx, ry = 215 + 300 * t, 52 + 74 * t, 40 + 22 * t
        a.append(f'<ellipse cx="{CX}" cy="{y:.0f}" rx="{rx + 7:.0f}" ry="{ry + 7:.0f}" fill="{INK}"/><ellipse cx="{CX}" cy="{y:.0f}" rx="{rx:.0f}" ry="{ry:.0f}" fill="url(#abd)"/>')
        a.append(f'<path d="M{CX - rx * .8:.0f},{y - ry * .3:.0f} Q{CX},{y - ry * 1.15:.0f} {CX + rx * .8:.0f},{y - ry * .3:.0f}" fill="none" stroke="#ffb06a" stroke-width="5" opacity=".75"/>')
    return "".join(a)


def head_half():
    a = []
    ant = bez((628, 778), (560, 690), (420, 700), (330, 830))
    ns = normals_of(ant)
    for i in range(3, 28, 3):  # antenna hair whorls
        (x, y), (nx, ny) = ant[i], ns[i]
        for s in (-1, 1):
            for k in (-.5, .1, .7):
                a.append(brush(bez((x, y), (x + s * nx * 20, y + s * ny * 20), (x + s * nx * 40 - 14 * k, y + s * ny * 40 + 10 * k), (x + s * nx * 58 - 32 * k, y + s * ny * 58 + 24 * k), 6), 4, .6))
    a.append(brush(ant, 21, 7) + brush(ant, 9, 3, "#d0673a"))
    return "".join(a)


def eye():
    cx, cy, rx, ry = 566, 868, 92, 112
    a = [f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + 9}" ry="{ry + 9}" fill="{INK}"/><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="url(#eye)"/>']
    for r in range(-9, 10):  # facets, squeezed toward the rim
        for c in range(-8, 9):
            u, v = (c + (r % 2) * .5) / 8, r / 9.5
            d = math.hypot(u, v)
            if d > .97:
                continue
            k = math.sin(d * math.pi / 2) / d if d else math.pi / 2
            x, y = cx + u * k * rx * .97, cy + v * k * ry * .97
            s = 8.6 * math.cos(d * 1.25)
            hexa = [(x + math.cos(j * math.pi / 3 + .52) * s, y + math.sin(j * math.pi / 3 + .52) * s) for j in range(6)]
            a.append(poly(hexa, "none", 'stroke="#2a0510" stroke-width="2" opacity=".7"'))
    a.append(f'<ellipse cx="{cx - 28}" cy="{cy - 52}" rx="27" ry="17" fill="#fff3dc" opacity=".92" transform="rotate(-32 {cx - 28} {cy - 52})"/><circle cx="{cx + 14}" cy="{cy - 76}" r="7" fill="#fff3dc" opacity=".8"/>')
    a.append(f'<path d="M{cx - 60},{cy + 72} Q{cx},{cy + 124} {cx + 66},{cy + 62}" fill="none" stroke="#ffcf6a" stroke-width="8" stroke-linecap="round" opacity=".75"/>')
    return "".join(a)


def body():
    a = [abdomen()]
    a.append(mirror(lambda: "".join(horn(x, y, t, h, w) for x, y, t, h, w in ((478, 640, -72, 104, 54), (500, 560, -50, 128, 58), (554, 506, -26, 136, 58), (622, 484, -8, 118, 50)))))
    # thorax: a heavy armored hump
    a.append(f'<path d="M{CX},470 C{CX + 150},470 {CX + 218},590 {CX + 196},716 C{CX + 180},812 {CX + 96},850 {CX},850 C{CX - 96},850 {CX - 180},812 {CX - 196},716 C{CX - 218},590 {CX - 150},470 {CX},470Z" fill="url(#thorax)" stroke="{INK}" stroke-width="13"/>')

    def plates():
        p = []
        for c, l in ((bez((640, 486), (600, 560), (598, 680), (628, 780)), 34), (bez((560, 512), (508, 600), (512, 700), (560, 790)), 44)):
            p.append(brush(c, 5, 5, INK, 12) + feather(c, l, 1, 1, 7))
        rim = bez((512, 520), (452, 600), (452, 700), (492, 780))
        p.append(brush(rim, 4, 4, "#ff9a4d", 15))
        p.append(feather(bez((476, 560), (452, 630), (456, 720), (490, 790)), 78, -1, 1, 9))
        for _ in range(46):  # bristles along the crown
            t = rnd.random()
            x, y = 660 - 176 * t, 474 + 110 * t * t
            p.append(brush(bez((x, y), (x - 6, y - 18), (x - 14 * t - 6, y - 38), (x - 30 * t - 6, y - rnd.randint(46, 82)), 5), 5, .7))
        return "".join(p)

    a.append(mirror(plates))
    # locked plates across the chest, no gaps
    for y, sag in ((742, 70), (560, 62), (506, 44)):
        arc = bez((440, y), (560, y + sag), (760, y + sag), (880, y), 24)
        a.append(f'<g clip-path="url(#chest4)">{poly(arc + [(880, 440 if y < 700 else 860), (440, 440 if y < 700 else 860)], "url(#plate4)", 'opacity=".62"')}{brush(arc, 15, 15)}{brush([(x, v - 11) for x, v in arc], 5, 5, "#ffb06a")}</g>')
    a += [bolt(x, y, 17) for x, y in ((520, 640), (800, 640), (590, 806), (730, 806), (660, 520))]
    # brand
    brand = (f'<text x="{CX}" y="690" text-anchor="middle" font-family="Impact, Arial Narrow, sans-serif" font-size="104" letter-spacing="3"')
    a.append(f'{brand} fill="#ff6a2a" filter="url(#b18)">1014F</text>{brand} fill="#ff6a2a" filter="url(#b6)">1014F</text>{brand} fill="#fff0c8" stroke="#ff7a30" stroke-width="3">1014F</text>')
    # head
    a.append(mirror(head_half))
    a.append(f'<path d="M{CX},752 C{CX + 90},752 {CX + 128},810 {CX + 118},890 C{CX + 104},970 {CX + 46},1012 {CX},1016 C{CX - 46},1012 {CX - 104},970 {CX - 118},890 C{CX - 128},810 {CX - 90},752 {CX},752Z" fill="url(#thorax)" stroke="{INK}" stroke-width="11"/>')
    a.append(mirror(eye))

    def palp():
        c = bez((626, 984), (600, 1070), (606, 1190), (590, 1296))
        p = brush(c, 40, 25, INK, 8) + brush(c, 25, 13, "#4a1a22", 6) + brush([(x - 5, y) for x, y in c], 6, 4, "#ff8a45")
        for i in (11, 18, 24):
            p += brush(c[i:i + 3], 24, 20, "#f0d2a8")
        q = bez((628, 800), (600, 776), (570, 752), (524, 748), 12)  # brow ridge gives her a scowl
        return p + brush(bez((646, 852), (610, 800), (560, 760), (484, 762)), 10, 4, INK, 26) + brush(q, 3, 2, "#ff9a4d", 5)

    a.append(mirror(palp))
    a.append(mirror(lambda: gnasher(bez((618, 978), (486, 1030), (500, 1190), (632, 1252), 24), 46, -1)))
    prob = bez((CX, 990), (CX, 1120), (CX, 1260), (CX, 1452))
    a.append(brush(prob, 52, 9, INK) + brush(prob, 33, 3, "#7c2a26") + brush([(x - 6, y) for x, y in prob], 9, 1.5, "#ffc08a"))
    a.append(f'<path d="M{CX - 66},1452 L{CX - 7},1446 L{CX},1388 L{CX + 7},1446 L{CX + 66},1452 L{CX + 7},1459 L{CX},1524 L{CX - 7},1459Z" fill="#fff6d8"/>')
    return "".join(a)


def splash():
    back = mirror(lambda: leg([(520, 690), (180, 560), (96, 980), (40, 1330)], 34))
    mid = mirror(lambda: leg([(500, 740), (196, 800), (170, 1180), (236, 1492)], 38))
    front = mirror(lambda: leg([(540, 800), (330, 1010), (372, 1290), (420, 1528)], 40))
    return background() + net() + mirror(wing) + back + mid + front + body()


def resistance():
    """The full front-view character, without scenery. Other pages reuse this."""
    legs = ([(520, 690), (180, 560), (96, 980), (40, 1330)], 34), ([(500, 740), (196, 800), (170, 1180), (236, 1492)], 38), ([(540, 800), (330, 1010), (372, 1290), (420, 1528)], 40)
    return mirror(wing) + "".join(mirror(lambda p=p, w=w: leg(p, w)) for p, w in legs) + body()


if __name__ == "__main__":
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{DEFS}{splash()}')
    o.append(villain_balloon(236, 156, 196, 112, ["I wasn't", "stronger."], 50, (440, 470)))
    o.append(villain_balloon(1062, 1290, 218, 156, ["I was just", "the one you", "couldn't kill."], 46, (790, 1050)))
    from art_page09 import caption  # here, not above: that module loads this one

    o.append(caption(896, 44, ["By 2015, in Cové,", "9 in 10 survive."], 30))
    o.append(f'<rect x="7" y="7" width="{W - 14}" height="{H - 14}" fill="none" stroke="{INK}" stroke-width="14"/></svg>')
    Path(sys.argv[1]).parent.mkdir(parents=True, exist_ok=True)
    Path(sys.argv[1]).write_text("".join(o))
    print(sys.argv[1])
