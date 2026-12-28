#!/usr/bin/env python3
# アプリのアイコン：紺の角丸に白い「ERP」と、3つの点を結ぶ流れ（伝票のつながり）。SAP のロゴには似せない
import sys, os
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
N = 1024
FONT = '/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf'
NAVY, LINE, DOT, WHITE = '#14263d', '#9fd8cf', '#3fb6a8', '#ffffff'
def draw(maskable):
    im = Image.new('RGBA', (N, N), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if maskable:
        d.rectangle([0, 0, N, N], fill=NAVY); s = 0.66   # 円く切られても中身が残るように小さめ
    else:
        d.rounded_rectangle([0, 0, N - 1, N - 1], radius=220, fill=NAVY); s = 0.84
    c = N / 2
    # 文字「ERP」：幅が s*N*0.86 になる大きさ
    W = N * s * 0.86
    fs = 100
    while True:
        f = ImageFont.truetype(FONT, fs)
        x0, y0, x1, y1 = d.textbbox((0, 0), 'ERP', font=f)
        if x1 - x0 >= W: break
        fs += 4
    tw, th = x1 - x0, y1 - y0
    ty = c - N * s * 0.40
    d.text((c - tw / 2 - x0, ty - y0), 'ERP', font=f, fill=WHITE)
    # 流れ：3つの点を線でつなぐ（左から右へ）
    yl = ty + th + N * s * 0.20
    xs = [c - W * 0.40, c, c + W * 0.40]
    r = N * s * 0.075
    d.line([(xs[0], yl), (xs[2], yl)], fill=LINE, width=int(N * s * 0.05))
    for x, col in zip(xs, [WHITE, WHITE, DOT]):
        d.ellipse([x - r, yl - r, x + r, yl + r], fill=col)
    return im
for name, m, size in [('icon-512.png', False, 512), ('icon-192.png', False, 192), ('maskable-512.png', True, 512)]:
    draw(m).resize((size, size), Image.LANCZOS).save(os.path.join(OUT, name))
print('ok')
