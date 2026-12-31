"""Finished art, page 15: The next typo. Usage: python3 art_page15.py OUT.svg

Readable without words: a child sleeps safely; three places light up on a map;
one rung of DNA glows a new color; hero and villain, face to face.

Source: Tchouakui et al., Scientific Reports, 2023. Mosquitoes collected in
2021. In lab tests, 64% to 86% died from chlorfenapyr in samples from DR Congo,
Ghana and Cameroon. The cause is unknown, so the new letter is only a question.
"""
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
from ink import INK, brush, poly, villain_balloon

W, H = 1320, 2040
box = p6.box
GOLD, BLUE = p13.GOLD, p13.BLUE
PANELS = [box(48, 48, 1272, 520), box(48, 540, 650, 900), box(670, 540, 1272, 900), box(48, 920, 1272, 1992)]
VIEW = (8, 3.5, 23)
SPOTS = (("Ghana", -1.7, 6.2), ("Cameroon", 11, 4.7), ("Democratic Republic of the Congo", 15.3, -4.3))
SPLIT = [(760, 900), (650, 1370), (716, 1340), (560, 2010)]  # the crack between them

DEFS = '''<defs>
<linearGradient id="calm15" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#141c4c"/><stop offset=".5" stop-color="#2f4f9c"/><stop offset="1" stop-color="#141c4c"/></linearGradient>
<radialGradient id="hero15" cx=".4" cy=".4" r=".8"><stop offset="0" stop-color="#8fd8ff"/><stop offset=".45" stop-color="#2a6fd8"/><stop offset="1" stop-color="#0b1a52"/></radialGradient>
<radialGradient id="foe15" cx=".65" cy=".4" r=".8"><stop offset="0" stop-color="#ffc45e"/><stop offset=".45" stop-color="#d8502c"/><stop offset="1" stop-color="#3a0f2c"/></radialGradient>
</defs>'''


def safe():
    a = '<rect x="48" y="48" width="1224" height="472" fill="url(#calm15)"/>'
    a += "".join(brush([(48, y), (1272, y + 4)], 2, 2, "#0b1238", extra='opacity=".4"') for y in range(84, 440, 46))
    a += '<path d="M40,436 L1290,436 L1290,530 L40,530Z" fill="#2c1f3a"/>'
    # a window full of moon, and something at the glass
    a += f'<rect x="908" y="96" width="290" height="250" fill="#5a3a2a" stroke="{INK}" stroke-width="9"/><rect x="932" y="120" width="242" height="202" fill="url(#night11)" stroke="{INK}" stroke-width="7"/><circle cx="1076" cy="214" r="74" fill="#fbf6df"/><circle cx="1050" cy="194" r="13" fill="#d9d2b4"/><circle cx="1098" cy="240" r="17" fill="#d9d2b4"/>'
    r = random.Random(3)
    a += '<clipPath id="win15"><rect x="936" y="124" width="234" height="194"/></clipPath><g clip-path="url(#win15)">'
    a += "".join(f'<use href="#mozz" transform="translate({r.uniform(960, 1160):.0f} {r.uniform(140, 300):.0f}) rotate({r.randint(-25, 25)}) scale({r.uniform(.5, 1.1):.2f})"/>' for _ in range(9)) + "</g>"
    a += brush([(1053, 120), (1053, 322)], 11, 11, "#5a3a2a") + brush([(932, 221), (1174, 221)], 11, 11, "#5a3a2a")
    a += '<circle cx="520" cy="360" r="380" fill="url(#halo11)" opacity=".5"/>'
    return a + p3.bed(520, 500, 1.3, GOLD, BLUE)


def places():
    a = maps.region(PANELS[1], *VIEW, "")
    at = maps.frame(PANELS[1], *VIEW)
    for name, _, _ in SPOTS:
        for ring in maps.shapes("africa")[name]:
            a += poly([at(*p) for p in ring], maps.LIT, f'stroke="{INK}" stroke-width="5" stroke-linejoin="round"')
    a += "".join(maps.pin(*at(lon, lat), .8).replace("#e0301f", "#2f9bff") for _, lon, lat in SPOTS)
    for text, lon, lat in (("Ghana", -1.7, 3.2), ("Cameroon", 15.6, 7.4), ("DR Congo", 21.4, -3.2)):
        x, y = at(lon, lat)
        a += m.tag(x, y, text, 21)
    return a


def letter():
    a = p5.scene(PANELS[2], 2, 151)
    x0, x1, cy, odd = 640, 1310, 760, 9
    helix = p3.dna(x0, x1, cy, 98, 1.75, odd).replace(p4.bolt(x0 + (x1 - x0) * odd / 22, cy, 28), "")
    for old, new in (("#ff4a2c", "#2f9bff"), ("#ffb08a", "#e6faff"), ("#ff3a1e", "#3aa4ff")):
        helix = helix.replace(old, new)
    return a + f'<g transform="rotate(-8 971 {cy})">{helix}</g>'


def face_off():
    """One eye line, two faces, and a crack between them."""
    left = [(40, 900)] + SPLIT + [(40, 2010)]
    right = [(1290, 900)] + SPLIT + [(1290, 2010)]
    a = f'<clipPath id="hero15c">{poly(left, "#000")}</clipPath><clipPath id="foe15c">{poly(right, "#000")}</clipPath>'
    a += '<g clip-path="url(#hero15c)"><rect x="40" y="900" width="1250" height="1110" fill="url(#hero15)"/>' + p6.rays(440, 1400, 200, 1300, 34, "#dff6ff", .2)
    a += f'<g transform="translate(400 1420) scale(1.62)">{ngufor.bust("resolve")}</g></g>'
    a += '<g clip-path="url(#foe15c)"><rect x="40" y="900" width="1250" height="1110" fill="url(#foe15)"/><rect x="40" y="900" width="1250" height="1110" fill="url(#dot9)" opacity=".2"/>' + p6.rays(980, 1400, 200, 1300, 34, "#ffe0a0", .2)
    a += f'<g transform="translate({980 - 660 * 1.22:.0f} {1420 - 868 * 1.22:.0f}) scale(1.22)">{p4.resistance()}</g></g>'
    line = f'<path d="M{" L".join(f"{x},{y}" for x, y in SPLIT)}" fill="none" stroke-linejoin="miter" stroke-miterlimit="8"'
    return a + f'{line} stroke="{INK}" stroke-width="32"/>{line} stroke="#fff" stroke-width="14"/>'


def main(out):
    arts = [safe(), places(), letter(), face_off()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{p3.DEFS}{p1.DEFS}{ngufor.DEFS}{maps.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o += [cap(66, 66, ["Safe tonight."], 32, "#bfe6ff"),
          cap(62, 554, ["2021. In lab tests, some survive blue."], 21), cap(684, 554, ["A new letter? No one knows yet."], 24),
          sfx(1160, 850, "?", 170, 8, "#ffffff", "#1550d8"),
          villain_balloon(1096, 990, 160, 58, ["I have time."], 37, (1232, 1262)),
          cap(66, 1846, ["“You always have to think", "ahead of the mosquito.”"], 34, "#ffffff"), cap(914, 1914, ["The end. For now."], 26)]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
