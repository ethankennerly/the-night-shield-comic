"""Finished art, page 8 splash: Day and night. Usage: python3 art_page08.py OUT.svg"""
import math
import random
import sys
from pathlib import Path

import art_page04 as p4
import art_page09 as p9
from ink import INK, bez, brush, feather, poly
from mosquito_side import side

W, H = 1320, 2040
rnd = random.Random(8)
TOPX, BOTX = 850, 490  # the diagonal cut

DEFS = f'''<defs>
<linearGradient id="husk9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b5492f"/><stop offset=".5" stop-color="#5a1c2a"/><stop offset="1" stop-color="#1d0c20"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#fff3c2"/><stop offset=".5" stop-color="#eccb84"/><stop offset="1" stop-color="#b98a50"/></linearGradient>
<linearGradient id="ray" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fffbe2" stop-opacity=".95"/><stop offset="1" stop-color="#fffbe2" stop-opacity="0"/></linearGradient>
<linearGradient id="nite" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#070a26"/><stop offset=".55" stop-color="#1c2f78"/><stop offset="1" stop-color="#0a0d2e"/></linearGradient>
<radialGradient id="lune" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#ffffff"/><stop offset=".6" stop-color="#dfe8ff"/><stop offset="1" stop-color="#93a9e6"/></radialGradient>
<radialGradient id="fury"><stop offset="0" stop-color="#ffb347" stop-opacity=".95"/><stop offset=".5" stop-color="#f0451f" stop-opacity=".55"/><stop offset="1" stop-color="#f0451f" stop-opacity="0"/></radialGradient>
<filter id="tired" color-interpolation-filters="sRGB"><feColorMatrix type="matrix" values=".48 .4 .1 0 .1  .3 .5 .1 0 .09  .26 .36 .24 0 .08  0 0 0 1 0"/></filter>
</defs>'''


def day():
    a = [f'<rect width="{W}" height="{H}" fill="url(#wall)"/>']
    # mud bricks
    for r in range(26):
        y = r * 84
        pts = [(x, y + rnd.uniform(-4, 4)) for x in range(-20, 900, 40)]
        a.append(brush(pts, 4, 4, "#9a6a38", 3, 'opacity=".5"'))
        for c in range(8):
            x = c * 130 + (r % 2) * 65 + rnd.randint(-8, 8)
            a.append(brush([(x, y), (x + 3, y + 40), (x - 2, y + 82)], 4, 3, "#9a6a38", extra='opacity=".45"'))
    for _ in range(80):
        x, y = rnd.randint(0, 840), rnd.randint(0, H)
        a.append(brush([(x, y), (x + rnd.randint(8, 34), y + rnd.randint(-3, 3))], 4, 1, "#8a5a2c", extra='opacity=".4"'))
    # a high window, and the hard noon light through it
    a.append(f'<rect x="60" y="60" width="330" height="236" fill="{INK}"/><rect x="76" y="76" width="298" height="204" fill="#8fd4f2"/><circle cx="180" cy="160" r="66" fill="#fff6c4"/><circle cx="180" cy="160" r="48" fill="#ffd23c"/>')
    for i in range(14):
        t = i / 14 * math.tau
        a.append(poly([(180 + math.cos(t - .1) * 76, 160 + math.sin(t - .1) * 76), (180 + math.cos(t) * 112, 160 + math.sin(t) * 112), (180 + math.cos(t + .1) * 76, 160 + math.sin(t + .1) * 76)], "#ffd23c"))
    a.append(f'<path d="M225,76 v204 M76,178 h298" stroke="{INK}" stroke-width="13"/>')
    for x in (76, 236):
        a.append(f'<path d="M{x},280 L{x + 138},280 L{x + 700},1500 L{x + 360},1500Z" fill="url(#ray)" opacity=".5"/>')
    # ledge, with her cast shadow
    a.append(f'<path d="M-10,934 L760,916 L760,984 L-10,1012Z" fill="#c69555" stroke="{INK}" stroke-width="10"/><path d="M-10,934 L760,916 L760,932 L-10,952Z" fill="#fff0bd"/>' + feather([(x, 1000 - x * .024) for x in range(-10, 760, 22)], 60, 1, 1, 9))
    a.append('<ellipse cx="370" cy="940" rx="330" ry="17" fill="#4a2f1c" opacity=".55"/>')
    a.append(f'<g filter="url(#tired)"><g transform="translate(372 640) scale(-.46 .46)">{side("rest", 0, "#ffd9a8", False, True, (690, 470))}</g></g>')
    for x, y, s in ((92, 560, 52), (52, 490, 72), (112, 408, 96)):
        a.append(f'<text x="{x}" y="{y}" font-family="Bangers, Comic Neue, Comic Sans MS" font-weight="700" font-style="italic" font-size="{s}" fill="#fff" stroke="{INK}" stroke-width="9" paint-order="stroke" transform="rotate(-12 {x} {y})">Z</text>')
    a.append(f'<rect y="1050" width="{W}" height="990" fill="url(#dotS)" opacity=".13"/>')
    return "".join(a)


