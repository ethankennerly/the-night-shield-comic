"""Finished art, page 2: Cameroon, years earlier. Usage: python3 art_page02.py OUT.svg

Readable without words: a feverish child, then one sibling, then another, the
same bed each time. Then the page opens up, and she holds the enemy to the sun.
Only what the sources say: siblings, malaria again and again, and collecting
mosquitoes as a student. No parents, town or dates are given, so none are shown.
"""
import math
import random
import sys
from pathlib import Path

import art_page01 as p1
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
smooth = p6.smooth
PANELS = [box(48, 48, 443, 322), box(463, 48, 857, 322), box(877, 48, 1272, 322), box(48, 342, 1272, 760),
          box(48, 780, 443, 1110), box(463, 780, 857, 1110), box(877, 780, 1272, 1110), box(48, 1130, 1272, 1992)]
LINE = f'stroke="{INK}" stroke-linejoin="round"'

DEFS = '''<defs>
<linearGradient id="dusk2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5a2a5e"/><stop offset=".6" stop-color="#e0683e"/><stop offset="1" stop-color="#ffc25e"/></linearGradient>
<linearGradient id="fever2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a1836"/><stop offset=".5" stop-color="#8a3430"/><stop offset="1" stop-color="#f0a04a"/></linearGradient>
<linearGradient id="sun2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7fb0"/><stop offset=".45" stop-color="#ffc46a"/><stop offset=".72" stop-color="#fff0b0"/><stop offset="1" stop-color="#ffb04a"/></linearGradient>
<linearGradient id="shirt2" x1="0" y1="0" x2="1" y2=".2"><stop offset="0" stop-color="#1d6a5c"/><stop offset="1" stop-color="#4fc09a"/></linearGradient>
<linearGradient id="arm2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6d3f28"/><stop offset="1" stop-color="#c98a5e"/></linearGradient>
<linearGradient id="tube2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#ffffff" stop-opacity=".75"/><stop offset=".25" stop-color="#dff6ff" stop-opacity=".2"/><stop offset=".8" stop-color="#dff6ff" stop-opacity=".2"/><stop offset="1" stop-color="#ffffff" stop-opacity=".6"/></linearGradient>
</defs>'''


# ---------- the parts ----------
def drop(x, y, s):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0,-20 C3,-8 12,-2 12,8 A12,12 0 1 1 -12,8 C-12,-2 -3,-8 0,-20Z" fill="#cdeeff" stroke="{INK}" stroke-width="5"/>'


def child(hair):
    """A sick child's face, seen from the front, eyes shut. Origin between the eyes."""
    a = ""
    if hair == "puffs":
        for d in (-1, 1):
            a += f'<circle cx="{d * 112}" cy="-118" r="56" fill="url(#hairN)" {LINE} stroke-width="8"/>' + "".join(brush(bez((d * (88 + k * 16), -150), (d * (100 + k * 18), -140), (d * (106 + k * 16), -120), (d * (100 + k * 16), -100), 8), 2, 5, "#5f78b8") for k in range(3))
    if hair == "braids":
        for d in (-1, 1):
            a += "".join(f'<ellipse cx="{d * (128 + k * 3)}" cy="{-30 + k * 44}" rx="20" ry="27" fill="#15152a" {LINE} stroke-width="6"/>' for k in range(4)) + f'<circle cx="{d * 141}" cy="142" r="13" fill="#ffd23c" {LINE} stroke-width="5"/>'
    for d in (-1, 1):
        a += f'<ellipse cx="{d * 126}" cy="16" rx="20" ry="30" fill="#8a5437" {LINE} stroke-width="7"/>'
    face = [(0, -150), (72, -138), (116, -86), (128, -14), (122, 50), (92, 106), (44, 138), (0, 146), (-44, 138), (-92, 106), (-122, 50), (-128, -14), (-116, -86), (-72, -138)]
    a += smooth(face, "url(#skinN)", f'{LINE} stroke-width="8"')
    a += smooth([(-114, -80), (-126, -14), (-120, 50), (-91, 104), (-44, 136), (-60, 100), (-86, 50), (-92, -10)], "#4a2517", 'opacity=".5"')
    for d in (-1, 1):  # fever
        a += f'<ellipse cx="{d * 72}" cy="52" rx="34" ry="21" fill="#e2442e" opacity=".5" filter="url(#b6)"/>' + "".join(brush([(d * 58 + k * 12, 44), (d * 58 + k * 12 - 8, 62)], 3, 1, "#7a1c18") for k in range(3))
        a += ngufor.eye(d, "tired") + ngufor.brow(d, "worry")
    a += brush(bez((-18, 56), (-14, 68), (14, 68), (18, 56), 10), 4, 4) + '<ellipse cx="4" cy="44" rx="10" ry="7" fill="#f0c39a" opacity=".7"/>'
    a += smooth([(-28, 102), (0, 92), (28, 102), (14, 112), (-14, 112)], "#5b1f22", f'{LINE} stroke-width="5"')
    crown = [(-126, -34), (-134, -110), (-84, -172), (0, -188), (84, -172), (134, -110), (126, -34), (96, -88), (44, -112), (0, -106), (-44, -112), (-96, -88)]
    a += smooth(crown, "url(#hairN)", f'{LINE} stroke-width="8"')
    if hair != "short":
        a += brush([(0, -186), (0, -110)], 5, 3, "#8a5437")
    a += brush(bez((-96, -124), (-70, -156), (-40, -168), (-14, -168)), 3, 8, "#5f78b8") + brush(bez((30, -166), (70, -158), (98, -132), (112, -96)), 4, 9, "#ffc98a")
    return a + drop(-52, -78, 1) + drop(64, -86, .8) + drop(96, 20, .8)


