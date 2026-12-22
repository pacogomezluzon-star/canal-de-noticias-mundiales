"""Globo terráqueo animado (proyección ortográfica) para Minuto Mundo.

Datos: Natural Earth vía world-atlas (TopoJSON, dominio público).
"""
import json, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
TOPO = os.path.join(HERE, "mapa", "package", "countries-50m.json")

OCEAN = (12, 22, 48)
LAND = (34, 56, 102)
EDGE = (70, 100, 160)
HILITE = (235, 45, 58)
HEDGE = (255, 150, 150)


def _decode(path):
    t = json.load(open(path))
    sx, sy = t["transform"]["scale"]; tx, ty = t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        a = np.array(a, dtype=np.float64)
        a = np.cumsum(a, axis=0)
        arcs.append(np.column_stack([a[:, 0] * sx + tx, a[:, 1] * sy + ty]))

    def ring(idx):
        pts = []
        for i in idx:
            seg = arcs[i] if i >= 0 else arcs[~i][::-1]
            pts.append(seg if not pts else seg[1:])
        return np.vstack(pts)

    countries = []
    for g in t["objects"]["countries"]["geometries"]:
        name = (g.get("properties") or {}).get("name", "")
        polys = []
        if g["type"] == "Polygon":
            polys = [g["arcs"]]
        elif g["type"] == "MultiPolygon":
            polys = g["arcs"]
        rings = [np.radians(ring(r)) for p in polys for r in p[:1]]  # solo anillo exterior
        countries.append((name, rings))
    return countries


COUNTRIES = _decode(TOPO)
# todos los anillos concatenados para proyectar de una vez
_ALL = [(ci, r) for ci, (_, rings) in enumerate(COUNTRIES) for r in rings]


def project(lon, lat, lon0, lat0, R, cx, cy):
    """lon/lat en radianes (arrays). Devuelve x, y, visible."""
    dl = lon - lon0
    cosc = math.sin(lat0) * np.sin(lat) + math.cos(lat0) * np.cos(lat) * np.cos(dl)
    x = R * np.cos(lat) * np.sin(dl)
    y = R * (math.cos(lat0) * np.sin(lat) - math.sin(lat0) * np.cos(lat) * np.cos(dl))
    back = cosc < 0
    if np.any(back):  # pegar al horizonte los puntos de la cara oculta
        n = np.hypot(x[back], y[back]) + 1e-9
        x = x.copy(); y = y.copy()
        x[back] = x[back] / n * R; y[back] = y[back] / n * R
    return cx + x, cy - y, cosc


def render(size, lon0, lat0, R, cy, hilite=(), pins=(), pin_k=1.0, hl_k=1.0, ss=2, glow=True):
    """Dibuja el globo. lon0/lat0 en grados (centro), R radio en px de salida."""
    W, H = size
    S = ss
    img = Image.new("RGBA", (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    l0, p0 = math.radians(lon0), math.radians(lat0)
    cx, cyy, RR = W * S / 2, cy * S, R * S
    # océano
    if RR < 4 * max(W, H) * S:
        d.ellipse((cx - RR, cyy - RR, cx + RR, cyy + RR), fill=OCEAN + (255,))
    else:
        d.rectangle((0, 0, W * S, H * S), fill=OCEAN + (255,))
    # retícula
    for lat in range(-60, 90, 30):
        lo = np.radians(np.linspace(-180, 180, 181)); la = np.full_like(lo, math.radians(lat))
        x, y, c = project(lo, la, l0, p0, RR, cx, cyy)
        pts = [(a, b) for a, b, v in zip(x, y, c) if v > 0]
        if len(pts) > 1: d.line(pts, fill=(28, 44, 84, 255), width=S)
    for lon in range(-180, 180, 30):
        la = np.radians(np.linspace(-90, 90, 91)); lo = np.full_like(la, math.radians(lon))
        x, y, c = project(lo, la, l0, p0, RR, cx, cyy)
        pts = [(a, b) for a, b, v in zip(x, y, c) if v > 0]
        if len(pts) > 1: d.line(pts, fill=(28, 44, 84, 255), width=S)
    hl = set(hilite)
    later = []
    for ci, r in _ALL:
        x, y, c = project(r[:, 0], r[:, 1], l0, p0, RR, cx, cyy)
        if c.max() < 0: continue
        if x.max() < 0 or x.min() > W * S or y.max() < 0 or y.min() > H * S: continue
        pts = list(zip(x.tolist(), y.tolist()))
        if len(pts) < 3: continue
        if COUNTRIES[ci][0] in hl:
            later.append(pts); fill = LAND
        else:
            fill = LAND
        d.polygon(pts, fill=fill + (255,), outline=EDGE + (255,))
    if later and hl_k > 0:
        col = tuple(int(LAND[i] + (HILITE[i] - LAND[i]) * hl_k) for i in range(3))
        for pts in later:
            d.polygon(pts, fill=col + (255,), outline=HEDGE + (255,))
            d.line(pts + [pts[0]], fill=HEDGE + (255,), width=2 * S)
    img = img.resize((W, H), Image.LANCZOS)
    if glow and R < 2 * W:
        g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(g).ellipse((W / 2 - R - 18, cy - R - 18, W / 2 + R + 18, cy + R + 18), fill=(60, 110, 220, 90))
        g = g.filter(ImageFilter.GaussianBlur(30))
        g.alpha_composite(img); img = g
    # chinchetas
    d = ImageDraw.Draw(img)
    for (plon, plat, label) in pins:
        x, y, c = project(np.array([math.radians(plon)]), np.array([math.radians(plat)]), l0, p0, R, W / 2, cy)
        if c[0] <= 0.05: continue
        draw_pin(d, float(x[0]), float(y[0]), pin_k, label)
    return img


def draw_pin(d, x, y, k, label, font=None):
    if k <= 0: return
    from render import font as F
    drop = (1 - min(1, k / 0.6)) * 220  # cae desde arriba
    yy = y - drop
    a = min(1.0, k / 0.3)
    # onda en el suelo
    if 0.6 < k < 0.97:
        rr = 10 + 60 * ((k - 0.6) / 0.4)
        al = int(200 * (1 - (k - 0.6) / 0.4))
        if al > 25:
            d.ellipse((x - rr, y - rr * 0.45, x + rr, y + rr * 0.45), outline=(255, 90, 100, al), width=4)
    pass  # sin sombra: en capas RGBA dejaba un hueco negro
    # chincheta (gota)
    r = 26
    d.polygon([(x, yy), (x - r * 0.75, yy - r * 1.5), (x + r * 0.75, yy - r * 1.5)], fill=(235, 45, 58, int(255 * a)))
    d.ellipse((x - r, yy - r * 2.6, x + r, yy - r * 0.6), fill=(235, 45, 58, int(255 * a)), outline=(255, 255, 255, int(255 * a)), width=3)
    d.ellipse((x - 9, yy - r * 1.6 - 9, x + 9, yy - r * 1.6 + 9), fill=(255, 255, 255, int(255 * a)))
    if label and k > 0.5:
        f = F("Inter-ExtraBold.otf", 38)
        tw = d.textlength(label, font=f)
        bx, by = x - tw / 2 - 18, yy - r * 2.6 - 70
        d.rounded_rectangle((bx, by, bx + tw + 36, by + 56), 12, fill=(255, 255, 255, 240))
        d.text((x, by + 28), label, font=f, fill=(12, 18, 36), anchor="mm")


def lerp_lon(a, b, t):
    dlt = ((b - a + 540) % 360) - 180
    return a + dlt * t
