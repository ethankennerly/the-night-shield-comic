"""Finished art, page 3: One letter. Usage: python3 art_page03.py OUT.svg

Readable without words. The logic of evolution, in order:
  a teal swarm; one of them carries a red spark
  one rung of her DNA is different, so one part of her gate is different
  nothing happens, until gold nets kill all the others
  she is the only one left standing. Turn the page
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
import art_page13 as p13
import mechanism as m
from ink import INK, bez, brush, poly
from mosquito_side import side

W, H = 1320, 2040
box = p6.box
PANELS = [box(48, 48, 1272, 480), box(48, 500, 443, 850), box(463, 500, 857, 850), box(877, 500, 1272, 850), box(48, 870, 1272, 1310), box(48, 1330, 1272, 1992)]
GOLD = "#ffcb45"


def bug(look, pose="fly", lit=6, brand=False):
    return side(pose, lit, "#ffb45e", brand, False, (720, 470), False, look)


DEFS = f'''<defs>
<linearGradient id="dusk3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1c3e"/><stop offset=".55" stop-color="#1d6a78"/><stop offset="1" stop-color="#9fe0c8"/></linearGradient>
<linearGradient id="gold3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#150d2c"/><stop offset=".6" stop-color="#6a3a24"/><stop offset="1" stop-color="#ffb93a"/></linearGradient>
<radialGradient id="still3" cx=".5" cy=".36" r=".75"><stop offset="0" stop-color="#8a2030"/><stop offset=".35" stop-color="#34122e"/><stop offset="1" stop-color="#05060f"/></radialGradient>
<linearGradient id="beam3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd8b0" stop-opacity=".5"/><stop offset="1" stop-color="#ff7a5a" stop-opacity=".08"/></linearGradient>
<g id="fly3">{bug("wild")}</g><g id="dead3">{bug("wild", "fly", 0)}</g></defs>'''


def use(name, x, y, s, rot=0, flip=False, op=1):
    return f'<use href="#{name}" opacity="{op}" transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({-s if flip else s} {s})"/>'


# ---------- the parts ----------
def dna(x0, x1, cy, amp, turns, odd):
    """A double helix. Every rung is the same, except number `odd`."""
    n = 22
    a, back, front = [], [], []
    for i in range(n + 1):
        t = i / n
        x, ph = x0 + (x1 - x0) * t, t * turns * math.tau + .3
        y = math.sin(ph) * amp
        if abs(y) > amp * .3:
            hot = i == odd
            c1, c2 = ("#ff4a2c", "#ffb08a") if hot else ("#3fb8ae", "#d9fff5")
            if hot:
                back.append(f'<ellipse cx="{x}" cy="{cy}" rx="70" ry="{abs(y) + 50:.0f}" fill="#ff3a1e" opacity=".75" filter="url(#b18)"/>')
            a.append(brush([(x, cy - y), (x, cy + y)], 26 if hot else 21, 26 if hot else 21) + brush([(x, cy - y), (x, cy)], 15, 15, c1) + brush([(x, cy), (x, cy + y)], 15, 15, c2) + (p4.bolt(x, cy, 28) if hot else ""))
    for sgn in (-1, 1):
        pts = [(x0 + (x1 - x0) * k / 120, cy + sgn * math.sin(k / 120 * turns * math.tau + .3) * amp) for k in range(121)]
        near = [math.cos(k / 120 * turns * math.tau + .3) * sgn > 0 for k in range(121)]
        k = 0
        while k < 120:  # split into spans that pass behind and in front
            j = k
            while j < 120 and near[j] == near[k]:
                j += 1
            seg = pts[k:j + 2]
            art = brush(seg, 40, 40) + brush(seg, 25, 25, "#a878d8" if near[k] else "#5a3488") + (brush([(x, y - 6) for x, y in seg], 7, 7, "#f0dcff") if near[k] else "")
            (front if near[k] else back).append(art)
            k = j
    return "".join(back) + "".join(a) + "".join(front)


def mark():
    """A faint 1014F, left of the bolted seam."""
    t = '<text x="62" y="-62" text-anchor="middle" font-family="Impact, Arial Narrow, sans-serif" font-size="82"'
    return f'{t} fill="#ff3a1e" filter="url(#b6)">1014F</text>{t} fill="#fff0c8" stroke="#c62f22" stroke-width="4">1014F</text>'


def bed(x, y, s, thread=GOLD, second=GOLD):
    """A child asleep under a real bed net. (x, y) is the floor, under the middle."""
    a = f'<g transform="translate({x} {y}) scale({s}) translate(-305 -790)">'
    a += '<ellipse cx="305" cy="700" rx="330" ry="190" fill="#ffd76a" opacity=".5" filter="url(#b18)"/>'
    a += f'<rect x="100" y="742" width="410" height="42" rx="12" fill="#5a78b8" stroke="{INK}" stroke-width="8"/>'
    a += p6.smooth([(196, 744), (212, 700), (280, 684), (370, 696), (440, 716), (462, 744)], "#c9503a", f'stroke="{INK}" stroke-width="8"')
    a += f'<rect x="118" y="716" width="96" height="30" rx="14" fill="#f4efe4" stroke="{INK}" stroke-width="6"/><ellipse cx="172" cy="694" rx="36" ry="31" fill="#7a4a30" stroke="{INK}" stroke-width="7"/><path d="M136,692 Q138,656 176,660 Q206,664 207,686 Q176,672 158,694 Q148,706 136,692Z" fill="{INK}"/>' + brush(bez((184, 700), (189, 704), (195, 704), (200, 700), 6), 3, 3)
    a += poly([(150, 520), (460, 520), (540, 790), (70, 790)], "#fff0b8", 'opacity=".22"')
    for i in range(22):
        t = i / 21
        a += brush([(150 + 310 * t, 520), (70 + 470 * t, 790)], 3, 4, second if i % 2 else thread)
    for k in range(14):
        t = k / 14
        a += brush([(150 - 80 * t, 520 + 270 * t), (460 + 80 * t, 520 + 270 * t)], 3, 3, second if k % 2 else thread)
    for p, q in (((150, 520), (70, 790)), ((460, 520), (540, 790)), ((146, 520), (464, 520)), ((70, 790), (540, 790))):
        a += brush([p, q], 13, 13) + brush([p, q], 5, 5, "#fff0b0")
    return a + "</g>"


# ---------- panels ----------
HER = (900, 250)


def swarm():
    a = '<rect x="48" y="48" width="1224" height="432" fill="url(#dusk3)"/><circle cx="900" cy="250" r="168" fill="#f4fbe6"/><circle cx="842" cy="190" r="26" fill="#cfe2c8"/><circle cx="968" cy="310" r="34" fill="#cfe2c8"/>'
    a += '<path d="M40,420 Q400,398 700,414 T1290,404 L1290,490 L40,490Z" fill="#0d3038"/>'
    a += "".join(brush([(x, 432 + k * 14), (x + 120, 432 + k * 14)], 1, 5, "#9fe0c8", extra='opacity=".6"') for k, x in enumerate((140, 420, 760, 1040)))
    r = random.Random(11)
    for k in range(26):  # reeds
        x = r.uniform(48, 1272)
        a += brush(bez((x, 490), (x + 4, 440), (x + r.uniform(-14, 14), 400), (x + r.uniform(-30, 30), r.uniform(350, 396)), 8), 10, 1, "#06181e")
    spots = m.scatter(5, 46, 40, 1290, 110, 390, 74)
    for i, (x, y) in enumerate(sorted(spots, key=lambda p: (p[0] * 7) % 13)):
        if math.hypot(x - HER[0], y - HER[1]) > 128:
            a += use("fly3", x, y, r.uniform(.035, .085), r.uniform(-20, 20), r.random() < .3, r.uniform(.75, 1))
    a += f'<circle cx="{HER[0]}" cy="{HER[1]}" r="60" fill="#ff5a3a" opacity=".45" filter="url(#b18)"/>'
    return a + f'<g transform="translate({HER[0]} {HER[1] + 18}) scale(.13)">{bug("mutant")}</g>' + f'<circle cx="{HER[0] + 28}" cy="{HER[1] + 10}" r="42" fill="none" stroke="#fff" stroke-width="7"/>'


def letter():
    a = p5.scene(PANELS[1], 2, 31)
    return a + f'<g transform="rotate(-14 245 680)">{dna(20, 560, 700, 98, 1.75, 9)}</g>'


def part():
    a = p5.scene(PANELS[2], 0, 32)
    return a + p5.at(660, 700, .66, p5.gate(0, True, wall=430)) + p5.crowd(12, 520, 800, 540, 590, 14, 3, 30)


def nothing():
    a = p5.scene(PANELS[3], 0, 33)
    for x, y, s, rot in ((930, 590, .09, -8), (1215, 640, .1, 12), (950, 790, .1, 6)):
        a += use("fly3", x, y, s, rot)
    return a + f'<g transform="translate(1064 700) scale(.235)">{bug("mutant")}</g>'


def rain():
    a = '<rect x="48" y="870" width="1224" height="440" fill="url(#gold3)"/>' + p6.rays(660, 1290, 60, 1200, 34, "#ffd76a", .16)
    a += '<path d="M40,1236 Q660,1206 1290,1236 L1290,1320 L40,1320Z" fill="#3a1c18"/>'
    a += "".join(f'<g opacity=".8">{p13.hut(x, 1240, .8)}</g>' for x in (96, 440, 880, 1224))
    r = random.Random(21)
    spots = [(120, 990), (250, 1070), (372, 960), (486, 1050), (590, 948), (706, 1040), (808, 962), (930, 1060), (1040, 970), (1150, 1064), (1230, 960), (330, 1150), (880, 1150)]
    for x, y in spots:
        a += "".join(brush([(x + d, y - 130), (x + d, y - 40)], 1, 5, "#fff3b0", extra='opacity=".6"') for d in (-22, 4, 28))
    for q in ((250, 1070), (486, 1050), (706, 1040), (930, 1060), (1150, 1064)):
        a += p9.zap((q[0] + r.uniform(-60, 60), 1210), q, 22, 13)
    for x, y in spots:
        a += use("dead3", x, y, r.uniform(.07, .1), r.uniform(130, 230), r.random() < .4)
    return a + bed(268, 1290, .5) + bed(660, 1296, .62) + bed(1052, 1290, .5)


def last_one():
    a = '<rect x="48" y="1330" width="1224" height="662" fill="url(#still3)"/>'
    a += poly([(560, 1330), (760, 1330), (980, 1890), (340, 1890)], "url(#beam3)")
    a += '<ellipse cx="660" cy="1870" rx="420" ry="66" fill="#ff8a5a" opacity=".3" filter="url(#b18)"/>'
    r = random.Random(31)
    for row in range(6):  # a field of the fallen, small and dim far away
        y, s = 1700 + row * 34 + row * row * 3, .035 + row * .013
        for k in range(26 - row * 3):
            x = 40 + (k + r.random() * .6) * 1250 / (26 - row * 3)
            if row > 2 and abs(x - 660) < 210:
                continue
            a += use("dead3", x, y + r.uniform(-8, 8), s, r.uniform(145, 215), r.random() < .5, .45 + row * .11)
    a += '<ellipse cx="640" cy="1880" rx="250" ry="24" fill="#05060f" opacity=".7"/><circle cx="700" cy="1640" r="150" fill="#ff4a2c" opacity=".35" filter="url(#b18)"/>'
    a += f'<g transform="translate(626 1660) scale(.35)">{bug("mutant", "rest")}{mark()}</g>'
    return a + "".join(use("dead3", x, y, s, rot, f) for x, y, s, rot, f in ((120, 1950, .15, 168, False), (400, 1976, .14, 196, True), (900, 1980, .14, 172, False), (1190, 1946, .16, 200, True)))


def main(out):
    arts = [swarm(), letter(), part(), nothing(), rain(), last_one()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap = p9.caption
    o += [cap(66, 64, ["Perhaps the 1940s. One is born different."], 28, "#bff3ea"),
          cap(62, 516, ["One letter wrong."], 27), cap(478, 516, ["One new part."], 27), cap(892, 516, ["It meant nothing."], 27),
          cap(66, 888, ["The 2000s. Gold nets spread."], 31), cap(66, 1348, ["Silence."], 32, "#ffffff"), cap(1070, 1348, ["Almost."], 32, "#ffc7b8")]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
