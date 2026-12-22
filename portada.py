"""Portada del día: globo con chinchetas + «LAS 5 DE HOY» + 3 titulares gancho.
Uso: python3 portada.py guion.json salida.jpg "Titular 1" "Titular 2" "Titular 3"
Todo el texto va dentro de la zona central 3:4 (lo que enseña la cuadrícula de Instagram).
"""
import sys, json, math, numpy as np
from PIL import Image, ImageDraw
import globo, render as R
W, H = 1080, 1920
g = json.load(open(sys.argv[1])); out = sys.argv[2]; heads = sys.argv[3:6]
foto = sys.argv[6] if len(sys.argv) > 6 else None   # id de foto de la noticia principal (fondo variable)
bg = R.make_bg().convert("RGBA")
if foto:
    import render2 as V
    from PIL import ImageEnhance
    ph = ImageEnhance.Brightness(V.ken(V.prep(foto), 0.4, 1)).enhance(0.75).convert("RGBA")
    bg = ph
pins = [s["mapa"]["pins"][0] for s in g["segmentos"] if s.get("mapa")]
lon0, lat0 = -40, 28
GY, GR = 1560, 560
gl = globo.render((W, H), lon0, lat0, GR, GY, hilite=[], ss=2, glow=not foto)
bg.alpha_composite(gl)
d = ImageDraw.Draw(bg)
for p in []:
    x, y, c = globo.project(np.array([math.radians(p[0])]), np.array([math.radians(p[1])]),
                            math.radians(lon0), math.radians(lat0), GR, W / 2, GY)
    if c[0] > 0.05: globo.draw_pin(d, float(x[0]), float(y[0]), 1.0, "")
# oscurecer arriba para el texto
sh = Image.new("L", (W, H), 0); ds = ImageDraw.Draw(sh)
for y in range(H): ds.line((0, y, W, y), fill=int(230 * max(0, 1 - y / 1250)))
bg = Image.composite(Image.new("RGBA", (W, H), (0, 0, 0, 255)), bg, sh)
d = ImageDraw.Draw(bg)
R.header(d, g["fecha"], 0, 0, 0)
big = R.font("InterDisplay-Bold.otf", 150)
d.text((70, 300), "LAS 5", font=big, fill=(245, 247, 252), stroke_width=4, stroke_fill=(0, 0, 0))
d.text((70, 455), "DE HOY", font=big, fill=(235, 45, 58), stroke_width=4, stroke_fill=(0, 0, 0))
f = R.font("Inter-ExtraBold.otf", 56)
y = 680
for h in heads:
    lines = R.wrap(d, h.upper(), f, W - 190)
    hh = 70 * len(lines) + 30
    d.rounded_rectangle((70, y, W - 70, y + hh), 22, fill=(8, 12, 26, 235))
    d.rounded_rectangle((70, y, 84, y + hh), 7, fill=(255, 210, 60))
    for i, ln in enumerate(lines):
        d.text((112, y + 18 + i * 70), ln, font=f, fill=(245, 247, 252))
    y += hh + 22
for p in pins:
    x, y2, c = globo.project(np.array([math.radians(p[0])]), np.array([math.radians(p[1])]),
                            math.radians(lon0), math.radians(lat0), GR, W / 2, GY)
    if c[0] > 0.05: globo.draw_pin(d, float(x[0]), float(y2[0]), 1.0, "")
bg.convert("RGB").save(out, quality=92)
