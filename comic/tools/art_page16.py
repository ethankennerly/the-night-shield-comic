"""Finished art, page 16: The real science. Usage: python3 art_page16.py OUT.svg

A text page, so it uses plain sentence-case lettering and one picture per fact.
Checked in the text of papers 1, 3 and 6, and the abstract of 2. The rest came from summaries and news releases. Links are in pages.json.
"""
import re
import sys
import textwrap
from html import escape
from pathlib import Path

import art_page02 as p2
import art_page03 as p3
import art_page04 as p4
import art_page05 as p5
import art_page06 as p6
import art_page08 as p8
import art_page09 as p9
import art_page09b as low
import art_page11 as p11
import art_page13 as p13
import art_page14 as p14
import mechanism as m
import ngufor
from ink import INK, brush, poly

W, H = 1320, 2040
GOLD, BLUE = p13.GOLD, p13.BLUE
R = 62  # icon radius

SOLID = [
    ("bolt", "1014F is a real mutation. In Cové, 89% of the gene copies had it, and the mosquitoes were about 200 times harder to kill with the old insecticide. [1]"),
    ("jars", "Over 72 nights in 8 huts, the old net killed about 24% of the mosquitoes. The new one killed about 72%. The volunteers gave consent and got medicine to prevent malaria. [1]"),
    ("moon", "Blue works better at night. The scientists' explanation: a mosquito rests by day. At night her body runs faster, and that helps arm the poison. [2]"),
    ("orb", "The mosquito's own enzymes arm blue. They belong to the same family that helps her resist gold. [3]"),
    ("faces", "With the new net, malaria cases in children were 44% lower in Tanzania and 46% lower in Benin than with the old net. [4, 5]"),
    ("dead", "A twist: in one lab study, mosquitoes with 1014F were more likely to die from blue, not less. [6]"),
]
SIMPLE = [
    ("weave", "The real net has no separate threads. Gold and blue are mixed in one coating. Dr. Ngufor didn't invent blue. It once fought termites, and her lab tested it for nets. [1, 7, 8]"),
    ("swarm", "There wasn't just one mutant. 1014F arose at least four separate times, and nobody knows the year. How it blocks gold is still debated. [9]"),
    ("cutter", "Gold can get in blue's way. In a lab test, it slowed one of the enzymes that arm blue by 77%. In the huts, the net still worked. [1, 3]"),
    ("clock", "The answer took years and many scientists, not one night. And blue can be slow: in the huts, the team counted deaths for three days. [1, 2]"),
]
MADE_UP = [
    ("pair", "The mosquitoes' colors, armor and voices. In real life, you couldn't tell Kisumu from Cové by looking."),
    ("her", "Some scenes, such as the night the cage wakes up, and how the children look. Dr. Ngufor's words are real quotes. [7]"),
]
SOURCES = ["1. N'Guessan, Odjo, Ngufor and others, PLOS ONE, 2016", "2. Oxborough and others, Malaria Journal, 2015", "3. Yunta and others, Scientific Reports, 2023", "4. Mosha and others, The Lancet, 2022", "5. Accrombessi and others, The Lancet, 2023",
           "6. Tchouakui and others, Scientific Reports, 2023", "7. Jennifer Gardy, Gates Foundation, 2024", "8. Gates Foundation, on James Austin", "9. Pinto and others, PLoS ONE, 2007", "10. The 13 million: Global Fund, 2024"]

DEFS = '''<defs><linearGradient id="page16" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c3f9e"/><stop offset="1" stop-color="#0a1440"/></linearGradient></defs>'''


