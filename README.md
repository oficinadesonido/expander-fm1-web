# Expander FM-1: web loader

Web page for the Expander (a box that plugs into the M-VAVE FM-1 over USB):

- updates the Expander firmware over USB-C from the browser (Chrome, Edge or Opera);
- prepares the microSD card (`fw`, `songs`, `dl` folders and free-software firmwares);
- shows the user manual (`MANUAL.md`).

Published with GitHub Pages: rebuilt on every push and every Monday (it downloads the current `.fwsc` files of the free firmwares listed in `data/catalogo.json`).

## Files

| Path | What it is |
|---|---|
| `index.html`, `manual.html` | The page and the manual viewer |
| `armar_sitio.py` | Builds the site into a folder (`python3 -I armar_sitio.py --out _site`) |
| `data/` | Loader binaries, `MANUAL.md`, `LICENSES.md`, firmware list. Generated from the Expander project, do not edit by hand |
| `fonts/` | CF Arche Grotesk and CF Crónica Mono, by Joaquín Contreras Soto (JKO), used on the page |
| `esptool-js-*`, `marked-*` | esptool-js 0.7.1 (Espressif, Apache-2.0) and marked 18.4.2 (MIT), with their licenses |

## Test locally

```bash
python3 -I armar_sitio.py --out /tmp/expander-sitio
cd /tmp/expander-sitio && python3 -m http.server 8123
```

Open `http://localhost:8123`. Web Serial works on `localhost`.

## Licenses

Each firmware that the page offers keeps its own license: see `LICENSES.md`. The fonts are the property of their author.
