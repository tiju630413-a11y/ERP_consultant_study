#!/usr/bin/env python3
# アプリのアイコン：紺の角丸に、3つの点を結ぶ流れ（伝票のつながり）
import sys, os
from PIL import Image, ImageDraw
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
N = 1024
def draw(maskable):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if maskable:
        d.rectangle([0, 0, N, N], fill='#14263d'); s = 0.62
    else:
        d.rounded_rectangle([0, 0, N - 1, N - 1], radius=220, fill='#14263d'); s = 0.78
    c = N / 2
    P = lambda x, y: (c + (x - 0.5) * N * s, c + (y - 0.5) * N * s)
    a, b, e = P(0.2, 0.22), P(0.2, 0.78), P(0.82, 0.5)
    w = int(N * s * 0.075)
    for p, q in [(a, b), (a, e), (b, e)]:
        d.line([p, q], fill='#9fd8cf', width=w)
    r = N * s * 0.12
    for p, col in [(a, '#ffffff'), (b, '#ffffff'), (e, '#3fb6a8')]:
        d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)
    return im
for name, m, size in [('icon-512.png', False, 512), ('icon-192.png', False, 192), ('maskable-512.png', True, 512)]:
    draw(m).resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name))
print('ok')
