"""Finished art, page 9: The low point. Usage: python3 art_page09b.py OUT.svg

(art_page09.py draws a retired page, but still holds shared helpers.)

A locked camera: the same room four times. Only the light, the clock and the
cage behind Dr. Ngufor change. The reader can spot the clue before anyone does.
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
import ngufor
from ink import INK, bez, brush, poly
from mosquito_side import side

W, H = 1320, 2040
box = p6.box
PANELS = [box(48, 48, 1272, 438), box(48, 458, 1272, 848), box(48, 868, 1272, 1258), box(48, 1278, 1272, 1992)]


def bug(pose, lit, asleep):
    return side(pose, lit, "#ffb45e", False, False, (720, 470), asleep, "cove")


DEFS = f'''<defs>
<linearGradient id="day9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7cc4ee"/><stop offset="1" stop-color="#ffe6a8"/></linearGradient>
<linearGradient id="set9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6a3a86"/><stop offset=".6" stop-color="#f0643e"/><stop offset="1" stop-color="#ffc45a"/></linearGradient>
<linearGradient id="dim9" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1238"/><stop offset="1" stop-color="#4a3a78"/></linearGradient>
<radialGradient id="fire9"><stop offset="0" stop-color="#ffd27a" stop-opacity=".9"/><stop offset=".5" stop-color="#ff7a2e" stop-opacity=".5"/><stop offset="1" stop-color="#ff5a1e" stop-opacity="0"/></radialGradient>
<g id="nap9"><g filter="url(#tired)">{bug("rest", 0, True)}</g></g><g id="stir9">{bug("rest", 2, False)}</g><g id="wake9">{bug("fly", 6, False)}</g></defs>'''
SKY = ("day9", "set9", "dim9")
ROOM = ("#e8dcc0", "#c98a62", "#3b3560")
CLOCK = ((4, 0), (6, 15), (7, 10), (9, 0))


# ---------- the parts ----------
def clock(x, y, r, t):
    h, mn = t
    a = f'<circle cx="{x + 5}" cy="{y + 6}" r="{r + 6}" fill="{INK}"/><circle cx="{x}" cy="{y}" r="{r}" fill="#fdf8ea" stroke="{INK}" stroke-width="8"/>'
    for k in range(12):
        c, s = math.cos(k * math.pi / 6), math.sin(k * math.pi / 6)
        a += brush([(x + c * r * .72, y + s * r * .72), (x + c * r * .87, y + s * r * .87)], 4, 4)
    for turn, ln, w in ((h / 12 + mn / 720, .5, 9), (mn / 60, .72, 6)):
        t0 = turn * math.tau - math.pi / 2
        a += brush([(x, y), (x + math.cos(t0) * r * ln, y + math.sin(t0) * r * ln)], w, w * .7)
    return a + f'<circle cx="{x}" cy="{y}" r="6" fill="#c62f22"/>'


def window(x, y, w, h, i, uid):
    a = f'<clipPath id="win{uid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="url(#{SKY[i]})"/><g clip-path="url(#win{uid})">'
    if i < 2:
        a += f'<circle cx="{x + w * (.62, .5)[i]}" cy="{y + h * (.4, .8)[i]}" r="{(26, 44)[i]}" fill="#fff6c8"/>' + p6.rays(x + w * (.62, .5)[i], y + h * (.4, .8)[i], 40, 260, 16, "#fff6c8", .25)
    else:
        a += "".join(f'<circle cx="{x + u * w}" cy="{y + v * h}" r="3" fill="#fff"/>' for u, v in ((.2, .2), (.5, .12), (.75, .3), (.34, .44)))
    a += f'<path d="M{x},{y + h} L{x},{y + h * .84} Q{x + w * .4},{y + h * .72} {x + w},{y + h * .86} L{x + w},{y + h}Z" fill="#1c3028"/></g>'
    a += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{INK}" stroke-width="22"/><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="#8a5a3a" stroke-width="9"/>'
    return a + brush([(x + w / 2, y), (x + w / 2, y + h)], 15, 15) + brush([(x + w / 2, y), (x + w / 2, y + h)], 5, 5, "#8a5a3a") + brush([(x, y + h / 2), (x + w, y + h / 2)], 15, 15) + brush([(x, y + h / 2), (x + w, y + h / 2)], 5, 5, "#8a5a3a")


def chart(x, y):
    """Every try so far: a wall of red crosses."""
    a = f'<rect x="{x + 5}" y="{y + 7}" width="190" height="196" fill="{INK}"/><rect x="{x}" y="{y}" width="190" height="196" fill="#fffdf4" stroke="{INK}" stroke-width="7"/>'
    for r in range(4):
        for c in range(4):
            u, v = x + 26 + c * 46, y + 27 + r * 47
            a += f'<rect x="{u - 17}" y="{v - 17}" width="34" height="34" fill="none" stroke="#9aa6ba" stroke-width="3"/>'
            if r * 4 + c < 14:
                a += brush([(u - 14, v - 13), (u + 13, v + 14)], 7, 5, "#d6301f") + brush([(u + 14, v - 14), (u - 12, v + 13)], 7, 5, "#d6301f")
    return a


def cage(x, y, w, h, bugs, glow=0.0):
    """A lab mosquito cage: a white frame with mesh sides."""
    a = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{"#2a1430" if glow else "#ffffff"}" opacity="{.75 if glow else .35}"/>'
    if glow:
        a += f'<ellipse cx="{x + w / 2}" cy="{y + h / 2}" rx="{w * .72}" ry="{h * .76}" fill="url(#fire9)" opacity="{glow}"/>'
    uid = f"{x}-{y}"
    a += f'<clipPath id="cg{uid}"><rect x="{x}" y="{y}" width="{w}" height="{h}"/></clipPath><g clip-path="url(#cg{uid})">{bugs}</g>'
    step = w / 22
    a += "".join(brush([(x + i * step, y), (x + i * step, y + h)], 1.6, 1.6, "#ffffff", extra='opacity=".5"') for i in range(1, 22))
    a += "".join(brush([(x, y + j * step), (x + w, y + j * step)], 1.6, 1.6, "#ffffff", extra='opacity=".5"') for j in range(1, int(h / step) + 1))
    k = max(10, w * .035)
    for p, q in (((x, y), (x + w, y)), ((x, y + h), (x + w, y + h)), ((x, y), (x, y + h)), ((x + w, y), (x + w, y + h))):
        a += brush([p, q], k + 9, k + 9) + brush([p, q], k, k, "#f4f1ea")
    return a + "".join(f'<rect x="{u - k}" y="{v - k}" width="{2 * k}" height="{2 * k}" rx="4" fill="#d9d4c8" stroke="{INK}" stroke-width="6"/>' for u in (x, x + w) for v in (y, y + h))


def use(name, x, y, s, rot=0, flip=False):
    return f'<use href="#{name}" transform="translate({x} {y}) rotate({rot}) scale({-s if flip else s} {s})"/>'


SEATS = ((0, .3, .32, False), (0, .74, .3, True), (0, .28, .82, False), (0, .72, .84, True), (0, .52, .58, False))


# ---------- panels ----------
def room(i):
    (x0, y0), (x1, _), (_, y1) = PANELS[i][0], PANELS[i][1], PANELS[i][2]
    a = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{ROOM[i]}"/>'
    a += window(90, y0 + 32, 220, 196, i, f"r{i}")
    if i < 2:  # light from the window falls across the room
        c = ("#fff3c0", "#ff9a4a")[i]
        a += poly([(310, y0 + 32), (310, y0 + 228), (1272, y1 + 60), (1272, y0 + 190)], c, f'opacity="{(.45, .4)[i]}"')
    a += chart(352, y0 + 32) + clock(1206, y0 + 70, 42, CLOCK[i])
    # shelf and cage
    cx, cy, cw, ch = 830, y0 + 82, 300, 184
    a += f'<rect x="796" y="{cy + ch + 8}" width="380" height="20" fill="#8a5a3a" stroke="{INK}" stroke-width="7"/>'
    bugs = ""
    for k, (_, u, v, f) in enumerate(SEATS):
        name = "stir9" if i == 2 and k in (1, 4) else "nap9"
        bugs += use(name, round(cx + cw * u), round(cy + ch * v - 10), .062, 0, f)
    a += cage(cx, cy, cw, ch, bugs, .5 if i == 2 else 0)
    mood, tilt, dy, s = (("worry", -2, 150, .54), ("tired", 7, 170, .54), ("tired", 9, 176, .54))[i]
    a += f'<g transform="translate(668 {y0 + dy}) rotate({tilt}) scale({s})">{ngufor.bust(mood)}</g>'
    # bench, with a test cone and vials
    a += f'<rect x="40" y="{y1 - 58}" width="1240" height="70" fill="#6a4030" stroke="{INK}" stroke-width="9"/>' + brush([(48, y1 - 48), (1272, y1 - 48)], 5, 5, "#c98a5e")
    a += poly([(1010, y1 - 58), (1110, y1 - 58), (1076, y1 - 108), (1044, y1 - 108)], "#dff4ff", f'stroke="{INK}" stroke-width="6" opacity=".85"')
    for k, c in enumerate((p13.BLUE, p13.GOLD, p13.BLUE)):
        x = 1148 + k * 36
        a += f'<rect x="{x}" y="{y1 - 100}" width="24" height="42" rx="5" fill="{c}" stroke="{INK}" stroke-width="6"/><rect x="{x + 3}" y="{y1 - 112}" width="18" height="13" fill="#f4f1ea" stroke="{INK}" stroke-width="5"/>'
    if i == 1:
        a += f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#d9481c" opacity=".16"/>'
    if i == 2:  # dusk swallows everything except two open eyes
        a += f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#080a26" opacity=".6"/>'
        for k in (1, 4):
            _, u, v, f = SEATS[k]
            ex, ey = cx + cw * u + (-28 if f else 28), cy + ch * v - 7
            a += f'<circle cx="{ex}" cy="{ey}" r="22" fill="#ff3a1e" opacity=".75" filter="url(#b6)"/><circle cx="{ex}" cy="{ey}" r="8" fill="#ffb08a"/>'
    return a


def night():
    """Over the shoulder: the cage has come alive."""
    a = '<rect x="48" y="1278" width="1224" height="714" fill="#12102e"/>' + p6.rays(850, 1640, 100, 1200, 32, "#ff8a3a", .2)
    a += '<ellipse cx="850" cy="1640" rx="620" ry="470" fill="url(#fire9)"/>' + clock(130, 1356, 46, CLOCK[3])
    a += f'<rect x="440" y="1910" width="850" height="90" fill="#6a4030" stroke="{INK}" stroke-width="9"/>' + brush([(450, 1922), (1272, 1922)], 6, 6, "#ffb45a")
    bugs = "".join(use("wake9", *b) for b in ((640, 1500, .13, -14), (900, 1470, .15, 8), (1120, 1520, .14, -10, True), (700, 1690, .17, 12), (960, 1650, .2, -8), (1130, 1770, .16, 6, True), (620, 1840, .12, -18), (860, 1830, .14, 16)))
    a += cage(480, 1392, 750, 500, bugs, .9)
    return a + f'<g transform="translate(262 1620) scale(.94)">{ngufor.back()}</g>'


def main(out):
    arts = [room(0), room(1), room(2), night()]
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{ngufor.DEFS}{DEFS}<rect width="{W}" height="{H}" fill="#f4efe4"/>']
    for i, (pts, art) in enumerate(zip(PANELS, arts)):
        s = " ".join(f"{x},{y}" for x, y in pts)
        o.append(f'<clipPath id="q{i}"><polygon points="{s}"/></clipPath><g clip-path="url(#q{i})">{art}</g><polygon points="{s}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    cap, sfx = p9.caption, p9.sfx
    o += [cap(66, 332, ["“At some point, I thought", "we might have to give up.”"], 27, "#ffffff"),
          cap(66, 742, ["“...it was important to make", "sure we tried everything.”"], 27, "#ffffff"),
          sfx(760, 1022, "eee", 34, -3, "#ffd0a0", "#7a1c18"), sfx(1010, 1378, "eeeEEEE", 74, -3, "#ffe0b0", "#c62f22")]
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
