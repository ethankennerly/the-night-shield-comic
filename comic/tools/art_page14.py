"""Finished art, page 14: The proof. Usage: python3 art_page14.py OUT.svg

Readable without words: two places on a map; twenty sick faces against eleven;
a big yes; trucks full of nets; huts glowing blue across the night, and the
smile she held back on page 13.

Numbers: Tanzania 44% fewer cases (Mosha 2022), Benin 46% (Accrombessi 2023),
so 20 cases become about 11. The 13 million is an estimate, against standard
nets, for all the new dual-insecticide nets together (Global Fund, 2024).
"""
import math
import random
import sys
from pathlib import Path

import art_page02 as p2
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
from ink import INK, bez, brush, poly

W, H = 1320, 2040
box, smooth, LINE = p6.box, p6.smooth, p2.LINE
GOLD, BLUE = p13.GOLD, p13.BLUE
PANELS = [box(48, 48, 1272, 430), box(48, 450, 650, 1010), box(670, 450, 1272, 1010), box(48, 1030, 500, 1360), box(520, 1030, 1272, 1360), box(48, 1380, 1272, 1992)]
HAIR = ("puffs", "short", "braids")
VIEW = (18, 1, 30)  # map center and height, in degrees


def well(hair):
    """The same child as p2.child(), awake and well."""
    a = p2.child(hair)
    for x, y, s in ((-52, -78, 1), (64, -86, .8), (96, 20, .8)):
        a = a.replace(p2.drop(x, y, s), "")
    for d in (-1, 1):
        a = a.replace(f'<ellipse cx="{d * 72}" cy="52" rx="34" ry="21" fill="#e2442e" opacity=".5" filter="url(#b6)"/>', "")
        a = a.replace("".join(brush([(d * 58 + k * 12, 44), (d * 58 + k * 12 - 8, 62)], 3, 1, "#7a1c18") for k in range(3)), "")
        a = a.replace(ngufor.eye(d, "tired") + ngufor.brow(d, "worry"), ngufor.eye(d, "smile") + ngufor.brow(d, "smile"))
    old = smooth([(-28, 102), (0, 92), (28, 102), (14, 112), (-14, 112)], "#5b1f22", f'{LINE} stroke-width="5"')
    assert old in a
    return a.replace(old, smooth([(-52, 84), (-20, 90), (20, 90), (52, 84), (34, 114), (0, 126), (-34, 114)], "#fffaf2", f'{LINE} stroke-width="7"'))


DEFS = '''<defs>
<linearGradient id="road14" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fa8d8"/><stop offset=".7" stop-color="#ffe2a0"/><stop offset="1" stop-color="#ffc46a"/></linearGradient>
''' + "".join(f'<g id="sick{i}">{p2.child(h)}</g><g id="well{i}">{well(h)}</g>' for i, h in enumerate(HAIR)) + "</defs>"