def night():
    mx, my = 1000, 860
    a = [f'<rect width="{W}" height="{H}" fill="url(#nite)"/>']
    for _ in range(120):
        a.append(f'<circle cx="{rnd.randint(480, W)}" cy="{rnd.randint(0, 1500)}" r="{rnd.uniform(1.2, 4):.1f}" fill="#fff" opacity="{rnd.uniform(.4, 1):.2f}"/>')
    a.append(f'<circle cx="{mx}" cy="{my}" r="470" fill="#8fb0ff" opacity=".25" filter="url(#b18)"/><circle cx="{mx}" cy="{my}" r="400" fill="url(#lune)"/>')
    for x, y, r in ((860, 640, 52), (1150, 640, 70), (1210, 900, 44), (830, 1090, 60), (1030, 560, 30)):
        a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#8fa4dc" opacity=".55"/><path d="M{x - r},{y} a{r},{r} 0 0 1 {r * 1.5:.0f},{-r * .85:.0f}" fill="none" stroke="#5a6fb4" stroke-width="5"/>')
    a.append(f'<path d="M{mx},{my - 400} A400,400 0 0 1 {mx},{my + 400} A520,520 0 0 0 {mx},{my - 400}Z" fill="url(#dotS)" opacity=".35"/>')
    for i in range(80):  # speed lines rushing past her
        t = i / 80 * math.tau + rnd.uniform(-.03, .03)
        w, r0 = rnd.uniform(.004, .013), rnd.uniform(520, 700)
        a.append(poly([(940 + math.cos(t) * r0, 1090 + math.sin(t) * r0), (940 + math.cos(t - w) * 1700, 1090 + math.sin(t - w) * 1700), (940 + math.cos(t + w) * 1700, 1090 + math.sin(t + w) * 1700)], "#05071c", 'opacity=".6"'))
    for x, y, s in ((760, 300, 1.7), (1190, 250, 2.2), (980, 210, 1.2), (1100, 400, 1.1), (850, 150, .9), (1240, 460, 1.3)):
        a.append(f'<use href="#mozz" transform="translate({x} {y}) rotate({rnd.randint(-25, 25)}) scale({s})"/><circle cx="{x + 11 * s:.0f}" cy="{y + 3 * s:.0f}" r="{2.8 * s:.1f}" fill="#ff5b2e"/>')
    # sleeping village
    a.append('<path d="M400,1720 C640,1650 900,1700 1330,1640 L1330,2050 L400,2050Z" fill="#050718"/>')
    for x, y, s in ((760, 1692, 1.1), (930, 1686, .8), (1235, 1668, 1.15)):
        a.append(f'<g transform="translate({x} {y}) scale({s})"><rect x="-56" y="-64" width="112" height="76" fill="#050718"/><path d="M-78,-58 L-40,-116 L40,-116 L78,-58Z" fill="#050718"/><path d="M-78,-58 L-40,-116 L40,-116" fill="none" stroke="#86a4ff" stroke-width="5"/><rect x="-14" y="-46" width="26" height="26" fill="#ffc94f"/></g>')
    a.append('<ellipse cx="900" cy="1140" rx="640" ry="470" fill="url(#fury)"/>')
    return "".join(a)


def huntress():
    return f'<g transform="translate(905 1180) scale(.56)">{side("fly", 6, "#ffb45e", True, False, (720, 480))}</g>'


def inset(x, y, r, on, line, label):
    bg = "url(#mitoOn)" if on else "#8a8274"
    a = [f'<path d="M{x},{y} L{line[0]},{line[1]}" stroke="#fff" stroke-width="7"/><circle cx="{line[0]}" cy="{line[1]}" r="13" fill="#fff" stroke="{INK}" stroke-width="5"/>',
         f'<circle cx="{x + 7}" cy="{y + 9}" r="{r + 9}" fill="{INK}"/><clipPath id="in{x}"><circle cx="{x}" cy="{y}" r="{r}"/></clipPath><g clip-path="url(#in{x})"><circle cx="{x}" cy="{y}" r="{r}" fill="{bg if not on else "#7c1420"}"/>']
    if on:
        a.append(p9.star(x, y, r * .62, r * 1.25, 18, "#ffb52e", 4, 1))
    a.append(p9.mito(x, y, r * .74, r * .46, on, -14))
    if on:
        for q in ((-1, -.7), (1, -.8), (.9, .9), (-.95, .8)):
            a.append(p9.zap((x + q[0] * r * .5, y + q[1] * r * .36), (x + q[0] * r, y + q[1] * r), 12, 11, n=5))
    a.append(f'</g><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#fff" stroke-width="9"/><circle cx="{x}" cy="{y}" r="{r + 6}" fill="none" stroke="{INK}" stroke-width="5"/>')
    return "".join(a) + p9.caption(x - (len(label) * 34 * .33 + 22), y + r - 12, [label], 34, "#ffffff" if not on else "#ffe27a")


def main(out):
    left = f"0,0 {TOPX},0 {BOTX},{H} 0,{H}"
    right = f"{TOPX},0 {W},0 {W},{H} {BOTX},{H}"
    cut = [(TOPX + 6, -10), (BOTX - 6, H + 10)]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{DEFS}',
         f'<clipPath id="L"><polygon points="{left}"/></clipPath><clipPath id="R"><polygon points="{right}"/></clipPath>',
         f'<g clip-path="url(#L)">{day()}</g><g clip-path="url(#R)">{night()}</g>',
         brush(cut, 36, 36) + brush(cut, 18, 18, "#f4efe4"),
         inset(214, 1390, 158, False, (430, 660), "Idle"), huntress(), inset(1106, 1586, 158, True, (800, 1140), "Roaring"),
         p9.caption(226, 1836, ["The net wasn't failing.", "The mosquito was resting."], 58),
         f'<rect x="7" y="7" width="{W - 14}" height="{H - 14}" fill="none" stroke="{INK}" stroke-width="14"/></svg>']
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o))
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
