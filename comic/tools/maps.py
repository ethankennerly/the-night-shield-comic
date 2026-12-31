"""Fly-in maps. Shapes: Natural Earth (public domain), trimmed into africa.json.

globe()   Earth from space, one country lit.
region()  a flat close-up, with one country lit and optional pins.
To rebuild africa.json: python3 maps.py COUNTRIES_110M.geojson COUNTRIES_50M.geojson
"""
import json
import math
import random
import sys
from pathlib import Path

from ink import INK, poly

DATA = Path(__file__).with_name("africa.json")
SEA, LAND, EDGE = "#12306e", "#2f8f86", "#0b2a44"
LIT, LIT_EDGE = "#ffcb45", "#fff3c0"

DEFS = '''<defs>
<radialGradient id="sea0" cx=".38" cy=".34" r=".8"><stop offset="0" stop-color="#4f9be8"/><stop offset=".55" stop-color="#1d4fa8"/><stop offset="1" stop-color="#081a48"/></radialGradient>
<radialGradient id="limb0" cx=".38" cy=".34" r=".78"><stop offset=".55" stop-color="#040820" stop-opacity="0"/><stop offset="1" stop-color="#040820" stop-opacity=".75"/></radialGradient>
</defs>'''


def shapes(key):
    return json.loads(DATA.read_text())[key]


def globe(cx, cy, r, lit, lon0=14, lat0=6):
    def project(lon, lat):
        a, b, c = math.radians(lon - lon0), math.radians(lat), math.radians(lat0)
        x, y = math.cos(b) * math.sin(a), math.cos(c) * math.sin(b) - math.sin(c) * math.cos(b) * math.cos(a)
        front = math.sin(c) * math.sin(b) + math.cos(c) * math.cos(b) * math.cos(a) > 0
        if not front:  # behind the Earth: slide out to the rim
            d = math.hypot(x, y) or 1
            x, y = x / d, y / d
        return (cx + x * r, cy - y * r), front

    o = [f'<circle cx="{cx}" cy="{cy}" r="{r + 16}" fill="#6fb4ff" opacity=".4" filter="url(#b18)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#sea0)"/>']
    late = ""
    for name, rings in shapes("world").items():
        for ring in rings:
            pts = [project(*p) for p in ring]
            if not any(f for _, f in pts):
                continue
            art = poly([p for p, _ in pts], LIT if name == lit else LAND, f'stroke="{LIT_EDGE if name == lit else EDGE}" stroke-width="{4 if name == lit else 1.6}" stroke-linejoin="round"')
            if name == lit:
                late += art
            else:
                o.append(art)
    return "".join(o) + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#limb0)"/>' + late + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="8"/>'


def frame(box, lon, lat, tall):
    """A projector for a panel: (lon, lat) is its center, tall is degrees of latitude."""
    (x0, y0), (x1, _), (_, y1) = box[0], box[1], box[2]
    k = (y1 - y0) / tall
    return lambda u, v: ((x0 + x1) / 2 + (u - lon) * math.cos(math.radians(lat)) * k, (y0 + y1) / 2 - (v - lat) * k)


def region(box, lon, lat, tall, lit):
    at = frame(box, lon, lat, tall)
    (x0, y0), (x1, _), (_, y1) = box[0], box[1], box[2]
    o = [f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="{SEA}"/>']
    r = random.Random(3)
    for _ in range(26):  # ripples, hidden wherever there is land
        x, y = r.uniform(x0, x1), r.uniform(y0, y1)
        o.append(f'<path d="M{x:.0f},{y:.0f} q8,-7 16,0 q8,7 16,0" fill="none" stroke="#5b8fe0" stroke-width="3" opacity=".6"/>')
    late = ""
    for name, rings in shapes("africa").items():
        for ring in rings:
            pts = [at(*p) for p in ring]
            if not any(x0 - 900 < x < x1 + 900 and y0 - 900 < y < y1 + 900 for x, y in pts):
                continue
            if name == lit:
                late += poly(pts, LIT, f'stroke="{LIT}" stroke-width="22" opacity=".5" filter="url(#b6)"') + poly(pts, LIT, f'stroke="{INK}" stroke-width="6" stroke-linejoin="round"')
            else:
                o.append(poly(pts, LAND, f'stroke="{EDGE}" stroke-width="3" stroke-linejoin="round"'))
    return "".join(o) + late


def pin(x, y, s=1.0):
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({s})"><ellipse cx="0" cy="2" rx="16" ry="6" fill="{INK}" opacity=".5"/><path d="M0,0 C-10,-24 -27,-34 -27,-56 A27,27 0 1 1 27,-56 C27,-34 10,-24 0,0Z" fill="#e0301f" stroke="{INK}" stroke-width="7"/>'
            f'<circle cx="0" cy="-56" r="10" fill="#fff"/></g>')


def rebuild(small, fine):
    def rings(path, keep, digits):
        out = {}
        for f in json.loads(Path(path).read_text())["features"]:
            p, g = f["properties"], f["geometry"]
            if keep(p):
                polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
                out[p["ADMIN"]] = [[[round(a, digits), round(b, digits)] for a, b in (q[:2] for q in poly_[0])] for poly_ in polys]
        return out

    DATA.write_text(json.dumps({"world": rings(small, lambda p: p["ADMIN"] != "Antarctica", 1), "africa": rings(fine, lambda p: p["CONTINENT"] == "Africa", 2)}, separators=(",", ":")))
    print(DATA, DATA.stat().st_size)


if __name__ == "__main__":
    rebuild(sys.argv[1], sys.argv[2])
