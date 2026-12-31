"""Dr. Corine Ngufor, front view, in a lab coat. Stylized from the Night Shield card.

bust(mood) is drawn around (0, 0), between the eyes. Crown is near y=-215, chin near y=190,
shoulders near y=330. Moods: "hold" (holding back a smile), "worry", "resolve", "smile", "tired" (eyes shut).
back() is the same person from behind.
"""
import math

from art_page06 import smooth
from ink import INK, bez, brush, feather, poly

DEFS = '''<defs>
<linearGradient id="skinN" x1="0" y1="0" x2="1" y2=".25"><stop offset="0" stop-color="#6d3f28"/><stop offset=".45" stop-color="#9a6040"/><stop offset="1" stop-color="#c98a5e"/></linearGradient>
<linearGradient id="neckN" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#4b2819"/><stop offset="1" stop-color="#8a5437"/></linearGradient>
<linearGradient id="hairN" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1a1a30"/><stop offset="1" stop-color="#07070f"/></linearGradient>
<linearGradient id="coatN" x1="0" y1="0" x2="1" y2=".3"><stop offset="0" stop-color="#9fb0c8"/><stop offset=".5" stop-color="#e9eef6"/><stop offset="1" stop-color="#fffaf0"/></linearGradient>
<radialGradient id="irisN" cx=".5" cy=".6" r=".6"><stop offset="0" stop-color="#7a4522"/><stop offset="1" stop-color="#1f0d06"/></radialGradient>
<linearGradient id="lipN" x1="0" y1="0" x2="1" y2=".3"><stop offset="0" stop-color="#6b2a2c"/><stop offset="1" stop-color="#b4585a"/></linearGradient>
</defs>'''
LINE = f'stroke="{INK}" stroke-linejoin="round"'
FACE = [(0, -168), (74, -152), (118, -92), (128, -16), (121, 50), (100, 112), (62, 162), (22, 188), (0, 191), (-22, 188), (-62, 162), (-100, 112), (-121, 50), (-128, -16), (-118, -92), (-74, -152)]


def mir(pts, d):
    return [(x * d, y) for x, y in pts]


def eye(d, mood):
    """One almond eye. d = -1 for picture left, 1 for picture right."""
    if mood == "tired":
        a = smooth(mir([(18, 2), (40, -22), (72, -24), (96, -6), (74, 14), (40, 15)], d), "#5b2f1e", 'opacity=".7"')
        a += brush(mir(bez((20, 3), (38, 19), (70, 19), (97, 1), 16), d), 3, 6, INK, 6) + brush(mir(bez((26, -16), (42, -28), (70, -28), (92, -14), 12), d), 1.5, 4)
        return a + "".join(brush(mir([(x, y), (x + 7, y + 13)], d), 4, 1) for x, y in ((52, 14), (68, 13), (83, 8)))
    squint = {"hold": 5, "smile": 7}.get(mood, 0)
    top = bez((24, 6), (38, -18), (66, -20), (88, -4), 14)
    low = bez((88, -4), (72, 15 - squint), (40, 17 - squint), (24, 6), 14)
    shape = mir(top + low[1:-1], d)
    cid = f"eyeN{'L' if d < 0 else 'R'}{mood}"
    ix, iy = d * 56 + 3, -3
    a = [smooth(mir([(18, 4), (40, -26), (72, -28), (96, -8), (76, 16), (40, 18)], d), "#4a2517", 'opacity=".45"'),
         poly(shape, "#fbf5ec"), f'<clipPath id="{cid}">{poly(shape, "#000")}</clipPath>',
         f'<g clip-path="url(#{cid})"><circle cx="{ix}" cy="{iy}" r="17" fill="url(#irisN)" stroke="{INK}" stroke-width="3.5"/><circle cx="{ix}" cy="{iy}" r="7.5" fill="{INK}"/><path d="M20,-26 L96,-26 L96,-9 Q56,-18 20,0Z" transform="scale({d} 1)" fill="#2a1410" opacity=".4"/></g>',
         f'<circle cx="{ix + 6}" cy="{iy - 7}" r="5.5" fill="#fff"/><circle cx="{ix - 6}" cy="{iy + 7}" r="2.4" fill="#fff" opacity=".8"/>',
         brush(mir(bez((20, 9), (36, -20), (68, -23), (98, -9), 16), d), 4, 9, INK, 5),
         brush(mir(bez((84, 3), (68, 17 - squint), (46, 18 - squint), (32, 12 - squint * .5), 10), d), 4, 1.5),
         brush(mir(bez((26, -14), (42, -34), (70, -35), (92, -20), 12), d), 1.5, 4)]
    for x, y, ex, ey in ((82, -14, 100, -30), (90, -11, 110, -22), (73, -18, 86, -36)):
        a.append(brush(mir([(x, y), (ex, ey)], d), 5, 1))
    if squint:
        a.append(brush(mir(bez((36, 25), (54, 31), (74, 27), (90, 16), 10), d), 1.5, 3.5, extra='opacity=".7"'))
    return "".join(a)