# ---------- panels ----------
def where():
    a = maps.region(PANELS[0], *VIEW, "Benin")
    at = maps.frame(PANELS[0], *VIEW)
    for ring in maps.shapes("africa")["United Republic of Tanzania"]:
        pts = [at(*p) for p in ring]
        a += poly(pts, maps.LIT, f'stroke="{maps.LIT}" stroke-width="22" opacity=".5" filter="url(#b6)"') + poly(pts, maps.LIT, f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')
    return a + maps.pin(*at(2.2, 7.2), 1.05) + maps.pin(*at(33.1, -2.9), 1.05)


def faces(new):
    """Twenty children. With the new net, nine of them stay well."""
    x0 = 670 if new else 48
    a = f'<rect x="{x0}" y="450" width="602" height="560" fill="{"#123a86" if new else "#8a5a1c"}"/>' + p6.rays(x0 + 301, 740, 60, 700, 26, BLUE if new else GOLD, .22)
    ok = {1, 3, 5, 9, 11, 12, 14, 16, 18} if new else set()
    for k in range(20):
        x, y = x0 + 73 + (k % 5) * 114, 590 + (k // 5) * 108
        fine = k in ok
        a += f'<circle cx="{x}" cy="{y}" r="52" fill="{"#dff4ff" if fine else "#c62f22"}" stroke="{INK}" stroke-width="6"/>'
        a += f'<use href="#{"well" if fine else "sick"}{k % 3}" transform="translate({x} {y + 4}) scale(.285)"/>'
    return a


def yes():
    a = '<rect x="48" y="1030" width="452" height="330" fill="#e9dcc0"/>' + p6.rays(274, 1220, 60, 480, 24, "#ffffff", .5)
    a += '<g transform="rotate(-5 274 1230)">' + f'<rect x="146" y="1112" width="270" height="290" fill="{INK}" opacity=".35"/><rect x="136" y="1102" width="270" height="290" fill="#fffdf6" stroke="{INK}" stroke-width="8"/>'
    a += "".join(brush([(164, y), (164 + w, y)], 7, 7, "#a9b2c0") for y, w in ((1132, 150), (1160, 210), (1188, 214), (1216, 190), (1244, 214), (1272, 206), (1300, 180), (1328, 214))) + "</g>"
    tick = [(170, 1232), (246, 1310), (400, 1130)]
    a += brush(tick[:2], 74, 74) + brush(tick[1:], 74, 56) + f'<circle cx="246" cy="1310" r="37" fill="{INK}"/>' + brush(tick[:2], 50, 50, "#1f9d5a") + brush(tick[1:], 50, 34, "#1f9d5a") + '<circle cx="246" cy="1310" r="25" fill="#1f9d5a"/>'
    return a + brush([(262, 1276), (382, 1138)], 8, 5, "#b8f5cf")


def truck(x, y, s):
    """Drives to the right. (x, y) is the road under the middle."""
    a = f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="4" rx="220" ry="16" fill="#3a1c18" opacity=".45"/>'
    for i in range(12):  # bundles of folded nets
        bx, by, c = -196 + (i % 4) * 66, -96 - (i // 4) * 42, BLUE if (i + i // 4) % 2 else GOLD
        a += f'<rect x="{bx}" y="{by}" width="62" height="40" rx="10" fill="{c}" stroke="{INK}" stroke-width="7"/>' + brush([(bx + 31, by + 3), (bx + 31, by + 37)], 6, 6, "#fff")
    a += f'<rect x="-206" y="-60" width="284" height="30" fill="#7a3a2a" stroke="{INK}" stroke-width="8"/>' + "".join(brush([(q, -190), (q, -58)], 9, 9) for q in (-204, 74))
    a += f'<path d="M84,-32 L84,-176 L152,-176 L186,-108 L212,-98 L212,-32Z" fill="#e8743a" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><path d="M104,-158 L142,-158 L166,-108 L104,-108Z" fill="#cdeeff" stroke="{INK}" stroke-width="6"/><circle cx="204" cy="-66" r="9" fill="#fff6c0" stroke="{INK}" stroke-width="4"/>'
    for q in (-146, -80, 144):
        a += f'<circle cx="{q}" cy="-24" r="32" fill="#1a1a22" stroke="{INK}" stroke-width="7"/><circle cx="{q}" cy="-24" r="13" fill="#c3ccd9"/>'
    return a + "</g>"


def person(x, y, s, shirt, up=True):
    a = f'<g transform="translate({x} {y}) scale({s})">' + brush([(-10, -50), (-14, 0)], 17, 13) + brush([(10, -50), (14, 0)], 17, 13)
    arms = (((-16, -98), (-40, -130), (-36, -164)), ((16, -98), (40, -128), (44, -160))) if up else (((-16, -98), (-32, -74), (-28, -48)), ((16, -98), (40, -128), (44, -160)))
    for p in arms:
        a += brush(p, 18, 13) + brush(p, 9, 6, "#8a5437")
    return a + f'<path d="M-24,-46 L-22,-98 Q0,-116 22,-98 L24,-46Z" fill="{shirt}" stroke="{INK}" stroke-width="6"/><circle cy="-132" r="20" fill="#8a5437" stroke="{INK}" stroke-width="6"/><path d="M-20,-134 A20,20 0 0 1 20,-134 Q0,-146 -20,-134Z" fill="{INK}"/></g>'


def convoy():
    a = '<rect x="520" y="1030" width="752" height="330" fill="url(#road14)"/><path d="M510,1210 Q760,1176 1000,1200 T1290,1190 L1290,1370 L510,1370Z" fill="#5a9a5a"/>'
    a += '<path d="M510,1266 L1290,1240 L1290,1370 L510,1370Z" fill="#c9793a"/>' + brush([(510, 1267), (1290, 1241)], 7, 7) + truck(620, 1262, .4)
    for x, y, q in ((640, 1300, 26), (596, 1312, 34), (548, 1296, 24), (706, 1306, 18)):
        a += f'<circle cx="{x}" cy="{y}" r="{q}" fill="#ffe2b0" opacity=".75"/>'
    a += truck(894, 1334, .92)
    return a + "".join(person(*p) for p in ((1140, 1322, .82, "#4fb8ff"), (1196, 1340, .95, "#ffcb45"), (1246, 1326, .8, "#e2607a", False)))


def night():
    a = '<rect x="48" y="1380" width="1224" height="612" fill="url(#night11)"/>'
    r = random.Random(17)
    a += "".join(f'<circle cx="{r.uniform(52, 1268):.0f}" cy="{r.uniform(1384, 1660):.0f}" r="{r.uniform(1.4, 4):.1f}" fill="#fff" opacity="{r.uniform(.5, 1):.2f}"/>' for _ in range(110))
    a += '<path d="M40,1716 Q500,1660 800,1694 T1290,1676 L1290,2000 L40,2000Z" fill="#0f1a4a"/>'
    huts = []
    for j, (y, s, n) in enumerate(((1730, .38, 9), (1786, .56, 6), (1864, .8, 5), (1968, 1.08, 4))):
        step = 740 / n
        huts += [(560 + step * (i + (.3 if j % 2 else .62)), y, s) for i in range(n)]
    for x, y, s in huts:  # every hut has its own shield of light
        a += f'<circle cx="{x}" cy="{y - 40 * s}" r="{112 * s:.0f}" fill="url(#halo11)" opacity=".75"/>' + p13.hut(x, y, s)
        a += f'<g transform="translate({x} {y}) scale({s})"><rect x="-12" y="-54" width="24" height="46" fill="#ffe08a"/><rect x="-42" y="-54" width="18" height="7" fill="#9fe0ff"/><rect x="24" y="-54" width="18" height="7" fill="#9fe0ff"/></g>'
    a += '<circle cx="300" cy="1700" r="330" fill="url(#halo11)" opacity=".35"/>'
    return a + f'<g transform="translate(296 1690) rotate(-3) scale(.86)">{ngufor.bust("smile")}</g>'


def main(out):
    arts = [where(), faces(False), faces(True), yes(), convoy(), night()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{ngufor.DEFS}{maps.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o += [cap(806, 66, ["Next: whole villages."], 30), cap(66, 318, ["Benin: 46% fewer", "cases in children."], 26, "#bfe6ff"), cap(916, 326, ["Tanzania: 44% fewer", "cases in children."], 24, "#bfe6ff"),
          cap(66, 468, ["For every 20 cases with the old net..."], 21), cap(688, 468, ["...only 11 with the new."], 26, "#bfe6ff"),
          cap(62, 1046, ["2023. World Health Organization:", "“strong recommendation.”"], 18),
          cap(536, 1046, ["Net by net."], 27),
          sfx(900, 1560, "13 MILLION", 124, -3, "#ffffff", "#1550d8"), cap(620, 1396, ["New nets. 17 countries. 2019 to 2022."], 24, "#bfe6ff"), cap(640, 1596, ["malaria cases prevented, by estimate."], 23)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
