#!/usr/bin/env python3
"""Historias de Instagram: una imagen 1080x1920 por noticia del guion.

Uso: python3 historias.py <día>/guion.json <día>/historias/
Cada noticia: foto del tema a pantalla completa (oscurecida), mini-globo con la chincheta
del sitio, «N/5» + etiqueta, titular, dato clave, fuentes y crédito de la foto.
Todo el texto queda entre y=260 y y=1640 (fuera de las zonas que tapa Instagram).
"""
import json, os, sys, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
import render2 as V
import globo
from render import W, H, RED, WHITE, YEL, font

g = json.load(open(sys.argv[1]))
out = sys.argv[2]
os.makedirs(out, exist_ok=True)
F_HEAD = font("InterDisplay-Bold.otf", 84)
F_TXT = font("Inter-Bold.otf", 40)
F_DATO = font("Inter-ExtraBold.otf", 130)
news = [s for s in g["segmentos"] if s["tipo"] == "noticia"]
prev_map = None
for s in news:
    # cada historia con SU sitio: "mapa" o, si la noticia va sin vuelo en el vídeo, "mapa_historia"
    mp = s.get("mapa") or s.get("mapa_historia")
    foto = s["fotos"][0] if s.get("fotos") else None
    if foto:
        img = V.ken(V.prep(foto), 0.3, s["n"])
    else:
        img = R.make_bg()
    # oscurecer todo un poco y mucho abajo/arriba
    m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
    for y in range(H):
        a = 110
        if y < 700: a = max(a, int(235 * (1 - y / 700) ** 0.8))
        if y > 1000: a = max(a, int(240 * ((y - 1000) / (H - 1000)) ** 0.7))
        dm.line((0, y, W, y), fill=a)
    img = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), img, m)
    d = ImageDraw.Draw(img)
    # cabecera
    d.rounded_rectangle((60, 270, 112, 322), 12, fill=RED)
    d.text((86, 296), "M", font=R.F_TAG, fill=WHITE, anchor="mm")
    d.text((132, 296), "MINUTO MUNDI", font=R.F_LOGO, fill=WHITE, anchor="lm")
    d.text((W - 60, 296), g["fecha"].upper(), font=R.F_TAG, fill=(220, 225, 235), anchor="rm")
    # mini globo con chincheta (arriba a la derecha)
    if mp:
        GR, GS = 150, 340
        gl = globo.render((GS, GS), mp["centro"][0], mp["centro"][1], GR, GS / 2,
                          hilite=mp.get("paises", []), hl_k=1, pins=[], ss=2, glow=False)
        ring = Image.new("RGBA", (GS, GS), (0, 0, 0, 0))
        ImageDraw.Draw(ring).ellipse((GS / 2 - GR - 6, GS / 2 - GR - 6, GS / 2 + GR + 6, GS / 2 + GR + 6), outline=(255, 255, 255, 230), width=5)
        gl.alpha_composite(ring)
        dg = ImageDraw.Draw(gl)
        p = mp["pins"][0]
        x, y, c = globo.project(np.array([math.radians(p[0])]), np.array([math.radians(p[1])]),
                                math.radians(mp["centro"][0]), math.radians(mp["centro"][1]), GR, GS / 2, GS / 2)
        globo.draw_pin(dg, float(x[0]), float(y[0]), 1.0, "")
        img.paste(gl, (W - GS - 30, 360), gl)
        d = ImageDraw.Draw(img)
        lbl = p[2]
        tw = d.textlength(lbl, font=R.F_TAG)
        d.rounded_rectangle((W - 30 - GS / 2 - tw / 2 - 16, 700, W - 30 - GS / 2 + tw / 2 + 16, 750), 10, fill=(255, 255, 255))
        d.text((W - 30 - GS / 2, 725), lbl, font=R.F_TAG, fill=(12, 18, 36), anchor="mm")
    # etiqueta + titular
    tag = f"{s['n']}/5 · " + s["tag"].upper()
    tw = d.textlength(tag, font=R.F_TAG)
    d.rounded_rectangle((60, 800, 60 + tw + 44, 860), 10, fill=RED)
    d.text((82, 830), tag, font=R.F_TAG, fill=WHITE, anchor="lm")
    y = 890
    for ln in R.wrap(d, s["titular"], F_HEAD, W - 120):
        d.text((60, y), ln, font=F_HEAD, fill=WHITE, stroke_width=3, stroke_fill=(0, 0, 0))
        y += 98
    # dato
    if s.get("dato"):
        y += 30
        lines = R.wrap(d, s.get("dato_txt", ""), F_TXT, W - 200)[:3]
        hgt = 165 + 52 * len(lines)
        d.rounded_rectangle((60, y, W - 60, y + hgt), 26, fill=(8, 12, 26))
        d.rounded_rectangle((60, y, 74, y + hgt), 7, fill=YEL)
        d.text((104, y + 16), s["dato"], font=F_DATO, fill=YEL)
        for j, ln in enumerate(lines):
            d.text((104, y + 165 + j * 52 - 12), ln, font=F_TXT, fill=WHITE)
        y += hgt
    d.text((64, min(y + 26, 1600)), "Fuentes: " + s.get("fuente", ""), font=R.F_SMALL, fill=(225, 230, 240))
    if foto:
        d.text((W - 40, 1640), V.credit_text(foto), font=V.F_CRED, fill=(190, 196, 210), anchor="rm")
    img.save(os.path.join(out, f"historia_{s['n']}.jpg"), quality=92)
print("ok", len(news))
