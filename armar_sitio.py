#!/usr/bin/env python3
"""Arma el sitio (carpeta de salida) del repo público: página, manual, binarios del cargador y firmwares libres.

Lee data/ (lo deja web/sincronizar-repo-web.py del repo privado):
  data/version.txt, data/MANUAL.md, data/LICENSES.md, data/catalogo.json, data/firmware/*.bin
y baja de GitHub los .fwsc del catálogo (solo licencias libres) a fw/.

uso: python3 -I armar_sitio.py --out _site
"""
import argparse, hashlib, json, os, re, shutil, sys, urllib.request

RAIZ = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(RAIZ, "data")
ESTATICOS = ["index.html", "manual.html", "marked-18.4.2.umd.js", "marked-LICENSE", "esptool-js-0.7.1.bundle.js", "esptool-js-LICENSE"]
LIBRES = ("GPL", "MPL", "Apache", "MIT", "LGPL", "BSD")
PARTES = [("cargador.ino.bootloader.bin", 0x0), ("cargador.ino.partitions.bin", 0x8000), ("boot_app0.bin", 0xE000), ("cargador.ino.bin", 0x10000)]
PRECARGADOS = ["sloop", "skiff", "felucca", "amb-1"]   # marcados de entrada en la página


def bajar(url):
    req = urllib.request.Request(url, headers={"User-Agent": "expander-fm1-web"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return r.read()


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--out", required=True); out = ap.parse_args().out
    shutil.rmtree(out, ignore_errors=True)
    os.makedirs(out + "/firmware"); os.makedirs(out + "/fw")
    for f in ESTATICOS:
        shutil.copy(os.path.join(RAIZ, f), out + "/" + f)
    shutil.copytree(os.path.join(RAIZ, "fonts"), out + "/fonts")
    for f in ("MANUAL.md", "LICENSES.md"):
        shutil.copy(os.path.join(DATA, f), out + "/" + f)
    open(out + "/.nojekyll", "w").close()
    v = open(os.path.join(DATA, "version.txt")).read().strip()

    for f, _ in PARTES:
        shutil.copy(os.path.join(DATA, "firmware", f), out + "/firmware/" + f)
    pj = lambda ps: [{"file": f, "offset": o} for f, o in ps]
    json.dump({"update": pj(PARTES[3:]), "nueva": pj(PARTES)}, open(out + "/firmware/partes.json", "w"), indent=1)

    indice = []
    for e in json.load(open(os.path.join(DATA, "catalogo.json"))):
        if not any(e["licencia"].startswith(l) for l in LIBRES):
            print(f"salto {e['id']}: licencia no libre", file=sys.stderr); continue
        try:
            data = bajar(e["url_fwsc"])
        except Exception as ex:
            print(f"salto {e['id']}: {ex}", file=sys.stderr); continue
        if len(data) < 4096:
            print(f"salto {e['id']}: archivo demasiado chico", file=sys.stderr); continue
        archivo = re.sub(r"[^A-Za-z0-9._-]", "_", e["id"] + ".fwsc")
        open(f"{out}/fw/{archivo}", "wb").write(data)
        label = f"{e['nombre']} {e['version']}".strip() if e.get("version") and e["version"] not in e["nombre"] else e["nombre"]
        indice.append({"id": e["id"], "label": label, "file": archivo, "bytes": len(data), "licencia": e["licencia"], "autor": e.get("autor"),
                       "repo": e.get("repo"), "desc": e.get("descripcion_es") or "", "sha256": hashlib.sha256(data).hexdigest(),
                       "preseleccion": e["id"] in PRECARGADOS})
        print(f"ok {e['id']:14} {len(data):8} B")
    if not indice:
        sys.exit("ningún firmware: no se publica un sitio sin lista")
    json.dump({"version": v, "firmwares": indice}, open(out + "/fw/index.json", "w"), ensure_ascii=False, indent=1)
    print(f"{len(indice)} firmwares, cargador v{v}")


if __name__ == "__main__":
    main()
