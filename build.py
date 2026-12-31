"""Draw comic pages, export them for the web, and write index.html.

    python3 build.py 14       redraw page 14, then index.html
    python3 build.py 2 14     redraw two pages, then index.html
    python3 build.py all      redraw every page (a few minutes)
    python3 build.py          only index.html, after a change to pages.json or site/

pages.json is the one list of pages. A page with no "draw" script is shown as
"still being drawn". Needs rsvg-convert (librsvg) and cwebp (webp).
"""
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = json.loads((ROOT / "pages.json").read_text())
WIDTH, HEIGHT = 1600, 2473  # pixels. The drawings are 1320 x 2040


def web_image(number):
    return ROOT / "pages" / f"page-{number:02d}.webp"


def draw(page):
    """Script to SVG to WebP. A picture looks the same everywhere; an SVG would need our fonts."""
    number = page["page"]
    svg = ROOT / "comic" / "art" / f"page-{number:02d}.svg"
    subprocess.run([sys.executable, "-B", str(ROOT / "comic" / "tools" / f"{page['draw']}.py"), str(svg)], check=True, stdout=subprocess.DEVNULL)
    with tempfile.TemporaryDirectory() as tmp:
        png = Path(tmp) / "page.png"
        subprocess.run(["rsvg-convert", "-w", str(WIDTH), "-h", str(HEIGHT), "-o", str(png), str(svg)], check=True)
        web_image(number).parent.mkdir(exist_ok=True)
        subprocess.run(["cwebp", "-quiet", "-q", "84", "-m", "6", "-sharp_yuv", str(png), "-o", str(web_image(number))], check=True)
    print(f"page {number}: {web_image(number).stat().st_size // 1024} KB")


def section(page, total):
    n, title = page["page"], escape(page["title"])
    head = f'<section id="page-{n}" class="page" data-title="{title}">\n<h2 tabindex="-1">Page {n}: {title}</h2>\n'
    if not page.get("draw"):
        return head + f'<div class="sheet pending"><p><strong>{title}</strong>Page {n} is still being drawn.</p></div>\n</section>'
    if not web_image(n).exists():
        sys.exit(f"Page {n} has no picture yet. Run: python3 build.py {n}")
    panels = "\n".join(
        "<li>" + f'<p>{escape(p["picture"])}</p>' + "".join(f'<p class="words">{escape(t)}</p>' for t in p.get("text", [])) + "</li>" for p in page["panels"])
    links = "\n".join(f'<li><a href="{escape(s["url"])}">{escape(s["name"])}</a></li>' for s in page.get("sources", []))
    links = f"\n<h3>Sources</h3>\n<ol>\n{links}\n</ol>" if links else ""
    lazy = "" if n == 1 else ' loading="lazy"'
    return (head + f'<img class="sheet" src="pages/{web_image(n).name}" width="{WIDTH}" height="{HEIGHT}"{lazy} alt="{escape(page["alt"])} Full text below the picture.">\n'
            f'<details><summary>Read page {n} as text</summary>\n<ol>\n{panels}\n</ol>{links}\n</details>\n</section>')


def write_index():
    html = (ROOT / "site" / "template.html").read_text()
    links = "\n".join(f'<li><a href="#page-{p["page"]}" aria-label="Page {p["page"]}: {escape(p["title"])}">{p["page"]}</a></li>' for p in PAGES)
    html = html.replace("{{pages}}", "\n\n".join(section(p, len(PAGES)) for p in PAGES)).replace("{{links}}", links).replace("{{total}}", str(len(PAGES)))
    (ROOT / "index.html").write_text(html)
    print("index.html:", sum(1 for p in PAGES if p.get("draw")), "of", len(PAGES), "pages drawn")


def main(args):
    ready = {p["page"]: p for p in PAGES if p.get("draw")}
    numbers = list(ready) if args == ["all"] else [int(a) for a in args]
    for n in numbers:
        if n not in ready:
            sys.exit(f'Page {n} needs a "draw" script, "alt" and "panels" in pages.json first.')
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(draw, [ready[n] for n in numbers]))
    write_index()


if __name__ == "__main__":
    main(sys.argv[1:])
