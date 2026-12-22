#!/usr/bin/env python3
"""Minuto Mundo — render de un boletín vertical 1080x1920.

Uso: python3 render.py guion.json voz.mp3 salida.mp4
guion.json: {"fecha": "...", "segmentos": [{"tipo": "intro"|"noticia"|"outro", ...}]}
Cada segmento lleva "texto" (lo que dice la voz, para subtítulos).
"""
import json, re, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
F = "/usr/share/fonts/opentype/inter/"
def font(name, size): return ImageFont.truetype(F + name, size)
F_LOGO = font("Inter-ExtraBold.otf", 46)
F_TAG = font("Inter-Bold.otf", 34)
F_HEAD = font("InterDisplay-Bold.otf", 84)
F_BIG = font("Inter-ExtraBold.otf", 150)
F_SMALL = font("Inter-Medium.otf", 32)
F_SUB = font("Inter-ExtraBold.otf", 64)
F_NUM = font("Inter-ExtraBold.otf", 260)

BG1, BG2 = (8, 14, 30), (16, 32, 66)
RED = (235, 45, 58)
WHITE = (245, 247, 252)
GREY = (150, 162, 190)
YEL = (255, 210, 60)


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if draw.textlength(test, font=fnt) <= maxw:
            cur = test
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines


# ---------- fondo ----------
def make_bg():
    img = Image.new("RGB", (W, H), BG1)
    px = img.load()
    for y in range(H):
        for x in range(0, W):
            pass
    g = Image.linear_gradient("L").resize((W, H))
    img = Image.composite(Image.new("RGB", (W, H), BG1), Image.new("RGB", (W, H), BG2), g)
    d = ImageDraw.Draw(img)
    # retícula de puntos tipo mapa
    for y in range(0, H, 36):
        for x in range(0, W, 36):
            d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(36, 56, 98))
    # meridianos curvos (globo)
    cx, cy, r = W // 2, 1000, 760
    for k in range(-4, 5):
        rx = abs(int(r * k / 4.5))
        d.ellipse((cx - rx, cy - r, cx + rx, cy + r), outline=(30, 52, 96), width=2)
    for k in range(-4, 5):
        yy = cy + int(r * k / 5)
        half = int(math.sqrt(max(0, r * r - (yy - cy) ** 2)))
        d.line((cx - half, yy, cx + half, yy), fill=(30, 52, 96), width=2)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(44, 72, 126), width=3)
    return img.filter(ImageFilter.GaussianBlur(1))


def header(d, fecha, progress, idx, total):
    # logo
    d.rounded_rectangle((60, 70, 112, 122), 12, fill=RED)
    d.text((86, 96), "M", font=F_TAG, fill=WHITE, anchor="mm")
    d.text((132, 96), "MINUTO MUNDI", font=F_LOGO, fill=WHITE, anchor="lm")
    d.text((W - 60, 96), fecha.upper(), font=F_TAG, fill=GREY, anchor="rm")
    # barra de progreso por noticias
    if total:
        gap, x0, x1, y = 12, 60, W - 60, 160
        seg = (x1 - x0 - gap * (total - 1)) / total
        for i in range(total):
            a = x0 + i * (seg + gap)
            d.rounded_rectangle((a, y, a + seg, y + 10), 5, fill=(50, 66, 104))
            fill = 1.0 if i < idx else (progress if i == idx else 0)
            if fill > 0:
                d.rounded_rectangle((a, y, a + seg * fill, y + 10), 5, fill=RED)


def draw_sub(img, words, t):
    """Subtítulo: bloques de ~3 palabras, la palabra actual en amarillo."""
    cur = None
    for i, (w, a, b) in enumerate(words):
        if a <= t < b + 0.25:
            cur = i
    if cur is None: return
    start, chunk = 0, []
    i = 0
    while i < len(words):
        j = i
        while j < len(words) and j - i < 3:
            j += 1
            if words[j - 1][0].endswith((".", ",", ":", ";", "?", "!")): break
        if i <= cur < j:
            start, chunk = i, words[i:j]; break
        i = j
    d = ImageDraw.Draw(img)
    texts = [w for w, _, _ in chunk]
    full = " ".join(x.strip(".,:;«»") for x in texts).upper()
    tw = d.textlength(full, font=F_SUB)
    x = (W - tw) / 2
    y = 1560
    pad = 26
    d.rounded_rectangle((x - pad, y - 50, x + tw + pad, y + 50), 22, fill=(0, 0, 0, 0) if False else (6, 10, 22))
    for j, (w, a, b) in enumerate(chunk):
        s = w.strip(".,:;«»").upper()
        col = YEL if start + j == cur else WHITE
        d.text((x, y), s, font=F_SUB, fill=col, anchor="lm")
        x += d.textlength(s + " ", font=F_SUB)