def in_bed(x, y, s, hair, blanket, shade):
    """The same bed each time: head at picture left, no net."""
    a = f'<g transform="translate({x} {y}) scale({s})">'
    a += f'<rect x="-250" y="118" width="1100" height="60" rx="10" fill="#6a4a3a" {LINE} stroke-width="10"/><rect x="-236" y="74" width="1080" height="64" rx="22" fill="#e6dcc8" {LINE} stroke-width="9"/>'
    a += smooth([(-240, 60), (-214, -44), (-90, -60), (110, -30), (170, 40), (150, 104), (-60, 116), (-210, 108)], "#fbf4e4", f'{LINE} stroke-width="9"') + "".join(brush(p, 2, 5, "#a89a84") for p in (bez((-204, 60), (-170, 84), (-120, 92), (-80, 92)), bez((60, 86), (100, 80), (130, 60), (144, 34))))
    a += f'<g transform="rotate(-78)">{child(hair)}</g>'
    a += smooth([(128, 128), (120, 40), (152, -70), (270, -140), (420, -112), (640, -84), (900, -96), (900, 128)], blanket, f'{LINE} stroke-width="10"')
    a += smooth([(128, 128), (126, 60), (240, 40), (500, 70), (900, 50), (900, 128)], shade, 'opacity=".6"')
    for p in (bez((172, -64), (190, -20), (196, 30), (184, 90)), bez((286, -132), (300, -70), (330, -20), (330, 60)), bez((430, -104), (440, -50), (480, -10), (490, 50)), bez((620, -80), (630, -40), (660, 0), (668, 60))):
        a += brush(p, 3, 9)
    # shivers
    return a + "".join(brush(bez((250 + k * 40, -176 - k * 4), (262 + k * 40, -190), (274 + k * 40, -170), (288 + k * 40, -186), 8), 5, 5, "#fff", extra='opacity=".85"') for k in range(3)) + "</g>"


def finger(p, w, color="url(#arm2)", shine="#eab78c"):
    d = "M" + " L".join(f"{x},{y}" for x, y in p)
    line = f'<path d="{d}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'{line} stroke="{INK}" stroke-width="{w + 14}"/>{line} stroke="#a86a44" stroke-width="{w}"/>' + brush([(x, y - w * .2) for x, y in p], 7, 4, shine)


