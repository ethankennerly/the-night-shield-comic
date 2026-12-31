# The Night Shield

A superhero comic about a mutant mosquito, a new bed net, and the scientists who nearly gave up on it.

The story dramatizes real research. Every line Dr. Corine Ngufor speaks is a real quote, sometimes shortened. The mosquitoes' costumes and voices are invented, and so are some scenes. This is an independent work.

## Read it on your computer

```sh
python3 -m http.server 8000
```

Then open <http://localhost:8000>. Stop it with Control-C.

## Add a page

1. Write the script that draws it, such as `comic/tools/art_page14.py`. It takes one argument, the SVG file to write.
2. In `pages.json`, fill in that page's entry:
   - `draw`: the script's name, without `.py`.
   - `alt`: one sentence saying what the page shows.
   - `panels`: for each panel, a `picture` description and the `text` written in it.
   - `sources` (optional): links to show under the text version, each with a `name` and a `url`.
3. Run `python3 build.py 14`.

That draws the page, exports `pages/page-14.webp` and rewrites `index.html`. Don't edit `index.html` by hand.

A page with no `draw` entry appears as "still being drawn".

| Command | What it does |
|---|---|
| `python3 build.py 14` | Redraws page 14 and rewrites `index.html` |
| `python3 build.py` | Only rewrites `index.html`, after a change to the words or the design |
| `python3 build.py all` | Redraws every page |

You need Python 3, plus `rsvg-convert` and `cwebp` (`brew install librsvg webp`). Draw on a Mac, because the lettering uses the Comic Sans and Impact fonts that come with it.

## Publish it with GitHub Pages

1. Create an empty repo on GitHub, then push this one to it.
2. On GitHub, open **Settings**, then **Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, then `main` and `/ (root)`. Save.

After a minute or two, it appears at `https://YOUR-NAME.github.io/the-night-shield-comic/`. After that, every push updates it.

## What's here

| Path | What it is |
|---|---|
| `index.html` | The reader. Written by `build.py` |
| `pages.json` | The list of pages, with a text version of each |
| `pages/` | The finished pages as pictures |
| `site/` | The reader's template, styles and script |
| `comic/art/` | The same pages as SVG drawings |
| `comic/tools/` | The Python scripts that draw them |

Map outlines: [Natural Earth](https://www.naturalearthdata.com/), public domain.

## License

[CC BY-NC 4.0](LICENSE). You may share and adapt this comic if you give credit, link to the license, say what you changed, and don't use it commercially.

Suggested credit: *The Night Shield*, <https://github.com/ethankennerly/the-night-shield-comic>, CC BY-NC 4.0.

Quotes from Dr. Ngufor and the World Health Organization belong to their sources. The map outlines are public domain.
