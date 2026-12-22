#!/usr/bin/env python3
"""Minuto Mundo v3 — globo con chincheta que entra al país + fotos del tema.

Uso: python3 render3.py guion.json voz.mp3 salida.mp4 palabras.json
Segmento "noticia" con "mapa": {"centro": [lon, lat], "zoom": R_final, "paises": [...],
                                "pins": [[lon, lat, "ETIQUETA"], ...]}
Sin "mapa" (p. ej. misma zona que la anterior) pasa directo a las fotos.
"""
import json, math, os, sys, subprocess
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
import render2 as V
import globo
from render import W, H, FPS, ease, font, RED, WHITE

MAPD = 2.7     # duración del vuelo al país
GCY = 1060     # centro vertical del globo
R0 = 420       # radio del globo visto entero


def ease_io(t):
    t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)


def ease_in(t):
    t = max(0.0, min(1.0, t)); return t ** 2.2


def globe_frame(bg, mp, prev, lt):
    lon_t, lat_t = mp["centro"]
    k = ease_io(lt / 1.15)
    lon = globo.lerp_lon(prev[0], lon_t, k)
    lat = prev[1] + (lat_t - prev[1]) * k
    Rz = R0 + 50 * k
    z = ease_in((lt - 1.25) / (MAPD - 1.25))
    if z > 0:
        Rz = (R0 + 50) * (mp["zoom"] / (R0 + 50)) ** z
    pin_k = max(0.0, min(1.0, (lt - 0.85) / 0.75))
    hl_k = max(0.0, min(1.0, (lt - 1.0) / 0.5))
    g = globo.render((W, H), lon, lat, Rz, GCY, hilite=mp.get("paises", []),
                     pins=[tuple(p) for p in mp.get("pins", [])], pin_k=pin_k, hl_k=hl_k, ss=2)
    img = bg.copy(); img.alpha_composite(g)
    img = img.convert("RGB")
    if lt > MAPD - 0.18:  # destello al entrar
        a = (lt - (MAPD - 0.18)) / 0.18
        img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.75 * a)
    return img


def intro_frame(bg, segs, lt, sd):
    pins = []
    for s in segs:
        if s.get("mapa"):
            for p in s["mapa"]["pins"][:1]: pins.append((p[0], p[1]))
    lon = -45 + 50 * (lt / sd)
    g = globo.render((W, H), lon, 28, R0, GCY, pins=[], ss=2)
    img = bg.copy(); img.alpha_composite(g)
    d = ImageDraw.Draw(img)
    for i, (plon, plat) in enumerate(pins):
        k = (lt - 0.6 - i * 0.45) / 0.7
        if k <= 0: continue
        import numpy as np
        x, y, c = globo.project(np.array([math.radians(plon)]), np.array([math.radians(plat)]),
                                math.radians(lon), math.radians(28), R0, W / 2, GCY)
        if c[0] > 0.05:
            globo.draw_pin(d, float(x[0]), float(y[0]), min(1.0, k), "")
    return img.convert("RGB")


SAFE_K, SAFE_X, SAFE_Y = 0.84, 86, 150   # zona segura de Reels/TikTok (los móviles altos recortan ~50 px por lado
                                          # y el pie y los botones tapan la parte de abajo): todo el diseño se reduce al 84 %
CRED_Y = 1665                             # crédito por encima del pie (antes 1880, quedaba tapado)


def safe(img):
    """Encaja el fotograma entero en la zona segura; el borde es el mismo fotograma, ampliado, desenfocado y oscurecido."""
    from PIL import ImageFilter
    small = img.resize((W // 10, H // 10), Image.BILINEAR).filter(ImageFilter.GaussianBlur(3))
    bgf = small.resize((W, H), Image.BILINEAR).point(lambda v: int(v * 0.35))
    fg = img.resize((int(W * SAFE_K), int(H * SAFE_K)), Image.LANCZOS)
    bgf.paste(fg, (SAFE_X, SAFE_Y))
    return bgf


def main(guion, audio, out, wordsfile):
    g = json.load(open(guion))
    segs = g["segmentos"]
    _, dur = R.detect_silences(audio)
    words = R.align_words(segs, wordsfile, dur)
    segs[-1]["t1"] = dur + 1.5
    dur += 1.5
    news = [s for s in segs if s["tipo"] == "noticia"]
    cache = {p: V.prep(p) for s in segs for p in s.get("fotos", [])}
    mask = V.shade()
    black = Image.new("RGB", (W, H), (0, 0, 0))
    bg = R.make_bg().convert("RGBA")
    plain = bg.convert("RGB")
    # centro de partida de cada vuelo = destino del vuelo anterior
    prev = (-20.0, 28.0)
    for s in segs:
        if s.get("mapa"):
            s["_prev"] = prev; prev = tuple(s["mapa"]["centro"])
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", audio, "-af", "apad", "-t", f"{dur:.2f}",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)):
        t = f / FPS
        seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
        lt, sd = t - seg["t0"], seg["t1"] - seg["t0"]
        cred = ""
        mp = seg.get("mapa")
        if seg["tipo"] == "intro":
            img = intro_frame(bg, segs, lt, sd)
            img = Image.composite(black, img, V.shade().point(lambda v: int(v * 0.7)))
        elif mp and lt < MAPD:
            img = globe_frame(bg, mp, seg["_prev"], lt)
            img = Image.composite(black, img, mask.point(lambda v: int(v * 0.8)))
        elif seg.get("fotos"):
            off = MAPD if mp else 0.0
            plt, psd = lt - off, sd - off
            fotos = seg["fotos"]
            per = psd / len(fotos)
            i = min(len(fotos) - 1, int(plt / per))
            kk = (plt - i * per) / per
            img = V.ken(cache[fotos[i]], kk, i + seg.get("n", 0))
            if i + 1 < len(fotos) and plt > (i + 1) * per - 0.2:
                a = (plt - ((i + 1) * per - 0.2)) / 0.2
                img = Image.blend(img, V.ken(cache[fotos[i + 1]], 0, i + 1 + seg.get("n", 0)), min(1, a))
                if a > 0.5: i += 1
            if plt < 0.15:  # sale del destello
                img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.75 * (1 - plt / 0.15) if mp else 0.5 * (1 - plt / 0.15))
            img = Image.composite(black, img, mask)
            cred = V.credit_text(fotos[min(i, len(fotos) - 1)])
        else:
            img = plain.copy()
        d = ImageDraw.Draw(img)
        idx = news.index(seg) if seg in news else 0
        R.header(d, g["fecha"], lt / sd if seg in news else 0, idx, len(news) if seg["tipo"] != "outro" else 0)
        if seg["tipo"] == "noticia":
            V.draw_news(img, seg, lt, sd, dato_lt=lt - (MAPD + 0.2 if mp else 0.6))
        elif seg["tipo"] == "intro":
            V.draw_intro(img, seg, lt, sd)
        else:
            R.render_outro(img, seg, lt, sd)
        if seg["tipo"] != "outro":
            R.draw_sub(img, words, t)
        if cred:
            d.text((W - 60, CRED_Y), cred, font=V.F_CRED, fill=(200, 205, 215), anchor="rm")
        elif seg["tipo"] != "outro":
            d.text((W - 60, CRED_Y), "Mapa: Natural Earth", font=V.F_CRED, fill=(150, 160, 185), anchor="rm")
        ff.stdin.write(safe(img).tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    main(*sys.argv[1:5])
