"""Finished art, page 1: Cold open. Usage: python3 art_page01.py OUT.svg

Readable without words: a hut at night, a person under a net, eyes that can't
close, something in the wall, and its shadow. Never show the villain clearly:
page 4 is the reveal.
"""
import math
import random
import sys
from pathlib import Path

import art_page03 as p3
import art_page04 as p4
import art_page05 as p5
import art_page06 as p6
import art_page08 as p8
import art_page09 as p9
import art_page11 as p11
import art_page13 as p13
import maps
import mechanism as m
import ngufor
from ink import INK, bez, brush, feather, poly

W, H = 1320, 2040
box = p6.box
MAPS = [box(48, 48, 443, 322), box(463, 48, 857, 322), box(877, 48, 1272, 322)]
PANELS = MAPS + [box(48, 342, 1272, 890), box(48, 910, 600, 1200), box(620, 910, 1272, 1200), box(48, 1220, 1272, 1460), box(48, 1480, 1272, 1992)]
COVE = (2.3, 7.233)  # 7 deg 14 min N, 2 deg 18 min E, from the 2016 study
GOLD, BLUE = p13.GOLD, p13.BLUE

DEFS = '''<defs>
<linearGradient id="room1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9793a"/><stop offset=".55" stop-color="#6a3428"/><stop offset="1" stop-color="#1f1026"/></linearGradient>
<radialGradient id="wall1" cx=".5" cy="1" r="1"><stop offset="0" stop-color="#ffd27a"/><stop offset=".45" stop-color="#c8703a"/><stop offset="1" stop-color="#2a1228"/></radialGradient>
<linearGradient id="skin1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3c2014"/><stop offset=".5" stop-color="#7a4a2e"/><stop offset="1" stop-color="#b0713f"/></linearGradient>
<linearGradient id="brick1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2140"/><stop offset="1" stop-color="#4a2c3a"/></linearGradient>
<filter id="shade1" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .07  0 0 0 0 .02  0 0 0 0 .08  0 0 0 1 0"/></filter>
<filter id="soft1" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB"><feColorMatrix values="0 0 0 0 .1  0 0 0 0 .02  0 0 0 0 .08  0 0 0 .86 0"/><feGaussianBlur stdDeviation="4"/></filter>
</defs>'''


def lantern(x, y, s):
    a = f'<g transform="translate({x} {y}) scale({s})"><circle cy="-60" r="190" fill="url(#lamp)"/><circle cy="-60" r="80" fill="#ffe9a0" opacity=".55" filter="url(#b18)"/>'
    a += f'<path d="M-34,-104 Q0,-176 34,-104" fill="none" stroke="{INK}" stroke-width="8"/><path d="M-30,-14 Q-46,-60 -26,-96 L26,-96 Q46,-60 30,-14Z" fill="#fff3b8" stroke="{INK}" stroke-width="8"/>'
    a += p6.flame(0, -24, 26, 52, 3, "#ff9a2e") + p6.flame(0, -24, 13, 28, 2, "#fffbe0")
    return a + f'<rect x="-38" y="-18" width="76" height="24" rx="6" fill="#8a3a2a" stroke="{INK}" stroke-width="8"/><rect x="-28" y="-112" width="56" height="18" rx="5" fill="#8a3a2a" stroke="{INK}" stroke-width="7"/></g>'


def fly_in():
    """Three steps down from space, each one framed inside the last."""
    a = '<rect x="48" y="48" width="395" height="274" fill="#060a24"/>'
    r = random.Random(6)
    a += "".join(f'<circle cx="{r.uniform(52, 440):.0f}" cy="{r.uniform(52, 318):.0f}" r="{r.uniform(1.2, 3.4):.1f}" fill="#fff"/>' for _ in range(60))
    return [a + maps.globe(262, 192, 118, "Benin"), maps.region(MAPS[1], 0, 11, 24, "Benin"), maps.region(MAPS[2], 2.3, 8.9, 8.4, "Benin") + maps.pin(*maps.frame(MAPS[2], 2.3, 8.9, 8.4)(*COVE), .8)]


def zooms():
    """Frames and lines that carry the eye from map to map."""
    def hop(x, y, w, h, tx):
        a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#fff" stroke-width="6"/>'
        return a + brush([(x + w, y), (tx, 52)], 5, 5, "#fff") + brush([(x + w, y + h), (tx, 318)], 5, 5, "#fff")
    return hop(193, 144, 70, 47, 463) + hop(655, 160, 60, 42, 877)


