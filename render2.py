#!/usr/bin/env python3
"""Minuto Mundo v2 — boletín con fotos reales a pantalla completa.

Uso: python3 render2.py guion.json voz.mp3 salida.mp4 palabras.json
Cada segmento puede llevar "fotos": ["n1a", ...] (ficheros en ../fotos/<id>.jpg,
créditos en ../fotos/creditos.json).
"""
import json, os, sys, subprocess
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R
from render import W, H, FPS, ease, wrap, font, RED, WHITE, GREY, YEL

FOTOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fotos")
F_HEAD = font("InterDisplay-Bold.otf", 78)
F_DATO = font("Inter-ExtraBold.otf", 120)
F_DTXT = font("Inter-Bold.otf", 34)
F_CRED = font("Inter-Medium.otf", 22)
CRED = json.load(open(os.path.join(FOTOS, "creditos.json")))
SCALE = 1.12  # margen para el zoom


def prep(pid):
    """Imagen 9:16 un poco más grande que la pantalla, lista para Ken Burns."""
    im = Image.open(os.path.join(FOTOS, pid + ".jpg")).convert("RGB")
    TW, TH = int(W * SCALE), int(H * SCALE)
    ar = im.width / im.height
    if ar <= 0.8:  # vertical o casi: a sangre
        s = max(TW / im.width, TH / im.height)
        im2 = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
        top = int((im2.height - TH) * 0.25)  # sesgo hacia arriba (caras)
        return im2.crop(((im2.width - TW) // 2, top, (im2.width - TW) // 2 + TW, top + TH))
    # horizontal: fondo desenfocado + foto grande en el centro
    s = max(TW / im.width, TH / im.height)
    bg = im.resize((int(im.width * s) + 1, int(im.height * s) + 1)).crop((0, 0, TW, TH))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(40))).enhance(0.55)
    bh = int(TH * 0.62)
    fg = im.resize((int(im.width * bh / im.height), bh), Image.LANCZOS)
    if fg.width > TW * 1.35:
        x = (fg.width - int(TW * 1.35)) // 2
        fg = fg.crop((x, 0, x + int(TW * 1.35), bh))
    bg.paste(fg, ((TW - fg.width) // 2, int(TH * 0.30)))
    return bg


def shade():
    """Degradados oscuros arriba (titular) y abajo (subtítulos)."""
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    for y in range(H):
        a = 0
        if y < 900: a = int(235 * (1 - y / 900) ** 1.2)
        if y > 1250: a = max(a, int(225 * ((y - 1250) / (H - 1250)) ** 1.1))
        d.line((0, y, W, y), fill=a)
    return m


def ken(img, k, seed):
    """Zoom lento hacia dentro con ligero desplazamiento lateral."""
    TW, TH = img.size
    z = 1.0 + 0.10 * k
    cw, ch = int(TW / z), int(TH / z)
    side = 0.5 + (0.3 if seed % 2 else -0.3) * k
    dx = (TW - cw) * side
    dy = (TH - ch) * 0.4
    return img.crop((int(dx), int(dy), int(dx) + cw, int(dy) + ch)).resize((W, H), Image.BILINEAR)


def credit_text(pid):
    c = CRED.get(pid, {})
    if c.get("lic") == "Gráfico propio":
        return "Gráfico: Minuto Mundi"
    au = (c.get("author") or "").replace("\n", " ").strip()
    src = "Flickr" if c.get("source") == "flickr" else "Wikimedia Commons"
    parts = [x for x in (au[:40], c.get('lic', ''), src) if x]
    return "Foto: " + " · ".join(parts)


def draw_news(img, seg, lt, sd, dato_lt=None):
    d = ImageDraw.Draw(img)
    k = ease(lt / 0.45)
    x = 60 - int((1 - k) * 300)
    tag = f"{seg['n']}/5 · " + seg["tag"].upper()
    tw = d.textlength(tag, font=R.F_TAG)
    d.rounded_rectangle((x, 230, x + tw + 44, 290), 10, fill=RED)
    d.text((x + 22, 260), tag, font=R.F_TAG, fill=WHITE, anchor="lm")
    y = 320
    for i, ln in enumerate(wrap(d, seg["titular"], F_HEAD, W - 120)):
        ki = ease((lt - 0.15 - i * 0.12) / 0.5)
        if ki > 0:
            dx = int((1 - ki) * 60)
            d.text((60 + dx + 3, y + 3), ln, font=F_HEAD, fill=(0, 0, 0))
            d.text((60 + dx, y), ln, font=F_HEAD, fill=WHITE)
        y += 94
    if seg.get("dato"):
        kd = ease(((lt - 1.0) if dato_lt is None else dato_lt) / 0.4)
        if kd > 0:
            yb = 1130 + int((1 - kd) * 40)
            lines = wrap(d, seg.get("dato_txt", ""), F_DTXT, W - 200)[:2]
            dw = max([d.textlength(seg["dato"], font=F_DATO)] + [d.textlength(l, font=F_DTXT) for l in lines])
            hgt = 150 + 44 * len(lines)
            d.rounded_rectangle((60, yb, 60 + dw + 80, yb + hgt), 26, fill=(8, 12, 26))
            d.rounded_rectangle((60, yb, 72, yb + hgt), 6, fill=YEL)
            d.text((100, yb + 18), seg["dato"], font=F_DATO, fill=YEL)
            for j, ln in enumerate(lines):
                d.text((100, yb + 150 + j * 44 - 8), ln, font=F_DTXT, fill=WHITE)
            d.text((64, yb + hgt + 18), "Fuentes: " + seg.get("fuente", ""), font=R.F_SMALL, fill=(235, 238, 245), stroke_width=3, stroke_fill=(0, 0, 0))


def draw_intro(img, seg, lt, sd):
    d = ImageDraw.Draw(img)
    k = ease(lt / 0.5)
    y = 360 + int((1 - k) * 60)
    big = font("InterDisplay-Bold.otf", 120)
    if seg.get("gancho"):  # arranque con el titular más fuerte (desde el 15/11)
        gf = font("InterDisplay-Bold.otf", 96)
        yy = y
        for ln in wrap(d, seg["gancho"].upper(), gf, W - 120):
            d.text((60, yy), ln, font=gf, fill=WHITE, stroke_width=4, stroke_fill=(0, 0, 0)); yy += 110
        if lt > 0.4:
            d.text((60, yy + 20), "Y 4 NOTICIAS MÁS", font=font("InterDisplay-Bold.otf", 70), fill=RED, stroke_width=3, stroke_fill=(0, 0, 0))
        return
    for txt, yy, col in (("LAS 5 NOTICIAS", y, WHITE), ("DE HOY", y + 135, RED)):
        d.text((60, yy), txt, font=big, fill=col, stroke_width=4, stroke_fill=(0, 0, 0))
    if lt > 0.5:
        d.text((64, y + 300), seg.get("sub", ""), font=R.F_TAG, fill=WHITE, stroke_width=3, stroke_fill=(0, 0, 0))


def main(guion, audio, out, wordsfile):
    g = json.load(open(guion))
    segs = g["segmentos"]
    sil, dur = R.detect_silences(audio)
    words = R.align_words(segs, wordsfile, dur)
    segs[-1]["t1"] = dur + 1.5
    dur += 1.5
    news = [s for s in segs if s["tipo"] == "noticia"]
    cache = {}
    for s in segs:
        for p in s.get("fotos", []):
            if p not in cache: cache[p] = prep(p)
    mask = shade()
    black = Image.new("RGB", (W, H), (0, 0, 0))
    plain = R.make_bg()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", audio, "-af", "apad", "-t", f"{dur:.2f}",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
                           "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(int(dur * FPS)):
        t = f / FPS
        seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
        lt, sd = t - seg["t0"], seg["t1"] - seg["t0"]
        fotos = seg.get("fotos", [])
        if fotos:
            per = sd / len(fotos)
            i = min(len(fotos) - 1, int(lt / per))
            kk = (lt - i * per) / per
            img = ken(cache[fotos[i]], kk, i + seg.get("n", 0))
            if i + 1 < len(fotos) and lt > (i + 1) * per - 0.2:  # fundido corto al cambiar
                a = (lt - ((i + 1) * per - 0.2)) / 0.2
                img = Image.blend(img, ken(cache[fotos[i + 1]], 0, i + 1 + seg.get("n", 0)), min(1, a))
                if a > 0.5: i += 1
            if lt < 0.12 and seg["tipo"] == "noticia":  # flash de corte entre noticias
                img = Image.blend(img, Image.new("RGB", (W, H), WHITE), 0.6 * (1 - lt / 0.12))
            img = Image.composite(black, img, mask)
            cred = credit_text(fotos[min(i, len(fotos) - 1)])
        else:
            img = plain.copy(); cred = ""
        d = ImageDraw.Draw(img)
        idx = news.index(seg) if seg in news else 0
        R.header(d, g["fecha"], lt / sd if seg in news else 0, idx, len(news) if seg["tipo"] != "outro" else 0)
        if seg["tipo"] == "noticia": draw_news(img, seg, lt, sd)
        elif seg["tipo"] == "intro": draw_intro(img, seg, lt, sd)
        else: R.render_outro(img, seg, lt, sd)
        if seg["tipo"] != "outro":
            R.draw_sub(img, words, t)
        if cred:
            d.text((W - 40, 1880), cred, font=F_CRED, fill=(200, 205, 215), anchor="rm")
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait()


if __name__ == "__main__":
    main(*sys.argv[1:5])