def shirt():
    a = smooth([(-52, 130), (52, 130), (58, 230), (96, 300), (0, 380), (-96, 300), (-58, 230)], "url(#neckN)", f'{LINE} stroke-width="7"')
    a += smooth([(-60, 150), (0, 206), (60, 150), (56, 214), (0, 246), (-56, 214)], "#2b140d", 'opacity=".62"')
    a += smooth([(-84, 268), (-190, 304), (-290, 350), (-340, 450), (-360, 700), (360, 700), (340, 450), (290, 350), (190, 304), (84, 268), (50, 330), (0, 350), (-50, 330)], "url(#shirt2)", f'{LINE} stroke-width="9"')
    a += brush(bez((-84, 268), (-54, 356), (54, 356), (84, 268), 14), 18, 18) + brush(bez((-84, 268), (-54, 356), (54, 356), (84, 268), 14), 8, 8, "#ffd23c")
    for d in (-1, 1):  # field pack straps
        p = bez((d * 176, 300), (d * 196, 400), (d * 200, 520), (d * 190, 690), 12)
        a += brush(p, 62, 62) + brush(p, 46, 46, "#c9793a") + brush([(x - 12, y) for x, y in p], 5, 5, "#ffd9a0")
    return a


# ---------- panels ----------
def fly_in():
    a = '<rect x="48" y="48" width="395" height="274" fill="#060a24"/>'
    r = random.Random(9)
    a += "".join(f'<circle cx="{r.uniform(52, 440):.0f}" cy="{r.uniform(52, 318):.0f}" r="{r.uniform(1.2, 3.4):.1f}" fill="#fff"/>' for _ in range(60))
    x, y = maps.frame(PANELS[1], 8, 7, 18)(2.3, 9.4)
    return a + maps.globe(245, 185, 118, "Cameroon"), maps.region(PANELS[1], 8, 7, 18, "Cameroon") + m.tag(x, y, "Benin", 20)


def zoom():
    x, y, w, h = 206, 165, 54, 38
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#fff" stroke-width="6"/>' + brush([(x + w, y), (463, 52)], 5, 5, "#fff") + brush([(x + w, y + h), (463, 318)], 5, 5, "#fff")


def village():
    a = '<rect x="877" y="48" width="395" height="274" fill="url(#dusk2)"/><circle cx="1150" cy="196" r="74" fill="#ffe08a"/>' + p6.rays(1150, 196, 84, 420, 24, "#ffe9b0", .2)
    a += '<path d="M860,262 Q1060,240 1290,258 L1290,330 L860,330Z" fill="#2c1730"/>' + p13.hut(960, 290, 1.05) + p13.hut(1090, 282, .7)
    r = random.Random(5)
    for _ in range(18):
        x, y = 1150 + r.uniform(-130, 110), 180 + r.uniform(-80, 70)
        a += f'<use href="#mozz" transform="translate({x:.0f} {y:.0f}) rotate({r.randint(-30, 30)}) scale({r.uniform(.35, .85):.2f})"/>'
    return a


def fever():
    a = '<rect x="48" y="342" width="1224" height="418" fill="url(#fever2)"/>'
    a += "".join(brush([(48, y), (1272, y + 5)], 2, 3, "#2a1020", extra='opacity=".35"') for y in range(376, 640, 48))
    a += f'<g transform="translate(930 462) scale(.27)" filter="url(#soft1)" opacity=".85">{p3.bug("wild", "fly", 0)}</g>'
    return a + in_bed(330, 586, 1.06, "puffs", "#4a7fc4", "#23407c")


def sibling(i):
    (x0, y0), (x1, y1) = PANELS[4 + i][0], PANELS[4 + i][2]
    hair, blanket, shade = (("puffs", "#4a7fc4", "#23407c"), ("short", "#4aa070", "#1c5a3c"), ("braids", "#c9803a", "#7a4416"))[i]
    wall = ("#b04a34", "#7e3440", "#472448")[i]
    a = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{wall}"/>' + "".join(brush([(x0, y), (x1, y + 3)], 2, 2, "#1f0c1c", extra='opacity=".35"') for y in range(y0 + 26, y1, 40))
    a += in_bed(x0 + 118, y1 - 76, .47, hair, blanket, shade)
    s = (.05, .085, .13)[i]  # closer every time
    return a + p3.use("fly3", x1 - 96 - i * 12, y0 + 122 + i * 8, s, 8, True)