def outside():
    a = '<rect x="48" y="48" width="1224" height="632" fill="url(#night11)"/><circle cx="960" cy="300" r="330" fill="#6f8fe0" opacity=".25" filter="url(#b18)"/><circle cx="960" cy="300" r="176" fill="#fbf6df"/>'
    a += "".join(f'<circle cx="{960 + dx}" cy="{300 + dy}" r="{q}" fill="#d9d2b4"/>' for dx, dy, q in ((-66, -50, 28), (54, 40, 40), (-30, 78, 18), (80, -70, 16)))
    r = random.Random(2)
    a += "".join(f'<circle cx="{r.uniform(60, 1262):.0f}" cy="{r.uniform(60, 440):.0f}" r="{r.uniform(1.3, 4):.1f}" fill="#fff" opacity="{r.uniform(.5, 1):.2f}"/>' for _ in range(90))
    a += '<path d="M40,520 Q300,486 640,508 T1290,496 L1290,700 L40,700Z" fill="#0d1230"/>'
    for x, s in ((130, .8), (292, .9), (1192, .9), (1046, .8)):
        a += f'<g opacity=".75">{p13.hut(x, 548, s)}</g>'
    a += '<path d="M40,610 Q600,580 1290,606 L1290,700 L40,700Z" fill="#070a1c"/>'
    # the lit hut: warm door, one person going in
    a += p13.hut(660, 632, 2.5) + '<g transform="translate(660 632) scale(2.5)"><rect x="-12" y="-54" width="24" height="46" fill="#ffd27a"/><rect x="-42" y="-54" width="18" height="7" fill="#ffd27a"/><rect x="24" y="-54" width="18" height="7" fill="#ffd27a"/></g>'
    a += poly([(628, 610), (692, 610), (800, 700), (520, 700)], "#ffd27a", 'opacity=".4"')
    a += f'<circle cx="656" cy="526" r="13" fill="{INK}"/><path d="M640,612 L638,560 Q640,540 656,540 Q672,540 674,560 L676,612Z" fill="{INK}"/>' + brush([(672, 552), (690, 574), (694, 588)], 9, 6) + '<circle cx="696" cy="596" r="26" fill="#ffe9a0" opacity=".7" filter="url(#b6)"/><circle cx="696" cy="596" r="8" fill="#fffbe0"/>'
    for _ in range(46):  # the swarm, only specks
        t, d = r.random() * math.tau, r.uniform(40, 330)
        x, y, s = 960 + math.cos(t) * d, 300 + math.sin(t) * d * .7, r.uniform(.4, 1.1)
        a += f'<use href="#mozz" transform="translate({x:.0f} {y:.0f}) rotate({r.randint(-30, 30)}) scale({s:.2f})"/>'
    return a


def lying_down():
    a = '<rect x="48" y="700" width="552" height="390" fill="url(#room1)"/>'
    a += "".join(brush([(48, y), (600, y + 5)], 1.5, 3, "#2a1420", extra='opacity=".4"') for y in range(730, 1010, 46))
    a += '<path d="M40,1012 L610,1012 L610,1100 L40,1100Z" fill="#3a1c1c"/>'
    a += f'<rect x="484" y="822" width="92" height="17" fill="#0a0e2a" stroke="{INK}" stroke-width="6"/>'  # the slot
    return a + p3.bed(404, 1066, .68, GOLD, BLUE) + lantern(116, 1072, .8)


def awake():
    """Eyes wide open behind the net."""
    cx, cy = 946, 916
    a = '<rect x="620" y="700" width="652" height="390" fill="url(#skin1)"/>'
    a += p6.smooth([(620, 700), (760, 700), (700, 800), (690, 920), (720, 1090), (620, 1090)], "#1f0f0c", 'opacity=".6"')
    a += feather(bez((716, 760), (694, 860), (700, 980), (730, 1080), 18), 70, -1, 1, 11)
    a += f'<g transform="translate({cx} {cy}) scale(2.35)">{ngufor.eye(-1, "worry")}{ngufor.eye(1, "worry")}{ngufor.brow(-1, "worry")}{ngufor.brow(1, "worry")}'
    a += brush(bez((-17, -18), (-13, 14), (-18, 36), (-27, 60), 12), 1.5, 5, "#2b140d") + brush([(9, -12), (10, 40)], 3, 7, "#e0a070", extra='opacity=".6"')
    a += "".join(brush(bez((-34, y), (-10, y - 6), (12, y - 6), (36, y), 8), 1, 2.6, "#2b140d") for y in (-92, -80)) + "</g>"
    a += '<path d="M1214,770 C1222,792 1234,800 1234,816 A18,18 0 1 1 1198,816 C1198,800 1208,792 1214,770Z" fill="#bfe6ff" stroke="#0a0810" stroke-width="6"/>'
    for i in range(18):  # the net, close to the face
        x = 596 + i * 42
        a += brush([(x, 690), (x + 20, 1100)], 9, 9, INK, extra='opacity=".35"') + brush([(x, 690), (x + 20, 1100)], 4, 4, BLUE if i % 2 else GOLD, extra='opacity=".8"')
    for i in range(11):
        y = 690 + i * 42
        a += brush([(610, y), (1282, y + 12)], 9, 9, INK, extra='opacity=".35"') + brush([(610, y), (1282, y + 12)], 4, 4, BLUE if i % 2 else GOLD, extra='opacity=".8"')
    return a