def render_intro(img, seg, lt, dur):
    d = ImageDraw.Draw(img)
    k = ease(lt / 0.6)
    y = 640 + int((1 - k) * 80)
    d.text((W // 2, y), "LAS 5 NOTICIAS", font=font("InterDisplay-Bold.otf", 110), fill=WHITE, anchor="mm")
    d.text((W // 2, y + 130), "DE HOY", font=font("InterDisplay-Bold.otf", 110), fill=RED, anchor="mm")
    k2 = ease((lt - 0.4) / 0.6)
    if k2 > 0:
        d.text((W // 2, y + 280), seg.get("sub", ""), font=F_TAG, fill=GREY, anchor="mm")


def render_news(img, seg, lt, dur):
    d = ImageDraw.Draw(img)
    # número grande de fondo
    d.text((W - 40, 330), str(seg["n"]), font=F_NUM, fill=(28, 44, 82), anchor="ra")
    # etiqueta
    k = ease(lt / 0.45)
    x = 60 - int((1 - k) * 300)
    tag = seg["tag"].upper()
    tw = d.textlength(tag, font=F_TAG)
    d.rounded_rectangle((x, 360, x + tw + 44, 420), 10, fill=RED)
    d.text((x + 22, 390), tag, font=F_TAG, fill=WHITE, anchor="lm")
    # titular
    lines = wrap(d, seg["titular"], F_HEAD, W - 140)
    y = 470
    for i, ln in enumerate(lines):
        ki = ease((lt - 0.15 - i * 0.12) / 0.5)
        if ki <= 0: continue
        dx = int((1 - ki) * 60)
        d.text((60 + dx, y), ln, font=F_HEAD, fill=WHITE)
        y += 100
    # dato clave
    if seg.get("dato"):
        kd = ease((lt - 0.9) / 0.5)
        if kd > 0:
            yb = y + 60
            d.rounded_rectangle((60, yb, W - 60, yb + 340), 28, fill=(14, 24, 50), outline=(60, 84, 140), width=3)
            col = tuple(int(c * kd + 14 * (1 - kd)) for c in YEL)
            d.text((110, yb + 40), seg["dato"], font=F_BIG, fill=col)
            for j, ln in enumerate(wrap(d, seg.get("dato_txt", ""), F_TAG, W - 220)[:2]):
                d.text((110, yb + 210 + j * 42), ln, font=F_TAG, fill=GREY)
            y = yb + 340
    # fuente
    d.text((60, 1400), "Fuentes: " + seg.get("fuente", ""), font=F_SMALL, fill=GREY)


def render_outro(img, seg, lt, dur):
    d = ImageDraw.Draw(img)
    k = ease(lt / 0.5)
    s = 1 + (1 - k) * 0.3
    d.rounded_rectangle((W // 2 - 90, 620, W // 2 + 90, 800), 36, fill=RED)
    d.text((W // 2, 712), "M", font=font("Inter-ExtraBold.otf", 130), fill=WHITE, anchor="mm")
    d.text((W // 2, 900), "MINUTO MUNDI", font=font("InterDisplay-Bold.otf", 96), fill=WHITE, anchor="mm")
    d.text((W // 2, 990), "Lo que pasa en el mundo, cada día", font=F_TAG, fill=GREY, anchor="mm")


def detect_silences(audio):
    out = subprocess.run(["ffmpeg", "-i", audio, "-af", "silencedetect=noise=-35dB:d=0.28", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    dur = float(re.search(r"Duration: (\d+):(\d+):([\d.]+)", out).groups()[2]) + \
        60 * int(re.search(r"Duration: (\d+):(\d+)", out).group(2))
    return list(zip(starts, ends)), dur


def align(segs, sil, dur):
    """Asigna tiempos a segmentos usando los silencios más largos como cortes."""
    n = len(segs)
    inner = [(s, e) for s, e in sil if 0.3 < s < dur - 0.3]
    cuts = sorted(sorted(inner, key=lambda p: p[1] - p[0], reverse=True)[:n - 1])
    bounds = [0.0] + [(s + e) / 2 for s, e in cuts] + [dur]
    for i, sg in enumerate(segs):
        sg["t0"], sg["t1"] = bounds[i], bounds[i + 1]
    # palabras: dentro de cada segmento, frases alineadas a silencios internos
    words = []
    for sg in segs:
        speech_sil = [(s, e) for s, e in inner if sg["t0"] + 0.2 < s < sg["t1"] - 0.2 and (s, e) not in cuts]
        # inicio/fin hablado real
        a0 = sg["t0"]
        for s, e in inner:
            if abs((s + e) / 2 - sg["t0"]) < 0.01 or (s <= sg["t0"] <= e):
                a0 = e
        a1 = sg["t1"]
        for s, e in inner:
            if s <= sg["t1"] <= e:
                a1 = s
        sentences = [x.strip() for x in re.split(r"(?<=[.,:;?!])\s+", sg["texto"]) if x.strip()]
        # elegir los silencios internos más largos como cortes de frase
        k = min(len(sentences) - 1, len(speech_sil))
        scuts = sorted(sorted(speech_sil, key=lambda p: p[1] - p[0], reverse=True)[:k])
        # agrupar frases en k+1 bloques proporcionalmente a longitud
        blocks = [[] for _ in range(k + 1)]
        if k == len(sentences) - 1:
            for i, s in enumerate(sentences): blocks[i].append(s)
        else:
            tot = sum(len(s) for s in sentences); acc = 0
            for s in sentences:
                bi = min(k, int(acc / tot * (k + 1))); blocks[bi].append(s); acc += len(s)
        edges = [a0] + [x for p in scuts for x in p] + [a1]
        for bi, bl in enumerate(blocks):
            b0, b1 = edges[2 * bi], edges[2 * bi + 1]
            ws = " ".join(bl).split()
            if not ws: continue
            tot = sum(len(w) + 2 for w in ws); acc = 0
            for w in ws:
                wa = b0 + (b1 - b0) * acc / tot
                acc += len(w) + 2
                wb = b0 + (b1 - b0) * acc / tot
                words.append((w.strip(".,:;"), wa, wb))
    return words


def norm(s):
    return re.sub(r"[^\wáéíóúñü]", "", s.lower())


def align_words(segs, wordsfile, dur):
    """Usa la transcripción (palabra, inicio, fin) y las palabras «marca» de cada segmento."""
    raw = json.load(open(wordsfile))
    raw = raw["words"] if isinstance(raw, dict) else raw
    words = [(w["text"].strip(), float(w["start"]), float(w["end"])) for w in raw
             if w.get("type", "word") == "word" and w["text"].strip()]
    i0 = 0
    starts = []
    for sg in segs:
        m = norm(sg["marca"])
        # los números de noticia van con punto («Dos.»): así no se confunden con «dos petroleros»
        need_dot = sg["tipo"] == "noticia"
        j = next(j for j in range(i0, len(words))
                 if norm(words[j][0]) == m and (not need_dot or words[j][0].rstrip().endswith(".")))
        starts.append(max(0.0, words[j][1] - 0.12)); i0 = j + 1
    starts[0] = 0.0
    for k, sg in enumerate(segs):
        sg["t0"] = starts[k]
        sg["t1"] = starts[k + 1] if k + 1 < len(segs) else dur
    return words


def main(guion, audio, out, wordsfile=None):
    g = json.load(open(guion))
    segs = g["segmentos"]
    sil, dur = detect_silences(audio)
    if wordsfile:
        words = align_words(segs, wordsfile, dur)
        segs[-1]["t1"] = dur + 1.5
        dur += 1.5  # cola para la cortinilla final
    else:
        words = align(segs, sil, dur)
    news = [s for s in segs if s["tipo"] == "noticia"]
    bg = make_bg()
    nframes = int(dur * FPS) + 1
    ff = subprocess.Popen(["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                           "-i", "-", "-i", audio, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-af", "apad", "-t", f"{dur:.2f}", "-c:a", "aac", "-b:a", "192k",
                           "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for f in range(nframes):
        t = f / FPS
        seg = next((s for s in segs if s["t0"] <= t < s["t1"]), segs[-1])
        # zoom lento del fondo
        z = 1.0 + 0.04 * ((t - seg["t0"]) / max(0.1, seg["t1"] - seg["t0"]))
        bw, bh = int(W * z), int(H * z)
        img = bg.resize((bw, bh)).crop(((bw - W) // 2, (bh - H) // 2, (bw - W) // 2 + W, (bh - H) // 2 + H))
        d = ImageDraw.Draw(img)
        lt, sd = t - seg["t0"], seg["t1"] - seg["t0"]
        idx = news.index(seg) if seg in news else (len(news) if seg["tipo"] == "outro" else 0)
        prog = lt / sd if seg in news else 0
        header(d, g["fecha"], prog, idx, len(news) if seg["tipo"] != "outro" else 0)
        {"intro": render_intro, "noticia": render_news, "outro": render_outro}[seg["tipo"]](img, seg, lt, sd)
        if seg["tipo"] != "outro":
            draw_sub(img, words, t)
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); ff.wait()
    json.dump([{k: v for k, v in s.items()} for s in segs], open(out + ".tiempos.json", "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main(*sys.argv[1:5])
