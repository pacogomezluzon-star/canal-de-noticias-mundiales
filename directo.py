"""Descarga directa de fotos de Wikimedia Commons a 1280 px (tamaño estándar: a 1920 px Commons devuelve 429).
Uso: python3 directo.py   (lee fotos/plan.json)
plan.json: {"1120_a": {"title": "Archivo.jpg", "lic": "CC BY-SA 4.0", "author": "Autor"}, ...}
(o "1120_a": "Archivo.jpg" si no se conoce la licencia; luego hay que completarla en creditos.json)."""
import json, hashlib, urllib.parse, urllib.request, urllib.error, time, os
UA = {"User-Agent": "MinutoMundiNewsBot/1.0 (https://www.instagram.com/minuto.mundi/) python-urllib"}
plan = json.load(open("fotos/plan.json"))
cred = json.load(open("fotos/creditos.json")) if os.path.exists("fotos/creditos.json") else {}
for k, v in plan.items():
    meta = v if isinstance(v, dict) else {"title": v}
    t = meta["title"]; dest = f"fotos/{k}.jpg"
    if os.path.exists(dest) and os.path.getsize(dest) > 5000:
        print("ya", k); continue
    n = t.replace(" ", "_"); h = hashlib.md5(n.encode()).hexdigest(); q = urllib.parse.quote(n)
    base = f"https://upload.wikimedia.org/wikipedia/commons/thumb/{h[0]}/{h[:2]}/{q}/"
    urls = [base + f"{w}px-{q}" for w in (1280, 960)] + [f"https://upload.wikimedia.org/wikipedia/commons/{h[0]}/{h[:2]}/{q}"]
    if t.lower().endswith((".png", ".svg", ".tif", ".tiff")):
        urls = [u + (".png" if t.lower().endswith((".svg", ".tif", ".tiff")) else "") for u in urls[:2]] + urls[2:]
    ok = False
    for u in urls:
        for att in range(3):
            try:
                d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
                if len(d) > 5000:
                    open(dest, "wb").write(d); ok = True
                break
            except urllib.error.HTTPError as e:
                print("  ", e.code, u[-60:], flush=True)
                if e.code == 429: time.sleep(min(30, int(e.headers.get("retry-after") or 10))); continue
                break
            except urllib.error.URLError:
                time.sleep(3)
        if ok: break
    if ok:
        cred[k] = {"title": t, "lic": meta.get("lic", ""), "author": meta.get("author", "")}
        json.dump(cred, open("fotos/creditos.json", "w"), ensure_ascii=False, indent=1)
        print("ok", k, os.path.getsize(dest), flush=True)
    else:
        print("FALLO", k, flush=True)
    time.sleep(1)
print("FIN")