def slot():
    """A gap under the roof. Two red eyes fill it."""
    a = '<rect x="48" y="1110" width="1224" height="310" fill="url(#brick1)"/>'
    r = random.Random(8)
    for row in range(5):
        y = 1110 + row * 64
        a += brush([(48, y), (1272, y + r.uniform(-4, 4))], 4, 4, "#140c20")
        a += "".join(brush([(x, y), (x + r.uniform(-4, 4), y + 64)], 4, 4, "#140c20") for x in range(60 + (row % 2) * 80, 1280, 160))
    hole = [(250, 1196), (1070, 1188), (1078, 1338), (244, 1344)]
    a += poly([(236, 1182), (1084, 1174), (1094, 1352), (230, 1358)], "#0c0716") + f'<clipPath id="hole1">{poly(hole, "#000")}</clipPath><g clip-path="url(#hole1)"><rect x="230" y="1170" width="870" height="190" fill="url(#night11)"/><circle cx="884" cy="1260" r="120" fill="#fbf6df" opacity=".85"/>'
    a += f'<g transform="translate(330 844) scale(.5)" filter="url(#shade1)">{p4.resistance()}</g></g>'
    for x in (566, 754):
        ex, ey = 330 + x * .5, 844 + 868 * .5
        a += f'<g clip-path="url(#hole1)"><ellipse cx="{ex}" cy="{ey - 14}" rx="62" ry="66" fill="#ff2a1a" opacity=".55" filter="url(#b18)"/><ellipse cx="{ex}" cy="{ey - 14}" rx="33" ry="38" fill="#ff4a2c"/><ellipse cx="{ex}" cy="{ey - 14}" rx="18" ry="22" fill="#ffd0a0"/></g>'
    for d in (-1, 1):  # hooked feet over the ledge
        for off in (190, 268):
            x = 660 + d * off
            c = bez((660 + d * 112, 1318), (x - d * 30, 1206), (x + d * 24, 1290), (x + d * 6, 1398), 16)
            a += brush(c, 24, 11) + brush(c, 4, 2, "#c23a2a") + brush(bez((x + d * 6, 1394), (x + d * 6, 1408), (x - d * 10, 1410), (x - d * 14, 1398), 6), 9, 2)
    return a


def shadow():
    a = '<rect x="48" y="1440" width="1224" height="552" fill="url(#wall1)"/>' + p6.rays(660, 1990, 60, 1300, 26, "#fff0b8", .12)
    a += "".join(brush([(48, y), (1272, y + 5)], 2, 3, "#3a1a20", extra='opacity=".35"') for y in range(1480, 1880, 54))
    a += '<path d="M40,1890 L1290,1890 L1290,2000 L40,2000Z" fill="#4a2420"/>'
    a += f'<g transform="translate(94 1236) scale(.858 .45)" filter="url(#soft1)">{p4.resistance()}</g>'
    return a + p3.bed(660, 1972, .7, GOLD, BLUE) + lantern(930, 1978, .62)


def main(out):
    down = lambda art, dy: f'<g transform="translate(0 {dy})">{art}</g>'
    arts = fly_in() + [down(outside(), 254), down(lying_down(), 106), down(awake(), 160), down(slot(), 56), shadow()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{ngufor.DEFS}{maps.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o += [sfx(420, 452, "THE NIGHT", 116, -3, "#ffffff", "#1550d8"), sfx(420, 566, "SHIELD", 134, -3, "#ffffff", "#1550d8"),
          zooms(), cap(62, 266, ["Africa"], 24, "#bfe6ff"), cap(477, 266, ["Benin"], 24), cap(891, 266, ["Cové"], 24, "#ffc7b8"),
          cap(66, 822, ["2015. Cové, Benin."], 30, "#bfe6ff"),
          cap(62, 924, ["Tonight, someone", "has volunteered..."], 26),
          sfx(150, 1262, "eeee", 44, 4, "#ffd0a0", "#7a1c18"), sfx(1080, 1444, "eeeEEEE", 70, -5, "#ffe0b0", "#c62f22"),
          cap(66, 1498, ["...to sleep with the enemy."], 34)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
