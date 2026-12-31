"""Finished art, page 8: Failure montage. Usage: python3 art_page08b.py OUT.svg

(art_page08.py draws page 10, the day and night splash.)

One shot, repeated: a plastic cone on a net, five mosquitoes, three minutes.
The net changes, the result doesn't. Clues, never mentioned: every clock shows
daytime, every mosquito is gray and still, and the blue orb keeps its cap on.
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
import art_page11 as p11
import art_page13 as p13
import mechanism as m
import ngufor
from ink import INK, bez, brush, poly

W, H = 1320, 2040
box = p6.box
GOLD, BLUE = p13.GOLD, p13.BLUE
GRID = [box(48 + c * 414, 560 + r * 352, 443 + c * 414, 892 + r * 352) for r in range(2) for c in range(3)]
PANELS = [box(48, 48, 1272, 540)] + GRID + [box(48, 1264, 1272, 1992)]
# caption, clock, thread width, spacing, slant, wall color
TRIES = [("More blue.", (11, 0), 9, 26, 0, "#f3e3b4"), ("New threads.", (12, 0), 4, 15, 0, "#ffeaa8"), ("New weave.", (1, 0), 6, 30, 60, "#ffedb4"),
         ("Again.", (2, 0), 12, 34, 0, "#fbe2a0"), ("Again.", (2, 45), 5, 22, 40, "#f8d894"), ("Again.", (3, 30), 8, 20, 0, "#f4cc88")]

DEFS = '''<defs>
<linearGradient id="noon8" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6d0"/><stop offset="1" stop-color="#e9cf98"/></linearGradient>
<linearGradient id="cone8" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#eafaff" stop-opacity=".85"/><stop offset=".25" stop-color="#bfe2f2" stop-opacity=".25"/><stop offset=".75" stop-color="#bfe2f2" stop-opacity=".2"/><stop offset="1" stop-color="#eafaff" stop-opacity=".7"/></linearGradient>
</defs>'''


# ---------- the parts ----------
def net_patch(cx, y, w, h, tw, gap, slant, uid):
    """A square of net lying on the bench, seen at an angle."""
    quad = [(cx - w * .4, y - h / 2), (cx + w * .4, y - h / 2), (cx + w / 2, y + h / 2), (cx - w / 2, y + h / 2)]
    a = [poly([(px + 5, py + 9) for px, py in quad], INK, 'opacity=".35"') + poly(quad, "#fffaf0", f'stroke="{INK}" stroke-width="7" stroke-linejoin="round"'), f'<clipPath id="np{uid}">{poly(quad, "#000")}</clipPath><g clip-path="url(#np{uid})">']
    n = int(w / gap)
    for i in range(-3, n + 4):
        t = i / n - .5
        a.append(brush([(cx + t * w * .8 + slant * .5, y - h / 2), (cx + t * w - slant * .5, y + h / 2)], tw * .8, tw, BLUE if i % 2 else GOLD))
    for j in range(int(h / gap * 1.8) + 1):
        t = (j * gap / 1.8) / h
        a.append(brush([(cx - w, y - h / 2 + t * h - slant * .2), (cx + w, y - h / 2 + t * h + slant * .2)], tw * .7, tw * .7, GOLD if j % 2 else BLUE))
    return "".join(a) + "</g>"


def cone(cx, y, s, uid):
    """The standard test: a clear cone, five mosquitoes, a plug on top."""
    a = f'<g transform="translate({cx} {y}) scale({s})"><ellipse cx="0" cy="0" rx="172" ry="42" fill="#ffffff" opacity=".35" stroke="{INK}" stroke-width="7"/>'
    for x, v, z, f in ((-84, -30, .088, False), (76, -34, .088, True), (-14, -4, .1, False), (-46, -98, .078, False), (52, -108, .076, True)):
        a += low.use("nap9", x, v, z, 0, f)
    side_l = bez((-172, 0), (-158, -96), (-96, -176), (-44, -196), 14)
    side_r = [(-x, v) for x, v in side_l]
    a += poly(side_l + side_r[::-1] + bez((172, 0), (150, 56), (-150, 56), (-172, 0), 12), "url(#cone8)", f'stroke="{INK}" stroke-width="8" stroke-linejoin="round"')
    a += brush(bez((-142, -34), (-128, -96), (-88, -146), (-52, -168)), 4, 12, "#ffffff", extra='opacity=".9"')
    return a + f'<rect x="-46" y="-224" width="92" height="36" rx="9" fill="#dff1f8" stroke="{INK}" stroke-width="8"/><ellipse cx="0" cy="-228" rx="38" ry="17" fill="#ffffff" stroke="{INK}" stroke-width="7"/></g>'


def cross(cx, cy, r):
    a = ""
    for d in (-1, 1):
        p = [(cx - d * r, cy - r * .92), (cx + d * r * .04, cy + r * .03), (cx + d * r, cy + r * .95)]
        a += brush(p, r * .5, r * .4) + brush(p, r * .34, r * .25, "#e0301f") + brush([(x - 4, y - 6) for x, y in p], r * .07, r * .05, "#ff9a80")
    return a


# ---------- panels ----------
def first():
    a = '<rect x="48" y="48" width="1224" height="492" fill="url(#noon8)"/>' + low.window(90, 90, 200, 190, 0, "p8")
    a += poly([(290, 90), (290, 280), (1272, 560), (1272, 240)], "#ffffff", 'opacity=".5"') + low.clock(1204, 124, 48, (10, 0))
    a += f'<g transform="translate(414 250) scale(.66)">{ngufor.bust("resolve")}</g>'
    a += f'<rect x="40" y="440" width="1240" height="110" fill="#8a5a3e" stroke="{INK}" stroke-width="9"/>' + brush([(48, 452), (1272, 452)], 6, 6, "#e0a878")
    a += net_patch(740, 474, 460, 92, 6, 24, 0, "a") + cone(740, 456, 1.12, "a")
    # what the net carries: a sealed orb, wide awake to nothing
    a += brush([(886, 470), (1050, 372)], 14, 14) + brush([(886, 470), (1050, 372)], 6, 6, "#fff") + f'<circle cx="886" cy="470" r="13" fill="#fff" stroke="{INK}" stroke-width="6"/>'
    a += f'<circle cx="1078" cy="342" r="112" fill="{INK}"/><circle cx="1072" cy="334" r="104" fill="#cfe6f4" stroke="#fff" stroke-width="9"/><clipPath id="ln8"><circle cx="1072" cy="334" r="99"/></clipPath><g clip-path="url(#ln8)">'
    a += brush([(950, 392), (1200, 372)], 46, 46) + brush([(950, 392), (1200, 372)], 32, 32, BLUE) + "".join(brush([(x, 402 - (x - 950) * .08), (x + 24, 374 - (x - 950) * .08)], 4, 4, "#1b5c9c") for x in range(950, 1200, 26))
    return a + p11.orb(1072, 336, .54, -8) + "</g>"


def attempt(i):
    text, t, tw, gap, slant, wall = TRIES[i]
    (x0, y0), (x1, y1) = GRID[i][0], GRID[i][2]
    cx = (x0 + x1) / 2
    a = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{wall}"/>' + poly([(x0, y0), (x0 + 130, y0), (x1, y1 - 90), (x1, y1), (x0 + 210, y1)], "#ffffff", 'opacity=".42"')
    a += f'<rect x="{x0 - 10}" y="{y1 - 84}" width="{x1 - x0 + 20}" height="100" fill="#8a5a3e" stroke="{INK}" stroke-width="8"/>'
    a += net_patch(cx, y1 - 54, 350, 74, tw, gap, slant, i) + cone(cx, y1 - 66, .86, i)
    if i == 0:  # extra coating, dripping wet
        a += "".join(f'<path d="M{x},{y1 - 20} q-9,14 0,20 q9,-6 0,-20Z" fill="{BLUE}" stroke="{INK}" stroke-width="4"/>' for x in (x0 + 60, x0 + 130, x1 - 110, x1 - 62))
    return a + low.clock(x1 - 52, y0 + 54, 34, t) + cross(cx, y1 - 150, 66)


def verdict():
    """Twenty mosquitoes. Count them."""
    a = '<rect x="48" y="1264" width="1224" height="728" fill="#f2c27c"/>' + p6.rays(1080, 1500, 60, 1500, 34, "#fff3c8", .32)
    a += f'<rect x="84" y="1376" width="800" height="572" rx="14" fill="{INK}"/><rect x="76" y="1366" width="800" height="572" rx="14" fill="#fffdf6" stroke="{INK}" stroke-width="9"/>'
    for k in range(20):
        x, y = 156 + (k % 5) * 160, 1452 + (k // 5) * 136
        a += f'<ellipse cx="{x}" cy="{y + 46}" rx="58" ry="8" fill="#8a7a60" opacity=".35"/>'
        if k == 12:
            a += f'<circle cx="{x - 2}" cy="{y + 4}" r="66" fill="#ffd9d0" stroke="#e0301f" stroke-width="9"/>' + f'<g transform="translate({x - 6} {y + 14}) rotate(176) scale(.074)"><use href="#nap9"/></g>'
        else:
            a += low.use("nap9", x + 8, y, .078, 0, k % 3 == 1)
    return a + f'<g transform="translate(1082 1764) scale(.66)">{ngufor.bust("worry")}</g>' + low.clock(1200, 1334, 44, (3, 55))


def main(out):
    arts = [first()] + [attempt(i) for i in range(6)] + [verdict()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{low.DEFS}{ngufor.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o.append(cap(560, 66, ["The new net.", "Three minutes."], 30))
    o += [cap(GRID[i][0][0] + 14, GRID[i][0][1] + 14, [TRIES[i][0]], 26) for i in range(6)]
    o += [cap(66, 1282, ["It kills only 1 in 20."], 32), sfx(1068, 1530, "5%", 190, -5, "#ffffff", "#c62f22")]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