def brow(d, mood):
    lift = {"worry": (-20, 8), "resolve": (9, -8), "hold": (-8, -8), "smile": (-7, -9), "tired": (-16, 6)}[mood]
    p = bez((18, -44 + lift[0]), (42, -64 + lift[0] * .6), (74, -68 + lift[1]), (106, -44 + lift[1]), 16)
    return brush(mir(p, d), 13, 3, INK, 5)


def nose():
    a = brush(bez((-19, -22), (-15, 18), (-21, 42), (-33, 58), 14), 1.5, 5, "#5b2f1e")
    a += smooth([(-36, 60), (-30, 74), (-12, 77), (0, 83), (12, 77), (30, 74), (36, 60), (22, 68), (0, 74), (-22, 68)], "#4a2517", 'opacity=".55"')
    a += brush(bez((-38, 58), (-40, 76), (-24, 78), (-16, 71), 10), 3, 6) + brush(bez((38, 58), (40, 76), (24, 78), (16, 71), 10), 2, 5)
    a += brush(bez((-14, 78), (-4, 85), (6, 85), (14, 78), 8), 3, 3)
    return a + '<ellipse cx="7" cy="54" rx="10" ry="8" fill="#f0c39a" opacity=".75"/>' + brush([(8, -18), (9, 30)], 3, 7, "#dca27a", extra='opacity=".6"')


def mouth(mood):
    if mood == "smile":
        a = smooth([(-56, 112), (-24, 107), (0, 111), (24, 107), (56, 112), (34, 140), (0, 152), (-34, 140)], "url(#lipN)", f'{LINE} stroke-width="5"')
        a += smooth([(-46, 115), (0, 118), (46, 115), (28, 134), (0, 141), (-28, 134)], "#fffaf2", f'{LINE} stroke-width="3.5"')
        corners = 58
    else:
        up = {"hold": 10, "worry": -8, "resolve": 0, "tired": -7}[mood]
        w = 52 if mood == "hold" else 44
        a = smooth([(-w, 122 - up), (-20, 112), (0, 116), (20, 112), (w, 122 - up), (24, 137 if mood == "hold" else 143), (0, 140 if mood == "hold" else 148), (-24, 137 if mood == "hold" else 143)], "url(#lipN)", f'{LINE} stroke-width="3.5"')
        a += brush(bez((-w - 5, 120 - up), (-20, 127 + up * .4), (20, 127 + up * .4), (w + 5, 120 - up), 20), 4, 4, INK, 4)
        a += brush(bez((-6, 134), (4, 137), (16, 136), (24, 132), 8), 2, 4, "#eeb0a4", extra='opacity=".8"')
        corners = w + 6
        if mood == "hold":  # pressed corners, tucked cheeks
            for d in (-1, 1):
                a += brush(mir(bez((corners, 98), (corners + 12, 107), (corners + 10, 121), (corners - 1, 127), 8), d), 2, 6)
    if mood in ("hold", "smile"):
        for d in (-1, 1):
            a += brush(mir(bez((42, 66), (62, 78), (74, 94), (76, 114), 12), d), 2, 5, "#4a2517")
    return a + smooth([(-22, 157), (0, 152), (22, 157), (0, 163)], "#4a2517", 'opacity=".5"')


def hair_back():
    pts = [(10, -218), (92, -200), (150, -128), (164, -20), (166, 90), (176, 196), (150, 252), (96, 244), (0, 220), (-96, 246), (-154, 256), (-178, 196), (-168, 90), (-166, -20), (-150, -132), (-84, -204)]
    return smooth(pts, "url(#hairN)", f'{LINE} stroke-width="9"')


def hair_front():
    """Side part on the picture right, swept across and tucked down."""
    left = [(36, -172), (10, -214), (-80, -204), (-150, -130), (-168, -10), (-170, 100), (-176, 190), (-152, 246), (-120, 206), (-112, 110), (-122, 20), (-112, -54), (-76, -108), (-16, -146)]
    right = [(32, -172), (24, -212), (94, -198), (152, -124), (166, -10), (168, 100), (176, 190), (152, 244), (124, 204), (118, 110), (126, 20), (116, -60), (84, -122)]
    a = smooth(left, "url(#hairN)", f'{LINE} stroke-width="6"') + smooth(right, "url(#hairN)", f'{LINE} stroke-width="6"')
    for p, w in ((bez((20, -188), (-70, -186), (-136, -110), (-146, 0)), 13), (bez((6, -174), (-66, -158), (-122, -90), (-134, 0)), 6), (bez((-148, 40), (-152, 100), (-158, 150), (-158, 210)), 8)):
        a += brush(p, 1, 1, "#5f78b8", w)
    for p, w in ((bez((44, -186), (104, -170), (142, -96), (148, 0)), 11), (bez((52, -168), (100, -146), (128, -84), (134, -10)), 5), (bez((146, 50), (148, 110), (156, 160), (154, 212)), 9)):
        a += brush(p, 1, 1, "#ffc98a", w)
    return a