def icon(name):
    """Drawn around (0, 0), inside a circle of radius R."""
    if name == "bolt":
        return "#3a1c5c", f'<circle r="52" fill="#ff3a1e" opacity=".55" filter="url(#b18)"/>{p4.bolt(0, 0, 34)}'
    if name == "jars":
        a = ""
        for x, share, c in ((-26, .24, GOLD), (26, .72, BLUE)):
            a += f'<rect x="{x - 20}" y="-34" width="40" height="72" rx="7" fill="#0c1640" stroke="#dff4ff" stroke-width="4"/><rect x="{x - 17}" y="{35 - 66 * share:.0f}" width="34" height="{66 * share:.0f}" fill="{c}"/><rect x="{x - 17}" y="-44" width="34" height="11" rx="3" fill="{c}" stroke="{INK}" stroke-width="3"/>'
        return "#27408f", a
    if name == "moon":
        return "#101c50", '<circle r="40" fill="#fbf6df"/><circle cx="-14" cy="-12" r="7" fill="#d9d2b4"/><circle cx="14" cy="12" r="10" fill="#d9d2b4"/><use href="#mozz" transform="translate(10 -6) scale(1.3)"/>'
    if name == "orb":
        return "#1d5cc8", p11.orb(0, 10, .34, 0, False, True)
    if name == "faces":
        return "#1c7a5a", '<use href="#sick1" transform="translate(-22 4) scale(.2)"/><use href="#well2" transform="translate(24 4) scale(.2)"/>'
    if name == "dead":
        return "#4fa8e0", '<g transform="rotate(178)"><use href="#cove16" transform="translate(-4 6) scale(.068)"/></g>'
    if name == "weave":
        a = "".join(brush([(x, -70), (x, 70)], 13, 13) + brush([(x, -70), (x, 70)], 8, 8, GOLD if k % 2 else BLUE) for k, x in enumerate(range(-50, 60, 25)))
        return "#101c50", a + "".join(brush([(-70, y), (70, y)], 13, 13) + brush([(-70, y), (70, y)], 8, 8, BLUE if k % 2 else GOLD) for k, y in enumerate(range(-50, 60, 25)))
    if name == "swarm":
        return "#9fe0c8", "".join(p3.use("fly3", x, y, .034) for x, y in ((-26, -24), (24, -30), (0, 4), (-30, 32), (28, 30)))
    if name == "cutter":
        return "#2c1448", f'<g transform="translate(0 4) scale(.15)">{p6.cutter(30, 1)}</g>'
    if name == "clock":
        return "#f0a04a", low.clock(0, 0, 40, (9, 0))
    if name == "pair":
        return "#f2c27c", '<use href="#kis16" transform="translate(-4 -24) scale(.048)"/><use href="#cove16" transform="translate(-4 28) scale(.048)"/>'
    return "#8fc8f0", f'<g transform="translate(0 6) scale(.25)">{ngufor.bust("smile")}</g>'


def say(x, y, text, size, width, fill=INK, weight=400):
    text = re.sub(r" \[([\d, ]+)\]", lambda c: "\u00a0[" + c[1].replace(" ", "\u00a0") + "]", text)  # keep a citation with its sentence
    lines = textwrap.wrap(text, int(width / (size * .525)))
    return "".join(f'<text x="{x}" y="{y + i * size * 1.24:.0f}" font-family="Comic Neue, Comic Sans MS, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(t)}</text>' for i, t in enumerate(lines)), len(lines)


def card(y, h, title, tint, bar, items, row):
    a = f'<rect x="56" y="{y + 9}" width="1224" height="{h}" rx="14" fill="{INK}"/><rect x="48" y="{y}" width="1224" height="{h}" rx="14" fill="{tint}" stroke="{INK}" stroke-width="8"/>'
    a += p9.caption(68, y - 16, [title], 32, bar)
    for i, (name, text) in enumerate(items):
        x, top = 72 + (i % 2) * 604, y + 58 + (i // 2) * row
        words, n = say(x + 150, 0, text, 23, 438)
        mid = top + (row - 26) / 2
        back, art = icon(name)
        a += f'<clipPath id="ic{name}"><circle r="{R}"/></clipPath><g transform="translate({x + 66} {mid:.0f})"><circle r="{R}" fill="{back}"/><g clip-path="url(#ic{name})">{art}</g><circle r="{R}" fill="none" stroke="{INK}" stroke-width="7"/></g>'
        a += f'<g transform="translate(0 {mid - (n - 1) * 23 * 1.24 / 2 + 8:.0f})">{words}</g>'
    return a


def main(out):
    bug = lambda look: p13.side("fly", 6, "#ffb45e", False, False, (720, 470), False, look)
    defs = f'<defs><g id="cove16">{bug("cove")}</g><g id="kis16">{bug("kisumu")}</g></defs>'
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{p4.DEFS}{p9.DEFS}{p8.DEFS}{m.DEFS}{p5.DEFS}{p6.DEFS}{p11.DEFS}{p13.DEFS}{p3.DEFS}{low.DEFS}{p14.DEFS}{ngufor.DEFS}{DEFS}{defs}']
    o.append(f'<rect width="{W}" height="{H}" fill="url(#page16)"/>' + p6.rays(660, 110, 60, 2300, 40, "#4fb8ff", .1) + p9.sfx(660, 142, "THE REAL SCIENCE", 118, -2, "#ffffff", "#1550d8"))
    o.append(card(218, 640, "Solid", "#e4f7ea", "#7fe0a0", SOLID, 192))
    o.append(card(904, 446, "Simplified", "#fff5d6", "#ffd95e", SIMPLE, 192))
    o.append(card(1396, 250, "Invented", "#ffe6de", "#ff9c84", MADE_UP, 188))
    o.append(p9.caption(68, 1676, ["Sources"], 24, "#ffffff"))
    for i, s in enumerate(SOURCES):
        o.append(say(72 + (i // 5) * 604, 1764 + (i % 5) * 33, s, 21, 700, "#ffffff")[0])
    o.append(say(72, 1962, "An independent work. The web version has a text copy of every page, with links to these sources.", 21, 1240, "#bfe6ff")[0])
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text("".join(o) + "</svg>")
    print(out)


if __name__ == "__main__":
    main(sys.argv[1])
