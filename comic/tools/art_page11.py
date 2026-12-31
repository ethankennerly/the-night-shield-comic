"""Finished art, page 11: The trap. Usage: python3 art_page11.py OUT.svg

Readable without words. The physics:
  blue is a sealed orb with a gray cap; it is dark and harmless
  it slips through the wall beside the gate, so the red bolt can't stop it
  the jaws bite as usual, but the saw only cuts off the cap
  uncapped, the orb blazes inside her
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
import mechanism as m
from ink import INK, bez, brush, feather, poly

W, H = 1320, 2040
box = p6.box
PANELS = [
    box(48, 48, 850, 410), box(870, 48, 1272, 410),
    box(48, 430, 1272, 970),
    box(48, 990, 443, 1320), box(463, 990, 857, 1320), box(877, 990, 1272, 1320),
    box(48, 1340, 1272, 1992),
]

DEFS = '''<defs>
<radialGradient id="orbOff" cx=".36" cy=".3" r=".85"><stop offset="0" stop-color="#7fa0c4"/><stop offset=".4" stop-color="#2f4a72"/><stop offset="1" stop-color="#0b1430"/></radialGradient>
<radialGradient id="orbOn" cx=".45" cy=".42" r=".7"><stop offset="0" stop-color="#d8f7ff"/><stop offset=".45" stop-color="#46b9ff"/><stop offset="1" stop-color="#1248d8"/></radialGradient>
<linearGradient id="cap11" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#5a6070"/><stop offset=".3" stop-color="#e9edf4"/><stop offset=".6" stop-color="#98a0b0"/><stop offset="1" stop-color="#383d4a"/></linearGradient>
<radialGradient id="halo11"><stop offset="0" stop-color="#bff0ff" stop-opacity=".95"/><stop offset=".45" stop-color="#3aa4ff" stop-opacity=".6"/><stop offset="1" stop-color="#1248d8" stop-opacity="0"/></radialGradient>
<radialGradient id="night11" cx=".6" cy=".3" r=".9"><stop offset="0" stop-color="#3a5bb0"/><stop offset=".5" stop-color="#15225c"/><stop offset="1" stop-color="#060a22"/></radialGradient>
<radialGradient id="blast11" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="#e6fbff"/><stop offset=".25" stop-color="#4fb8ff"/><stop offset=".6" stop-color="#1546c8"/><stop offset="1" stop-color="#070b30"/></radialGradient>
</defs>'''


# ---------- the blue orb. Radius 100, cap on top ----------
def cap_part():
    """A clamped stopper with a pull ring: the safety."""
    red = "#e2442e"
    a = [f'<circle cx="0" cy="-166" r="30" fill="none" stroke="{INK}" stroke-width="25"/><circle cx="0" cy="-166" r="30" fill="none" stroke="#dfe4ee" stroke-width="10"/>']
    a.append(f'<path d="M-66,-66 L-74,-112 Q-60,-138 0,-140 Q60,-138 74,-112 L66,-66 Q0,-96 -66,-66Z" fill="url(#cap11)" stroke="{INK}" stroke-width="11" stroke-linejoin="round"/>')
    a.append(f'<path d="M-72,-106 Q0,-132 72,-106 L70,-88 Q0,-114 -70,-88Z" fill="{red}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    for d in (-1, 1):  # clamps gripping the orb
        a.append(f'<path d="M{d * 60},-92 L{d * 98},-62 L{d * 104},-16 L{d * 86},-20 L{d * 80},-52 L{d * 52},-70Z" fill="url(#cap11)" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/>')
    return "".join(a)


def orb(x, y, s, rot=0, capped=True, on=False, crack=False):
    a = []
    if on:
        a.append('<circle r="230" fill="url(#halo11)"/>')
    a.append(f'<circle r="100" fill="url(#{"orbOn" if on else "orbOff"})" stroke="{INK}" stroke-width="11"/>')
    a.append(m.blue(24, 6, 15.5, capped, on, 0) if not on else p9.molecule(24, 6, 16.5, False, True, 0))
    a.append('<path d="M-74,-28 A80,80 0 0 1 -24,-76" fill="none" stroke="#fff" stroke-width="13" stroke-linecap="round" opacity=".85"/>')
    if capped:
        a.append(cap_part())
    else:
        a.append(f'<path d="M-52,-88 Q0,-68 52,-88 L46,-102 Q0,-112 -46,-102Z" fill="#eafcff" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    if crack:
        for p, q in (((-30, -84), (-62, 4)), ((26, -82), (70, -10)), ((0, -80), (14, 40))):
            a.append(p9.zap(p, q, 12, 9, "#8fe6ff", "#ffffff", 6))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{"".join(a)}</g>'


def loose(x, y, s, rot):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s}) translate(0 122)">{cap_part()}</g>'


# ---------- panels ----------
def slips_by():
    a = p5.scene(PANELS[0], 1, 81)
    a += p5.at(300, 282, .56, p5.gate(0, True, wall=1000)) + p5.crowd(20, 160, 440, 132, 168, 12, 4, 25)
    path = bez((634, 150), (716, 150), (742, 196), (742, 262), 12)
    a += m.arrow(path, "#7fd0ff")
    a += f'<g opacity=".5">{orb(604, 166, .36, -20)}</g>'  # where it was
    return a + orb(744, 340, .5, 24)


def night():
    a = '<rect x="870" y="48" width="402" height="362" fill="url(#night11)"/><circle cx="1130" cy="196" r="104" fill="#fbf6df"/><circle cx="1096" cy="166" r="17" fill="#d9d2b4"/><circle cx="1168" cy="232" r="24" fill="#d9d2b4"/>'
    r = random.Random(3)
    a += "".join(f'<circle cx="{r.uniform(880, 1262):.0f}" cy="{r.uniform(110, 330):.0f}" r="{r.uniform(1.5, 4):.1f}" fill="#fff"/>' for _ in range(22))
    return a + m.netting(870, 1272, 354, 430, True, 32) + m.skeeter(1060, 262, .24, True, "fly")


def reveal():
    cx, cy, s = 660, 742, .92
    a = p5.scene(PANELS[2], 1, 83) + p6.rays(cx, cy + 40, 150, 1000, 30, "#ff8a3a", .2)
    for x, sc in ((190, .3), (1130, .3)):
        a += f'<g opacity=".55">{p5.at(x, 860, sc, p6.cutter(22, .9))}</g>'
    a += p5.at(cx, cy, s, p6.cutter(34, 1.1)) + p6.fall(cx, 492, 60, 5, 44)
    a += p6.crumbs([(150, 640), (210, 700), (1090, 630), (1150, 700), (1210, 640), (250, 610)], 17, 5)
    return a + orb(cx, 588, .98, 158)


def snik():
    cx, cy = 245, 1178
    a = p5.scene(PANELS[3], 1, 84) + p6.rays(cx, cy + 20, 50, 420, 22, "#ffd84a", .5)
    inside = orb(0, -72, .72, 180, False) + p9.star(0, 24, 40, 120, 13, "#fff6c0", 4, .7) + loose(26, 62, .72, 152)
    return a + p5.at(cx, cy, .56, p6.cutter(6, .9, inside))


def no_crumbs():
    cx, cy = 660, 1190
    a = p5.scene(PANELS[4], 2, 85)
    a += p5.at(cx, cy, .56, p6.cutter(2, .3, '<circle cy="-40" r="230" fill="url(#halo11)" opacity=".8"/>' + orb(0, -50, .8, 0, False, False, True)))
    a += "".join(brush([(cx + math.sin(t) * 40, cy - 150 - 10), (cx + math.sin(t) * 150, cy - 150 - math.cos(t) * 110)], 5, 12, "#bff0ff", extra='opacity=".8"') for t in (-.9, -.45, 0, .45, .9))
    return a + loose(800, 1064, .36, 48) + brush(bez((690, 1050), (730, 1010), (770, 1020), (788, 1040)), 2, 7, "#fff")


def only_light():
    """Close on the open neck: something in there has woken up."""
    a = p5.scene(PANELS[5], 2, 86) + p6.rays(1075, 1130, 30, 460, 20, "#7fd6ff", .5)
    a += '<circle cx="1075" cy="1130" r="240" fill="url(#halo11)"/>'
    return a + orb(1075, 1300, 1.75, 0, False, False, True) + p9.star(1075, 1132, 26, 84, 10, "#ffffff", 5, .9)


def blaze():
    cx, cy = 660, 1610
    a = f'<rect x="48" y="1340" width="1224" height="652" fill="url(#blast11)"/>' + p6.rays(cx, cy, 120, 1100, 34, "#0a1450", .5)
    a += p9.star(cx, cy, 300, 560, 22, "#1a55e0", 3, .62) + p9.star(cx, cy, 230, 420, 20, "#6fd0ff", 4, .7)
    a += p9.krackle(cx, cy, 420, 640, 40, 5)
    a += p5.at(cx, 1760, 1.02, p6.half_jaw(58)) + f'<g transform="translate({cx} 1760) scale(-1.02 1.02)">{p6.half_jaw(58)}</g>'
    # blue light washes over the jaws
    a += f'<circle cx="{cx}" cy="{cy}" r="520" fill="url(#halo11)" opacity=".55"/>'
    a += p9.star(cx, cy, 170, 290, 18, "#e9fbff", 6, .9)
    for p, q in (((560, 1560), (250, 1420)), ((770, 1560), (1080, 1430)), ((540, 1680), (170, 1760)), ((780, 1680), (1160, 1760)), ((660, 1500), (690, 1350))):
        a += p9.zap(p, q, 30, 22, "#7fdcff", "#ffffff")
    return a + orb(cx, cy, 1.42, 0, False, True)


def main(out):
    arts = [slips_by(), night(), reveal(), snik(), no_crumbs(), only_light(), blaze()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o += [cap(64, 64, ["Blue doesn't need the gate."], 27, "#bfe6ff"), cap(886, 64, ["Night. She's awake."], 25, "#bfe6ff"),
          cap(66, 448, ["The jaws do", "what they always do."], 30),
          sfx(245, 1070, "SNIK", 84, -6, "#ffffff", "#c62f22"),
          cap(478, 1268, ["No crumbs."], 27), cap(892, 1268, ["Only light."], 27, "#bfe6ff"),
          sfx(1012, 1474, "VMMMM", 108, 6, "#ffffff", "#1550d8"),
          cap(66, 1364, ["She didn't destroy the poison."], 32), cap(846, 1912, ["She built it."], 40)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
