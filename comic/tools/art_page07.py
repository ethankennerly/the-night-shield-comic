"""Finished art, page 7: The blue thread. Usage: python3 art_page07.py OUT.svg

Readable without words:
  a field of gray vials topples like dominoes, and stops at one blue vial
  blue's old job was killing termites
  Dr. Ngufor holds it up to the light
  a blue thread slides in beside the gold, carrying sealed orbs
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
import art_page09b as low
import art_page03 as p3
import art_page11 as p11
import art_page13 as p13
import mechanism as m
import ngufor
from ink import INK, bez, brush, poly

W, H = 1320, 2040
box = p6.box
PANELS = [box(48, 48, 1272, 560), box(48, 580, 520, 980), box(540, 580, 1272, 980), box(48, 1000, 1272, 1992)]
INSET = box(850, 1600, 1248, 1968)


def vial(liquid, cap, glass):
    """Stands on (0, 0), 158 tall."""
    return (f'<rect x="-34" y="-132" width="68" height="132" rx="15" fill="{glass}" stroke="{INK}" stroke-width="8"/><path d="M-29,-84 Q-12,-92 0,-84 T29,-84 L29,-16 Q29,-5 18,-5 L-18,-5 Q-29,-5 -29,-16Z" fill="{liquid}"/>'
            f'<rect x="-20" y="-120" width="10" height="98" rx="5" fill="#fff" opacity=".7"/><rect x="-40" y="-160" width="80" height="32" rx="7" fill="{cap}" stroke="{INK}" stroke-width="8"/>')


def termite():
    a = "".join(brush([(x, d * 14), (x - 8 + k * 6, d * 40), (x - 16 + k * 14, d * 56)], 8, 4, "#7a4a1e") for k, x in enumerate((6, 24, 42)) for d in (-1, 1))
    a += f'<ellipse cx="-40" cy="0" rx="58" ry="29" fill="#f3dfb0" stroke="{INK}" stroke-width="7"/>' + "".join(f'<path d="M{x},-24 q10,24 0,48" fill="none" stroke="#a98a52" stroke-width="5"/>' for x in (-72, -54, -36, -18))
    a += f'<ellipse cx="28" cy="0" rx="26" ry="20" fill="#e8c888" stroke="{INK}" stroke-width="6"/><ellipse cx="70" cy="0" rx="28" ry="25" fill="#c9741e" stroke="{INK}" stroke-width="7"/><circle cx="78" cy="-10" r="5" fill="{INK}"/>'
    return a + "".join(brush(bez((90, d * 14), (118, d * 24), (128, d * 10), (120, d * 1), 8), 11, 3) for d in (-1, 1))


DEFS = f'''<defs>
<linearGradient id="floor7" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#11151f"/><stop offset=".35" stop-color="#39414f"/><stop offset="1" stop-color="#8b93a0"/></linearGradient>
<linearGradient id="wood7" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d9955a"/><stop offset="1" stop-color="#8a4c26"/></linearGradient>
<linearGradient id="lab7" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3c8"/><stop offset="1" stop-color="#a9d8f2"/></linearGradient>
<radialGradient id="loom7" cx=".45" cy=".5" r=".8"><stop offset="0" stop-color="#27489c"/><stop offset=".55" stop-color="#101c50"/><stop offset="1" stop-color="#050818"/></radialGradient>
<g id="gray7">{vial("#8d929c", "#4b505a", "#c9ced6")}</g><g id="blue7">{vial("#2f9bff", "#1b2a5c", "#dff4ff")}</g><g id="mite7">{termite()}</g></defs>'''


def use(name, x, y, s, rot=0, op=1):
    return f'<use href="#{name}" opacity="{op}" transform="translate({x:.0f} {y:.0f}) rotate({rot:.0f}) scale({s:.3f})"/>'


# ---------- panels ----------
def ruled_out():
    bx = 1062
    a = '<rect x="48" y="48" width="1224" height="512" fill="url(#floor7)"/>' + p6.rays(bx, 360, 120, 1300, 30, "#8fd0ff", .14)
    r = random.Random(4)
    for row in range(8):  # the field, receding into the dark
        t = row / 7
        s, y = .16 + t * t * .62, 176 + t * 60 + t * t * 160
        n = int(1300 / (150 * s + 12))
        for k in range(n):
            x = 30 + (k + r.random() * .7) * 1270 / n
            if row > 3 and abs(x - bx) < 190:
                continue
            d = r.choice((-1, 1))
            a += use("gray7", x, y - 34 * s, s, d * r.uniform(78, 100), .3 + .55 * t)
    a += f'<ellipse cx="{bx}" cy="530" rx="190" ry="30" fill="#7fd0ff" opacity=".6" filter="url(#b18)"/><circle cx="{bx}" cy="390" r="250" fill="url(#halo11)" opacity=".85"/>'
    for i in range(5, -1, -1):  # dominoes: the chain stops at blue
        rot = (86, 82, 76, 66, 54, 38)[i]
        a += use("gray7", 90 + i * 142, 536 - 44 * math.sin(math.radians(rot)), 1.2, rot)
    a += "".join(brush(bez((x, y), (x + 40, y - 34), (x + 84, y - 30), (x + 112, y + 4), 10), 2, 8, "#e6ebf2", extra='opacity=".8"') for x, y in ((566, 286), (716, 268), (850, 262)))
    return a + use("blue7", bx, 536, 1.95)


def old_job():
    a = '<rect x="48" y="580" width="472" height="400" fill="url(#wood7)"/>'
    for i in range(12):  # wood grain
        y = 590 + i * 36
        a += brush(bez((40, y), (180, y - 22), (330, y + 26), (530, y - 6), 14), 3, 6, "#6e3a1c", extra='opacity=".5"')
    for p, w in ((bez((40, 860), (150, 790), (250, 890), (330, 800)), 78), (bez((330, 800), (400, 740), (440, 800), (540, 760)), 78), (bez((250, 846), (240, 920), (300, 960), (320, 1000)), 66)):  # tunnels
        a += brush(p, w + 14, w + 14) + brush(p, w, w, "#3a1d10")
    a += '<circle cx="300" cy="770" r="190" fill="url(#halo11)" opacity=".9"/>'
    for x, y, s, rot in ((120, 832, .5, -12), (452, 776, .48, 172), (278, 920, .42, 66), (232, 838, .5, 14)):
        a += use("mite7", x, y, s, rot)
    drop = '<path d="M0,-92 C14,-50 50,-26 50,12 A50,50 0 1 1 -50,12 C-50,-26 -14,-50 0,-92Z"'
    a += f'<g transform="translate(356 790) scale(.86)">{drop} fill="#2f9bff" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/><path d="M-28,14 A30,30 0 0 0 -4,40" fill="none" stroke="#e6faff" stroke-width="9" stroke-linecap="round"/></g>'
    return a + "".join(brush([(356 + d, 662), (356 + d, 696 + abs(d) * .5)], 2, 7, "#dff4ff") for d in (-26, 0, 26))


def finger(p, w=30):
    d = "M" + " L".join(f"{x},{y}" for x, y in p)
    line = f'<path d="{d}" fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return f'{line} stroke="{INK}" stroke-width="{w + 13}"/>{line} stroke="#8fbce8" stroke-width="{w}"/>' + brush([(x, y - w * .22) for x, y in p], 5, 5, "#e2f2ff")


def to_the_light():
    a = '<rect x="540" y="580" width="732" height="400" fill="url(#lab7)"/>' + p6.rays(1076, 780, 70, 900, 30, "#ffffff", .4) + '<rect x="540" y="580" width="732" height="400" fill="url(#dot9)" opacity=".18"/>'
    a += f'<g transform="translate(762 812) rotate(3) scale(.74)">{ngufor.bust("resolve")}</g>'
    a += '<circle cx="1076" cy="800" r="230" fill="url(#halo11)" opacity=".8"/>'
    sleeve = [(1290, 1010), (1214, 946), (1160, 890)]
    a += brush(sleeve, 176, 122) + brush(sleeve, 156, 104, "#f4f7fc") + f'<circle cx="1138" cy="858" r="66" fill="#8fbce8" stroke="{INK}" stroke-width="9"/>'
    a += use("blue7", 1076, 920, 1.5)
    return a + "".join(finger([(1146, 806 + k * 36), (1090, 800 + k * 36), (1034, 812 + k * 34)]) for k in range(3))


# ---------- the weave ----------
GOLD, BLUE = ("#8a4f0c", "#ffbe32", "#fff1b0"), ("#0c2f94", "#2f9bff", "#d4f3ff")


def rope(at, s0, s1, w, c, across):
    """A twisted cord from s0 to s1. The twist lines up however it is cut."""
    dark, mid, light = c
    twist = "".join(f"M{s},{-w / 2} q{w * .12:.0f},{w * .5:.0f} {w * .42:.0f},{w}" for s in range(int(s0 // 34) * 34, int(s1), 34) if s >= s0 and s + w * .42 <= s1 + 2)
    a = f'<rect x="{s0}" y="{-w / 2}" width="{s1 - s0}" height="{w}" fill="{mid}"/><rect x="{s0}" y="{w * .16}" width="{s1 - s0}" height="{w * .34}" fill="{dark}" opacity=".55"/>'
    a += f'<path d="{twist}" fill="none" stroke="{dark}" stroke-width="7"/><rect x="{s0}" y="{-w * .34}" width="{s1 - s0}" height="{w * .13}" fill="{light}" opacity=".85"/>'
    a += f'<path d="M{s0},{-w / 2} H{s1} M{s0},{w / 2} H{s1}" stroke="{INK}" stroke-width="10"/>'
    return f'<g transform="translate({0 if across else at} {at if across else 0}) rotate({0 if across else 90})">{a}</g>'


def weave():
    w, gap = 78, 196
    a = '<rect x="48" y="1000" width="1224" height="992" fill="url(#loom7)"/>' + p6.rays(800, 1450, 100, 1300, 34, "#4fa8ff", .16) + '<g transform="rotate(-11 660 1496)">'
    ups, rows = [60 + i * gap for i in range(-1, 8)], [1060 + j * gap for j in range(-1, 7)]
    lead = 3  # this blue thread is still sliding in
    a += "".join(rope(x, 780, 2300, w, GOLD, False) for x in ups)
    for j, y in enumerate(rows):
        c, end = (BLUE if j % 2 else GOLD), (905 if j == lead else 1560)
        if j % 2:
            a += "".join(f'<rect x="-200" y="{y - h}" width="{end + 200}" height="{h * 2}" fill="#3aa4ff" opacity=".1"/>' for h in range(44, 86, 6))
        a += f'<rect x="-200" y="{y - w * .5}" width="{end + 200}" height="{w * 1.25}" fill="#03051a" opacity=".45"/>' + rope(y, -200, end, w, c, True)
        for i, x in enumerate(ups):
            if (i + j) % 2 and x < end + 40:
                a += f'<rect x="{x - w * .68}" y="{y - w * .62}" width="{w * 1.36}" height="{w * 1.24}" fill="#03051a" opacity=".4"/>' + rope(x, y - w * .72, y + w * .72, w, GOLD, False)
    y = rows[lead]
    a += "".join(brush([(x0, y + d), (x1, y + d)], 2, 9, "#dff6ff", extra='opacity=".85"') for x0, x1, d in ((560, 850, -74), (610, 880, 76), (480, 700, 92)))
    a += f'<circle cx="930" cy="{y}" r="190" fill="url(#halo11)"/>' + poly([(900, y - 39), (900, y + 39), (1046, y)], "#e9fbff", f'stroke="{INK}" stroke-width="10" stroke-linejoin="round"') + p9.star(1046, y, 26, 92, 8, "#ffffff", 4, .9)
    for j in (1, 3, 5):  # sealed orbs ride on blue, in the gaps
        for i, x in enumerate(ups[:-1]):
            if (i + j) % 2 == 0 and x + gap / 2 < (820 if j == lead else 1500):
                a += p11.orb(x + gap / 2, rows[j] - 12, .52, 8)
    return a + "</g>"


def new_net():
    (x0, y0), (x1, y1) = INSET[0], INSET[2]
    a = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#1b2a66"/>' + p6.rays(1049, 1840, 60, 420, 24, "#7fd0ff", .25)
    a += f'<rect x="{x0}" y="1900" width="{x1 - x0}" height="80" fill="#4a2c22"/>'
    return a + p3.bed(1049, 1938, .72, p13.GOLD, p13.BLUE)


def frame(i, pts, art):
    s = " ".join(f"{x},{y}" for x, y in pts)
    return f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>'


def main(out):
    arts = [ruled_out(), old_job(), to_the_light(), weave()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{low.DEFS}{ngufor.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    o += [frame(i, pts, art) for i, (pts, art) in enumerate(zip(PANELS, arts))]
    s = " ".join(f"{x},{y}" for x, y in INSET)
    o.append(f'<polygon points="{s}" fill="none" stroke="#fff" stroke-width="24"/>' + frame(9, INSET, new_net()))
    cap = p9.caption
    o += [cap(66, 66, ["Millions of chemicals. Ruled out."], 31), cap(66, 598, ["Its old job: termites."], 26, "#bfe6ff"),
          cap(558, 598, ["“...the options out there were few...”"], 26, "#ffffff"),
          cap(66, 1020, ["Gold jams the nerves."], 32), cap(66, 1912, ["Blue cuts the power."], 32, "#bfe6ff"), cap(866, 1616, ["The new net."], 26)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
