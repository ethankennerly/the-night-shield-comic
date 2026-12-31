"""Finished art, page 13: The morning count. Usage: python3 art_page13.py OUT.svg

Readable without words: 72 moons (count them), 8 huts, fallen mosquitoes,
two equal jars filled to 24% and 72%, and a face trying not to smile.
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
import ngufor
from ink import INK, bez, brush, feather, poly
from mosquito_side import side

W, H = 1320, 2040
box = p6.box
PANELS = [box(48, 48, 1272, 450), box(48, 470, 720, 880), box(740, 470, 1272, 880), box(48, 900, 1272, 1530), box(48, 1550, 1272, 1992)]
GOLD, BLUE = "#ffcb45", "#4fb8ff"

DEFS = '''<defs>
<linearGradient id="dawn13" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b2566"/><stop offset=".45" stop-color="#7a3f86"/><stop offset=".75" stop-color="#f0744e"/><stop offset="1" stop-color="#ffd27a"/></linearGradient>
<linearGradient id="glow13" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3f86"/><stop offset=".5" stop-color="#e0705a"/><stop offset="1" stop-color="#ffd98a"/></linearGradient>
<radialGradient id="sun13"><stop offset="0" stop-color="#fffbe0"/><stop offset=".4" stop-color="#ffe08a"/><stop offset="1" stop-color="#ff9a4a" stop-opacity="0"/></radialGradient>
<linearGradient id="glass13" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#dff4ff" stop-opacity=".5"/><stop offset=".2" stop-color="#9ccbe8" stop-opacity=".14"/><stop offset=".8" stop-color="#9ccbe8" stop-opacity=".14"/><stop offset="1" stop-color="#dff4ff" stop-opacity=".4"/></linearGradient>
<linearGradient id="hut13" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4a3040"/><stop offset="1" stop-color="#c98a62"/></linearGradient>
<linearGradient id="room13" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b2a48"/><stop offset="1" stop-color="#d98a5a"/></linearGradient>
<linearGradient id="glove13" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d7ecff"/><stop offset="1" stop-color="#5f8fc4"/></linearGradient>
''' + f'<g id="dead13">{side("fly", 0, "#ffb45e", False, False, (720, 470), False)}</g></defs>'


def dead(x, y, s, rot, flip=False):
    return f'<use href="#dead13" transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({-s if flip else s} {s})"/>'


def moon(x, y, r, phase):
    """phase 0..1, new to full to new."""
    a = f'<circle cx="{x}" cy="{y}" r="{r}" fill="#0d1238" stroke="#cdd6ff" stroke-width="1.6" opacity=".9"/>'
    k = math.cos(phase * math.tau)  # 1 at new, -1 at full
    lit = 1 if phase < .5 else -1
    n = 14
    edge = [(x + lit * r * math.cos(t), y + r * math.sin(t)) for t in (-math.pi / 2 + math.pi * i / n for i in range(n + 1))]
    term = [(x + lit * r * k * math.cos(t), y + r * math.sin(t)) for t in (math.pi / 2 - math.pi * i / n for i in range(n + 1))]
    return a + poly(edge + term, "#fbf6df")


def hut(x, y, s):
    a = f'<g transform="translate({x} {y}) scale({s})">'
    a += f'<rect x="-62" y="-6" width="124" height="16" fill="#8a7f8c" stroke="{INK}" stroke-width="5"/><rect x="-50" y="-78" width="100" height="72" fill="url(#hut13)" stroke="{INK}" stroke-width="6"/>'
    a += poly([(-66, -76), (-44, -116), (44, -116), (66, -76)], "#7d8698", f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')
    a += "".join(brush([(-40 + i * 16, -112), (-52 + i * 21, -80)], 2, 3, "#3f4658") for i in range(6)) + brush([(44, -114), (64, -78)], 3, 5, "#ffe3a8")
    return a + f'<rect x="-14" y="-56" width="28" height="50" fill="#120a18" stroke="{INK}" stroke-width="4"/><rect x="-42" y="-54" width="18" height="7" fill="#120a18"/><rect x="24" y="-54" width="18" height="7" fill="#120a18"/></g>'


def dawn():
    a = '<rect x="48" y="48" width="1224" height="402" fill="url(#dawn13)"/><circle cx="1010" cy="366" r="210" fill="url(#sun13)"/><circle cx="1010" cy="366" r="52" fill="#fffbe0"/>'
    a += p6.rays(1010, 366, 70, 700, 30, "#ffe9b0", .13)
    for i in range(72):  # one moon for each night of the study
        a += moon(84 + (i % 24) * 50, 86 + (i // 24) * 46, 16, (.06 + i / 29.5) % 1)
    a += '<path d="M40,372 Q360,344 700,366 T1290,356 L1290,460 L40,460Z" fill="#2c1730"/><path d="M40,404 Q500,384 1290,398 L1290,460 L40,460Z" fill="#150a1c"/>'
    return a + "".join(hut(124 + i * 153, 392, .92) for i in range(8))


def hut_room():
    """Inside a hut: the sleeper is safe, the floor is not empty."""
    a = '<rect x="48" y="470" width="672" height="410" fill="url(#room13)"/>'
    for y in range(490, 780, 44):
        a += brush([(48, y), (720, y + 6)], 1.5, 3, "#2a1a30", extra='opacity=".35"')
    a += poly([(560, 520), (694, 508), (694, 790), (560, 784)], "#ffe9b0", f'stroke="{INK}" stroke-width="9"') + poly([(560, 784), (694, 790), (520, 890), (200, 890)], "#ffe9b0", 'opacity=".5"')
    a += '<path d="M40,784 L730,784 L730,890 L40,890Z" fill="#e9dcc8" opacity=".5"/>'
    # mat, blanket and sleeper
    a += f'<rect x="100" y="742" width="410" height="42" rx="12" fill="#5a78b8" stroke="{INK}" stroke-width="8"/>'
    a += p6.smooth([(196, 744), (212, 700), (280, 680), (380, 690), (470, 706), (500, 744)], "#c9503a", f'stroke="{INK}" stroke-width="8"')
    a += "".join(brush(bez((250 + i * 60, 690 + i * 4), (262 + i * 60, 706), (266 + i * 60, 724), (262 + i * 60, 740), 8), 2, 6) for i in range(4))
    a += f'<rect x="118" y="716" width="96" height="30" rx="14" fill="#f4efe4" stroke="{INK}" stroke-width="6"/><ellipse cx="172" cy="694" rx="36" ry="31" fill="#7a4a30" stroke="{INK}" stroke-width="7"/><path d="M136,692 Q138,656 176,660 Q206,664 207,686 Q176,672 158,694 Q148,706 136,692Z" fill="{INK}"/>' + brush(bez((184, 700), (189, 704), (195, 704), (200, 700), 6), 3, 3)
    # the net, a real bed net: gold and blue threads
    net = [(150, 520), (460, 520), (540, 790), (70, 790)]
    a += poly(net, "#bfe6ff", 'opacity=".2"') + f'<clipPath id="net13">{poly(net, "#000")}</clipPath><g clip-path="url(#net13)">'
    for i in range(24):
        c, t = (BLUE if i % 2 else GOLD), i / 23
        a += brush([(150 + 310 * t, 520), (70 + 470 * t, 790)], 2, 3, c, extra='opacity=".85"')
    a += "".join(brush([(60, y), (550, y)], 2.4, 2.4, BLUE if k % 2 else GOLD, extra='opacity=".85"') for k, y in enumerate(range(532, 790, 18))) + "</g>"
    a += brush([(150, 520), (70, 790)], 6, 9) + brush([(460, 520), (540, 790)], 6, 9) + brush([(144, 520), (466, 520)], 9, 9) + brush([(160, 518), (120, 466)], 4, 4) + brush([(450, 518), (500, 466)], 4, 4)
    r = random.Random(3)
    for x, y in ((86, 846), (196, 826), (300, 856), (412, 830), (520, 858), (610, 822), (672, 850)):
        a += dead(x, y, .085, r.uniform(150, 210), r.random() < .5)
    return a


def forceps():
    a = '<rect x="740" y="470" width="532" height="410" fill="#efe6d6"/>' + poly([(740, 470), (1272, 470), (1272, 640), (740, 880)], "#ffe9b8", 'opacity=".7"')
    a += '<rect x="740" y="700" width="532" height="180" fill="url(#dot9)" opacity=".3"/>'
    r = random.Random(12)
    for x, y in ((800, 820), (1210, 838), (1190, 700), (770, 660)):
        a += dead(x, y, .13, r.uniform(140, 220), r.random() < .5)
    a += '<ellipse cx="966" cy="846" rx="170" ry="18" fill="#6a5a4a" opacity=".35"/>' + dead(960, 758, .24, 176)
    # forceps pinching a leg, held by gloved fingers
    for p in (bez((1290, 500), (1160, 560), (1050, 610), (978, 682)), bez((1290, 548), (1180, 610), (1070, 650), (984, 688))):
        a += brush(p, 32, 13) + brush(p, 19, 5, "#c3ccd9") + brush([(x, y - 3) for x, y in p], 6, 1, "#fff")
    for p, w0, w1 in ((bez((1330, 440), (1240, 456), (1170, 500), (1130, 548), 14), 104, 62), (bez((1340, 680), (1270, 672), (1200, 646), (1156, 606), 14), 108, 60)):
        ex, ey = p[-1]
        a += f'<circle cx="{ex}" cy="{ey}" r="{w1 / 2 + 7}" fill="{INK}"/>' + brush(p, w0 + 14, w1 + 14) + brush(p, w0, w1, "#8fbce8") + f'<circle cx="{ex}" cy="{ey}" r="{w1 / 2}" fill="#8fbce8"/>'
        a += brush([(x - 6, y - w1 * .2) for x, y in p[2:-1]], 12, 7, "#e6f4ff")
        for q in (5, 6, 9, 10):
            x, y = p[q]
            a += brush([(x - 16, y + 12), (x + 12, y + 20)], 2, 5)
    return a


def jar(cx, base, share, color, seed):
    """Every jar has the same size, so the fill height is the result."""
    w, h, neck = 392, 430, 40
    x0, top = cx - w / 2, base - h
    a = f'<ellipse cx="{cx}" cy="{base + 6}" rx="{w * .62}" ry="26" fill="#03051a" opacity=".6"/><rect x="{x0}" y="{top}" width="{w}" height="{h}" rx="34" fill="#0c1640"/>'
    a += f'<clipPath id="jar{seed}"><rect x="{x0 + 7}" y="{top}" width="{w - 14}" height="{h - 6}" rx="28"/></clipPath><g clip-path="url(#jar{seed})">'
    level = base - h * share
    a += f'<rect x="{x0}" y="{level}" width="{w}" height="{h}" fill="{color}" opacity=".42"/>'
    r, y = random.Random(seed), base - 22
    while y > level + 8:
        for k in range(8):
            a += dead(x0 + 28 + k * 48 + r.uniform(-13, 13), y + r.uniform(-7, 7), .078, r.uniform(0, 360), r.random() < .5)
        y -= 31
    a += "</g>" + brush([(x0 + 8, level), (x0 + w - 8, level)], 7, 7, "#fff")
    for q in range(1, 10):  # tenths
        y = base - h * q / 10
        a += brush([(x0 + w - (46 if q == 5 else 28), y), (x0 + w - 8, y)], 4, 4, "#dff4ff", extra='opacity=".8"')
    a += f'<rect x="{x0}" y="{top}" width="{w}" height="{h}" rx="34" fill="url(#glass13)" stroke="{INK}" stroke-width="11"/><rect x="{x0 + 4}" y="{top + 5}" width="{w - 8}" height="{h - 10}" rx="30" fill="none" stroke="#cfeaff" stroke-width="4" opacity=".8"/>'
    a += brush([(x0 + 34, top + 50), (x0 + 34, base - 60)], 6, 15, "#fff", extra='opacity=".6"')
    return a + f'<rect x="{x0 + 22}" y="{top - neck}" width="{w - 44}" height="{neck + 6}" rx="10" fill="{color}" stroke="{INK}" stroke-width="10"/>' + "".join(brush([(x0 + 48 + i * 30, top - neck + 8), (x0 + 48 + i * 30, top - 2)], 4, 4, INK, extra='opacity=".45"') for i in range(11))


def jars():
    a = '<rect x="48" y="900" width="1224" height="630" fill="#0a1138"/><rect x="48" y="900" width="1224" height="630" fill="url(#dot9)" opacity=".4"/>'
    a += p6.rays(952, 1240, 80, 1300, 34, "#2f7fe8", .34) + '<circle cx="952" cy="1240" r="360" fill="url(#halo11)" opacity=".7"/>'
    a += f'<rect x="40" y="1470" width="1240" height="70" fill="#5a3524" stroke="{INK}" stroke-width="9"/>' + brush([(48, 1482), (1272, 1482)], 6, 6, "#c98a5e")
    return a + jar(368, 1474, .24, GOLD, 1) + jar(952, 1474, .72, BLUE, 2)


def holding_it_in():
    a = '<rect x="48" y="1550" width="1224" height="442" fill="url(#glow13)"/><circle cx="1130" cy="1800" r="330" fill="url(#sun13)"/>' + p6.rays(1130, 1800, 60, 1300, 30, "#fff3cf", .16)
    a += '<g opacity=".55">' + '<path d="M40,1900 L1290,1880 L1290,2010 L40,2010Z" fill="#2c1730"/>' + "".join(hut(x, 1908, 1.2) for x in (640, 830, 1020, 1210)) + "</g>"
    return a + f'<g transform="translate(330 1738) rotate(-3) scale(.78)">{ngufor.bust("hold")}</g>'


def main(out):
    arts = [dawn(), hut_room(), forceps(), jars(), holding_it_in()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{ngufor.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o += [cap(66, 226, ["72 nights in Benin."], 30), cap(66, 488, ["Dawn."], 28), cap(758, 488, ["Count every one."], 28),
          cap(66, 918, ["Old net: about 1 in 4."], 29), cap(690, 918, ["New net: almost 3 in 4."], 31, "#bfe6ff"),
          sfx(368, 1240, "24%", 100, -4, "#fff3b0", "#a86208"), sfx(952, 1330, "72%", 172, -4, "#ffffff", "#1550d8"),
          cap(694, 1590, ["“We wanted to contain", "our excitement at first.”"], 30, "#ffffff"), m.tag(1020, 1722, "Dr. Corine Ngufor", 26)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
