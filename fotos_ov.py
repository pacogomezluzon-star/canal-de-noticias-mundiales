"""Busca fotos libres en Openverse (Flickr + Wikimedia, licencias que permiten uso comercial y modificación),
baja candidatas y hace una hoja de contactos para revisarlas A OJO.
  python3 fotos_ov.py buscar "<consulta en inglés>" <prefijo> [n=8]
      -> fotos/cand/<prefijo>_<i>.jpg, fotos/cand/<prefijo>.json y fotos/cand/<prefijo>_hoja.jpg
  python3 fotos_ov.py elegir <prefijo>_<i> <id_final>
      -> copia a fotos/<id_final>.jpg y escribe el crédito en fotos/creditos.json
Las URL de upload.wikimedia.org pueden dar 429; las de Flickr (live.staticflickr.com) bajan bien."""
import sys, os, json, shutil, urllib.request, urllib.parse
from PIL import Image, ImageDraw
UA = {"User-Agent": "MinutoMundiNewsBot/1.0 (https://www.instagram.com/minuto.mundi/)"}
CAND = "fotos/cand"; os.makedirs(CAND, exist_ok=True)
LIC = {"by": "CC BY", "by-sa": "CC BY-SA", "cc0": "CC0", "pdm": "Dominio público"}

def buscar(q, pref, n=8):
    params = {"q": q, "license_type": "commercial,modification", "page_size": "20", "mature": "false"}
    r = json.load(urllib.request.urlopen(urllib.request.Request("https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(params), headers=UA), timeout=40))
    res = [x for x in r["results"] if (x.get("width") or 0) >= 1000 and (x.get("height") or 0) >= 650]
    res.sort(key=lambda x: (x.get("source") != "flickr", -(x.get("width") or 0)))
    out = []
    for x in res:
        if len(out) >= n: break
        url = x["url"]
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read()
        except Exception as e:
            continue
        if len(d) < 30000: continue
        i = len(out) + 1; p = f"{CAND}/{pref}_{i}.jpg"; open(p, "wb").write(d)
        try: Image.open(p).verify()
        except Exception: os.remove(p); continue
        lic = LIC.get(x["license"], x["license"].upper()) + (" " + x["license_version"] if x.get("license_version") and x["license"] not in ("cc0", "pdm") else "")
        out.append({"id": f"{pref}_{i}", "title": x.get("title") or "", "author": (x.get("creator") or "")[:60], "lic": lic,
                    "source": x.get("source"), "page": x.get("foreign_landing_url"), "tags": [t["name"] for t in (x.get("tags") or [])][:10]})
    json.dump(out, open(f"{CAND}/{pref}.json", "w"), ensure_ascii=False, indent=1)
    # hoja de contactos
    W, H = 360, 270; cols = 4; rows = (len(out) + cols - 1) // cols or 1
    sheet = Image.new("RGB", (cols * W, rows * (H + 40)), "white"); d = ImageDraw.Draw(sheet)
    for k, o in enumerate(out):
        im = Image.open(f"{CAND}/{o['id']}.jpg").convert("RGB"); im.thumbnail((W, H))
        x, y = (k % cols) * W, (k // cols) * (H + 40); sheet.paste(im, (x, y)); d.text((x + 4, y + H + 4), f"{o['id']}: {o['title'][:40]}", fill="black")
    sheet.save(f"{CAND}/{pref}_hoja.jpg")
    for o in out: print(o["id"], "|", o["title"][:60], "|", o["lic"], "|", o["author"][:25], "|", ",".join(o["tags"][:5]))

def elegir(cid, final):
    pref = cid.rsplit("_", 1)[0]
    o = next(x for x in json.load(open(f"{CAND}/{pref}.json")) if x["id"] == cid)
    shutil.copy(f"{CAND}/{cid}.jpg", f"fotos/{final}.jpg")
    c = json.load(open("fotos/creditos.json")) if os.path.exists("fotos/creditos.json") else {}
    c[final] = {"title": o["title"], "lic": o["lic"], "author": o["author"], "source": o["source"], "page": o["page"]}
    json.dump(c, open("fotos/creditos.json", "w"), ensure_ascii=False, indent=1)
    print("ok", final, o["lic"], o["author"])

if __name__ == "__main__":
    if sys.argv[1] == "buscar": buscar(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 8)
    else: elegir(sys.argv[2], sys.argv[3])
