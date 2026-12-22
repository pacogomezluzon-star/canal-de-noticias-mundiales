"""Gráfico propio vertical 1080x1920 para noticias sin foto (contenido entre y=600 y y=1100).
Uso: python3 grafico.py <id> "<TÍTULO>" "<línea 2>" "<línea 3>" [color r,g,b]"""
import sys, json
from PIL import Image, ImageDraw
sys.path.insert(0, '.')
from render import font
pid, t1, t2, t3 = sys.argv[1:5]
col = tuple(int(x) for x in (sys.argv[5] if len(sys.argv) > 5 else "235,60,60").split(","))
W, H = 1080, 1920
im = Image.new('RGB', (W, H), (10, 14, 30)); d = ImageDraw.Draw(im)
for i in range(0, W, 60): d.line((i, 0, i, H), fill=(16, 22, 44))
for j in range(0, H, 60): d.line((0, j, W, j), fill=(16, 22, 44))
top, bot = 700, 1060
d.rounded_rectangle((60, top, W - 60, bot), 30, fill=(4, 6, 14), outline=col, width=6)
d.rounded_rectangle((60, top, W - 60, top + 70), 30, fill=col)
d.rectangle((60, top + 40, W - 60, top + 70), fill=col)
d.text((W / 2, top + 37), "ILUSTRACIÓN", font=font("Inter-Bold.otf", 30), fill=(255, 255, 255), anchor="mm")
f1 = font("Inter-ExtraBold.otf", 110)
while d.textlength(t1, font=f1) > W - 180: f1 = font("Inter-ExtraBold.otf", f1.size - 6)
d.text((W / 2, top + 160), t1, font=f1, fill=col, anchor="mm")
d.text((W / 2, top + 255), t2, font=font("Inter-ExtraBold.otf", 58), fill=(255, 255, 255), anchor="mm")
d.text((W / 2, top + 320), t3, font=font("Inter-Bold.otf", 40), fill=(190, 198, 215), anchor="mm")
im.save(f'fotos/{pid}.jpg', quality=92)
c = json.load(open('fotos/creditos.json')); c[pid] = {"title": "Gráfico propio", "lic": "Gráfico propio", "author": "Minuto Mundi"}
json.dump(c, open('fotos/creditos.json', 'w'), ensure_ascii=False, indent=1)
