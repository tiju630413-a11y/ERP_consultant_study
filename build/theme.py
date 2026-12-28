# ライトとダーク（第36段）
# ライトの CSS の色を、すべて CSS の変数（--tN）に置きかえる。ダークでは、その変数の値だけを変える。
# ダークの色は「明るさを反転し、色相と彩度はなるべく残す」変換で作る。文字と背景のコントラスト比が、ライトのときとほぼ同じになる
# 画面の部品が JS の中で持つ色（図の塗り・線・style の色）は、DKM の対応表で、描いたあとに置きかえる
import re, colorsys, json

DARK_WHITE = '#18202a'      # ライトの #fff（カードの白）の行き先
DARK_BG = '#0e141b'         # ページの地
DARK_TOP = '#0b1118'        # 上の帯（ライトでも濃い色）

def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
def lum(rgb):
    r, g, b = rgb
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)
def parse(s):
    s = s.strip().lower()
    m = re.fullmatch(r'#([0-9a-f]{3}|[0-9a-f]{6})', s)
    if m:
        h = m.group(1)
        if len(h) == 3: h = ''.join(ch * 2 for ch in h)
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)), None
    m = re.fullmatch(r'rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)', s)
    if m:
        return (int(float(m.group(1))), int(float(m.group(2))), int(float(m.group(3)))), (m.group(4) if m.group(4) is not None else None)
    return None, None
def hexs(rgb): return '#%02x%02x%02x' % tuple(max(0, min(255, round(v))) for v in rgb)

_YW = lum(parse(DARK_WHITE)[0]); _C = 1.05 * (_YW + 0.05)
def map_rgb(rgb):
    Y = lum(rgb)
    Yt = min(1.0, _C / (Y + 0.05) - 0.05)
    h, l, s = colorsys.rgb_to_hls(*(v / 255 for v in rgb))
    if l > 0.8 and s < 0.25:       # 白やうすい灰色・生成り色の面は、青みの灰色（ダークの地の色味）にそろえる
        h, _, s = colorsys.rgb_to_hls(*(v / 255 for v in parse(DARK_WHITE)[0]))
    elif Yt < 0.06: s *= 0.7       # 暗くなる色の面は彩度を少し落とす（目が疲れにくい）
    lo, hi = 0.0, 1.0
    for _ in range(40):
        mid = (lo + hi) / 2
        y = lum(tuple(v * 255 for v in colorsys.hls_to_rgb(h, mid, s)))
        if y < Yt: lo = mid
        else: hi = mid
    return tuple(v * 255 for v in colorsys.hls_to_rgb(h, (lo + hi) / 2, s))
def map_color(s):
    rgb, a = parse(s)
    if rgb is None: return s
    if a is not None:
        if rgb == (0, 0, 0): return s              # 影はそのまま
        m = map_rgb(rgb); return 'rgba(%d,%d,%d,%s)' % (*(round(v) for v in m), a)
    return hexs(map_rgb(rgb))

COLRE = re.compile(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|rgba?\([^)]*\)')
SKIP = ('#top', '.sw', '.hs')       # 上の帯の中は、もとから濃い地に白い文字なので、色を変えない

def _blocks(css, off=0):
    """(selector, body の始まり, 終わり) を、@media の中もふくめて順に返す"""
    i, n = 0, len(css)
    while i < n:
        j = css.find('{', i)
        if j < 0: break
        sel = css[i:j].strip()
        if sel.startswith('@'):
            depth, k = 1, j + 1
            while depth and k < n:
                if css[k] == '{': depth += 1
                elif css[k] == '}': depth -= 1
                k += 1
            if sel.startswith('@media') or sel.startswith('@supports'):
                yield from _blocks(css[j + 1:k - 1], off + j + 1)
            i = k
        else:
            k = css.find('}', j)
            yield (sel, off + j + 1, off + k); i = k + 1

def apply(tpl):
    a, b = tpl.find('<style>') + 7, tpl.find('</style>')
    css = tpl[a:b]
    tok = {}                       # もとの色の書き方 → 変数の名前
    def var_for(c):
        key = c.replace(' ', '').lower()
        if key not in tok: tok[key] = '--t%d' % len(tok)
        return 'var(%s)' % tok[key]
    def sub(m):
        c = m.group(0); rgb, al = parse(c)
        if rgb is None or (al is not None and rgb == (0, 0, 0)): return c
        return var_for(c)
    pieces, last = [], 0
    for sel, s0, s1 in _blocks(css):
        if sel.startswith(':root'): continue
        parts = [p.strip() for p in sel.split(',') if p.strip()]
        if all(p.startswith(SKIP) for p in parts): continue
        pieces.append(css[last:s0]); pieces.append(COLRE.sub(sub, css[s0:s1])); last = s1
    pieces.append(css[last:])
    css2 = ''.join(pieces)
    light = ';'.join('%s:%s' % (v, k) for k, v in tok.items())
    dark = ';'.join('%s:%s' % (v, map_color(k)) for k, v in tok.items())
    root = re.search(r':root\{([^}]*)\}', css).group(1)
    rv = []
    for d in root.split(';'):
        if ':' not in d: continue
        p, v = d.split(':', 1); p = p.strip(); v = v.strip()
        if p == '--bg': rv.append('--bg:' + DARK_BG)
        elif COLRE.fullmatch(v): rv.append(p + ':' + map_color(v))
    extra = ('\n/* 色の変数（build の theme.py が作る）。ダークでは値だけが変わる */\n:root{' + light + '}\n'
             'html[data-theme="dark"]{color-scheme:dark;' + ';'.join(rv) + ';' + dark + '}\n'
             'html[data-theme="dark"] #top{background:' + DARK_TOP + '}\n')
    tpl = tpl[:a] + css2 + extra + tpl[b:]
    js = tpl[tpl.find('</style>'):]
    cols = sorted(set(m.group(0).lower() for m in re.finditer(r'#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b', js)))
    dkm = {c: map_color(c) for c in cols if parse(c)[0] is not None}
    assert tpl.count('__DKM__') == 1
    return tpl.replace('__DKM__', json.dumps(dkm, separators=(',', ':')))

if __name__ == '__main__':
    for c in ['#fff', '#f4f2ed', '#14263d', '#3d4f66', '#5b6a7b', '#dfe3e8', '#0f6e66', '#e3f1ef', '#1f4fb8', '#b3361f', '#e6e3dc', '#eef1f4']:
        print(c, '→', map_color(c))