def coat():
    a = smooth([(-52, 130), (52, 130), (58, 230), (96, 300), (0, 380), (-96, 300), (-58, 230)], "url(#neckN)", f'{LINE} stroke-width="7"')
    a += smooth([(-60, 150), (0, 206), (60, 150), (56, 214), (0, 246), (-56, 214)], "#2b140d", 'opacity=".62"')
    a += poly([(-110, 290), (0, 392), (110, 290), (150, 640), (-150, 640)], "#23346e", f'{LINE} stroke-width="7"')
    body = [(-84, 262), (-190, 304), (-290, 350), (-340, 450), (-360, 660), (-60, 660), (-14, 470), (-60, 380)]
    for d in (-1, 1):
        a += smooth(mir([(-x, y) for x, y in body], d), "url(#coatN)", f'{LINE} stroke-width="9"')
        lapel = [(74, 254), (128, 292), (156, 372), (112, 392), (126, 432), (14, 560), (6, 480), (66, 372)]
        a += poly(mir(lapel, d), "#dfe6f1" if d < 0 else "#fffdf6", f'{LINE} stroke-width="8"')
        a += brush(mir(bez((250, 420), (236, 480), (240, 560), (252, 640)), d), 3, 7) + feather(mir(bez((300, 366), (332, 430), (344, 520), (350, 600), 10), d), 40, d, 1, 7)
    return a


def bust(mood="hold"):
    a = [hair_back(), coat(), smooth(FACE, "url(#skinN)", f'{LINE} stroke-width="8"')]
    # planes: shadow side, cheek light, forehead light
    a.append(smooth([(-118, -92), (-126, -16), (-120, 50), (-99, 112), (-61, 161), (-20, 187), (-34, 160), (-66, 120), (-84, 66), (-86, 10), (-92, -40), (-84, -110)], "#4a2517", 'opacity=".62"'))
    a.append(smooth([(48, 30), (86, 22), (112, 40), (96, 76), (62, 82)], "#e6ab7c", 'opacity=".6"') + smooth([(-20, -120), (30, -134), (84, -110), (88, -84), (30, -92)], "#dda073", 'opacity=".5"'))
    a.append(smooth([(-22, 172), (6, 166), (30, 172), (8, 183)], "#d99a6e", 'opacity=".55"'))
    a.append(feather(bez((-124, 30), (-114, 84), (-88, 134), (-50, 168), 12), 30, -1, 1, 6))
    a += [eye(-1, mood), eye(1, mood), brow(-1, mood), brow(1, mood), nose(), mouth(mood), hair_front()]
    for d in (-1, 1):
        a.append(f'<circle cx="{d * 127}" cy="82" r="8" fill="#ffd23c" stroke="{INK}" stroke-width="4"/>')
    return "".join(a)


def back(rim="#ffb45a"):
    """Seen from behind, looking away. rim lights the picture right edge."""
    a = [smooth([(-70, 236), (-190, 296), (-300, 346), (-350, 450), (-372, 700), (372, 700), (350, 450), (300, 346), (190, 296), (70, 236)], "#5a6a90", f'{LINE} stroke-width="9"')]
    a.append(brush([(0, 270), (4, 700)], 4, 8) + feather(bez((-330, 420), (-344, 520), (-350, 600), (-354, 690), 10), 60, -1, 1, 9))
    a.append(brush(bez((90, 262), (210, 306), (300, 340), (342, 440)), 5, 9, rim, 6) + brush([(342, 440), (362, 690)], 11, 7, rim))
    a.append(hair_back())
    for p, w, c in ((bez((20, -200), (-60, -140), (-90, 20), (-80, 220)), 9, "#3a4a80"), (bez((-70, -180), (-130, -90), (-140, 60), (-134, 226)), 8, "#3a4a80"), (bez((40, -196), (60, -90), (66, 60), (56, 214)), 7, "#5a4a50"),
                    (bez((70, -196), (142, -140), (156, -20), (158, 90)), 15, rim), (bez((158, 100), (162, 150), (166, 180), (146, 238)), 11, rim)):
        a.append(brush(p, 1, 1, c, w))
    return "".join(a)
