"""Small inking toolkit: tapered brush strokes, feathering, halftone, lettering."""
import math
from html import escape

INK = "#0a0810"


def bez(p0, p1, p2, p3, n=28):
    out = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        out.append(tuple(u ** 3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t ** 3 * d for a, b, c, d in zip(p0, p1, p2, p3)))
    return out


def normals(pts):
    out = []
    for i in range(len(pts)):
        a, b = pts[max(0, i - 1)], pts[min(len(pts) - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        d = math.hypot(dx, dy) or 1
        out.append((-dy / d, dx / d))
    return out


def poly(pts, fill, extra=""):
    return f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)}Z" fill="{fill}" {extra}/>'


def brush(pts, w0, w1, fill=INK, belly=0.0, extra=""):
    """Tapered stroke along pts; belly swells the middle like a loaded brush."""
    ns, n = normals(pts), len(pts) - 1
    left, right = [], []
    for i, ((x, y), (nx, ny)) in enumerate(zip(pts, ns)):
        t = i / n
        w = (w0 + (w1 - w0) * t + belly * math.sin(math.pi * t)) / 2
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return poly(left + right[::-1], fill, extra)


def feather(pts, length, side=1, step=1, width=5, fill=INK, lean=0.0):
    """Tapered hatch lines growing off a contour: the classic inked shadow edge."""
    out, ns = [], normals(pts)
    n = len(pts) - 1
    for i in range(0, n + 1, step):
        (x, y), (nx, ny) = pts[i], ns[i]
        swell = math.sin(math.pi * (i + .5) / (n + 1))
        ln = length * swell * (1 if i // step % 2 else .68)
        ex = x + side * nx * ln + lean * ny * ln
        ey = y + side * ny * ln - lean * nx * ln
        px, py = ny * width / 2, -nx * width / 2
        out.append(poly([(x - px, y - py), (x + px, y + py), (ex, ey)], fill))
    return "".join(out)


def halftone(pid, color, pitch=12, r=3.6, angle=30):
    return (f'<pattern id="{pid}" width="{pitch}" height="{pitch}" patternUnits="userSpaceOnUse" patternTransform="rotate({angle})">'
            f'<circle cx="{pitch / 2}" cy="{pitch / 2}" r="{r}" fill="{color}"/></pattern>')


def letters(x, y, lines, size, fill="#111", anchor="middle"):
    return "".join(
        f'<text x="{x}" y="{y + i * size * 1.12:.1f}" font-family="Bangers, Comic Neue, Comic Sans MS, sans-serif" font-weight="700" '
        f'font-style="italic" font-size="{size}" text-anchor="{anchor}" fill="{fill}">{escape(s.upper())}</text>'
        for i, s in enumerate(lines))


def villain_balloon(cx, cy, rx, ry, lines, size, tail):
    """Black balloon with a jittered red rim, for The Resistance."""
    pts = []
    for i in range(72):
        a = i / 72 * math.tau
        k = 1 + .025 * math.sin(i * 2.7) + .02 * math.sin(i * 5.1)
        pts.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    a = math.atan2(tail[1] - cy, tail[0] - cx)
    bx, by = cx + math.cos(a) * rx * .7, cy + math.sin(a) * ry * .7
    px, py = -math.sin(a) * 26, math.cos(a) * 26
    mid = ((bx + tail[0]) / 2 + py * .8, (by + tail[1]) / 2 - px * .8)
    t = f'M{bx + px:.0f},{by + py:.0f} Q{mid[0]:.0f},{mid[1]:.0f} {tail[0]},{tail[1]} Q{mid[0] - px * .7:.0f},{mid[1] - py * .7:.0f} {bx - px:.0f},{by - py:.0f}Z'
    rim = 'stroke="#ff4a2a" stroke-width="7" stroke-linejoin="round"'
    return (f'<path d="{t}" fill="#0c070c" {rim}/>' + poly(pts, "#0c070c", rim) + f'<path d="{t}" fill="#0c070c"/>'
            + letters(cx, cy - (len(lines) - 1) * size * .56 + size * .35, lines, size, "#fff4e8"))