def hooked():
    sx, sy = 880, 1500
    a = '<rect x="48" y="1130" width="1224" height="862" fill="url(#sun2)"/>' + p6.rays(sx, sy, 230, 1400, 36, "#fff8d8", .34)
    a += f'<circle cx="{sx}" cy="{sy}" r="330" fill="#fff6cc" opacity=".6" filter="url(#b18)"/><circle cx="{sx}" cy="{sy}" r="250" fill="#fffbe6"/>'
    a += '<path d="M40,1760 Q300,1700 620,1746 T1290,1724 L1290,2000 L40,2000Z" fill="#2f7a5a"/><path d="M40,1810 Q560,1780 1290,1800 L1290,2000 L40,2000Z" fill="#bfe8dc"/>'
    a += "".join(brush([(x, y), (x + w, y)], 2, 7, "#ffffff", extra='opacity=".85"') for x, y, w in ((760, 1826, 260), (940, 1852, 200), (700, 1880, 180), (1040, 1896, 190), (90, 1840, 120)))
    r = random.Random(14)
    for k in range(46):  # reeds
        x = r.choice((r.uniform(40, 150), r.uniform(1080, 1290)))
        top = r.uniform(1600, 1760)
        a += brush(bez((x, 2000), (x + 6, 1900), (x + r.uniform(-20, 20), 1800), (x + r.uniform(-50, 50), top), 8), 15, 1, r.choice(("#0f3a30", "#17513f", "#1f6a4c")))
    for x, y, s, f in ((620, 1230, .07, False), (1160, 1290, .09, True), (1090, 1190, .05, False), (560, 1340, .05, True)):
        a += p3.use("fly3", x, y, s, 0, f)
    # her: open air, not a lab coat, and younger, so no smile lines
    her = ngufor.bust("smile").replace(ngufor.coat(), shirt())
    for d in (-1, 1):
        her = her.replace(brush(ngufor.mir(bez((42, 66), (62, 78), (74, 94), (76, 114), 12), d), 2, 5, "#4a2517"), "")
    a += f'<g transform="translate(352 1560) rotate(4) scale(.96)">{her}</g>'
    # the arm and the tube, held up against the sun
    arm = bez((640, 2060), (700, 1970), (790, 1900), (842, 1800), 14)
    a += brush(arm, 168, 104) + brush(arm, 148, 86, "#8a5437") + brush([(x + 26, y + 6) for x, y in arm], 34, 20, "#c98a5e")
    a += f'<circle cx="852" cy="1772" r="70" fill="#8a5437" stroke="{INK}" stroke-width="9"/>'
    a += '<g transform="translate(880 1500) rotate(9)">'
    a += f'<path d="M-104,-250 L-104,226 A104,104 0 0 0 104,226 L104,-250Z" fill="#eafaff" opacity=".35"/><g transform="translate(2 10) rotate(-14) scale(.112)">{p3.bug("wild")}</g>'
    a += f'<path d="M-104,-250 L-104,226 A104,104 0 0 0 104,226 L104,-250Z" fill="url(#tube2)" stroke="{INK}" stroke-width="12"/>' + brush([(-72, -210), (-72, 210)], 9, 18, "#fff", extra='opacity=".9"')
    a += f'<rect x="-120" y="-296" width="240" height="62" rx="16" fill="#e8743a" stroke="{INK}" stroke-width="11"/>' + brush([(-98, -280), (96, -280)], 9, 9, "#ffd0a0") + "</g>"
    return a + "".join(finger([(780, 1716 + k * 44), (850, 1702 + k * 44), (926, 1716 + k * 42)], 38) for k in range(3))


def main(out):
    globe, region = fly_in()
    arts = [globe, region, village(), fever()] + [sibling(i) for i in range(3)] + [hooked()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{p3.DEFS}{p1.DEFS}{ngufor.DEFS}{maps.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap = p9.caption
    white = "#ffffff"
    o += [zoom(), cap(62, 266, ["Africa"], 24, "#bfe6ff"), cap(477, 266, ["Cameroon"], 24), cap(891, 62, ["Years earlier."], 24, "#bfe6ff"),
          cap(716, 640, ["“I was condemned to", "suffer from malaria.”"], 34, white),
          cap(60, 792, ["“My siblings and I would", "just keep having malaria..."], 19, white), cap(477, 794, ["...and malaria..."], 24, white), cap(891, 794, ["...and malaria.”"], 24, white),
          cap(66, 1150, ["She had planned on physics or math."], 30), cap(808, 1908, ["Then she caught one."], 30)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
