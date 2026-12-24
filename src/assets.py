import base64, io, random
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image
from logo import draw
from glyphs import G, bitmap

U = 100

def font():
    chars = list(G) + [chr(c) for c in range(0xC0, 0x180)]
    order, cmap, glyf, met = ['.notdef', 'space'], {32: 'space', 160: 'space'}, {}, {}
    empty = TTGlyphPen(None).glyph()
    glyf['.notdef'] = glyf['space'] = empty
    met['.notdef'] = met['space'] = (3 * U, 0)
    for ch in dict.fromkeys(chars):
        b = bitmap(ch)
        if not b:
            continue
        pts, w = b
        name = 'u%04X' % ord(ch)
        pen = TTGlyphPen(None)
        for y in sorted({p[1] for p in pts}):
            xs = sorted(x for x, yy in pts if yy == y)
            runs = []
            for x in xs:
                if runs and runs[-1][1] == x:
                    runs[-1][1] = x + 1
                else:
                    runs.append([x, x + 1])
            for a, z in runs:
                t, l = (7 - y) * U, (6 - y) * U
                pen.moveTo((a * U, l)); pen.lineTo((a * U, t)); pen.lineTo((z * U, t)); pen.lineTo((z * U, l)); pen.closePath()
        order.append(name); cmap[ord(ch)] = name; glyf[name] = pen.glyph(); met[name] = ((w + 1) * U, min(x for x, _ in pts) * U)
    fb = FontBuilder(10 * U, isTTF=True)
    fb.setupGlyphOrder(order); fb.setupCharacterMap(cmap); fb.setupGlyf(glyf); fb.setupHorizontalMetrics(met)
    fb.setupHorizontalHeader(ascent=900, descent=-200)
    fb.setupNameTable({'familyName': 'Crumb', 'styleName': 'Regular'})
    fb.setupOS2(sTypoAscender=900, sTypoDescender=-200, sTypoLineGap=0, usWinAscent=1100, usWinDescent=300, sxHeight=500, sCapHeight=700)
    fb.setupPost()
    fb.updateHead(created=3500000000, modified=3500000000)
    fb.font.recalcTimestamp = False
    fb.font.flavor = 'woff2'
    out = io.BytesIO(); fb.save(out)
    return out.getvalue(), len(order)

def hexa(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)

def edge(w, h, base, tones, seed):
    r = random.Random(seed)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); px = im.load()
    y = 0
    line = []
    d = 3
    while len(line) < h:
        d = max(1, min(6, d + r.choice([-2, -1, -1, 0, 1, 1, 2])))
        line += [d] * r.choice([1, 1, 2, 2, 3])
    line = line[:h]
    for y in range(h):
        for x in range(line[y]):
            px[x, y] = base
    for _ in range(int(h * .62)):
        x = w
        while x > w - 3:
            x = int(4 + r.expovariate(1 / 4.6))
        y = r.randrange(h)
        shape = r.choice([[(0, 0)], [(0, 0)], [(0, 0), (1, 0)], [(0, 0), (0, 1)], [(0, 0), (1, 0), (0, 1)], [(0, 0), (1, 0), (1, 1)], [(0, 0), (1, 0), (0, 1), (1, 1), (2, 1)]]) if x < 12 else [(0, 0)]
        t = r.choice(tones)
        for dx, dy in shape:
            px[min(w - 1, x + dx), (y + dy) % h] = t
    return im

def trail(w, tones, seed):
    r = random.Random(seed)
    im = Image.new('RGBA', (w, 3), (0, 0, 0, 0)); px = im.load(); x = 0
    while x < w - 2:
        n = r.choice([1, 1, 1, 2, 2, 3]); t = r.choice(tones)
        for i in range(n):
            px[min(w - 1, x + i), 1] = t
        if n > 1 and r.random() < .55:
            px[x + r.randrange(n), r.choice([0, 2])] = t
        x += n + r.choice([1, 1, 2, 2, 3])
    return im

def uri(im):
    o = io.BytesIO(); im.quantize(16).save(o, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(o.getvalue()).decode()

def build(frame, tones, line):
    f, n = font()
    e = edge(22, 150, hexa(frame), [hexa(c) for c in tones], 7)
    h = edge(14, 190, hexa(frame), [hexa(c) for c in tones], 11).transpose(Image.Transpose.ROTATE_270)
    return {'FONT': 'data:font/woff2;base64,' + base64.b64encode(f).decode(), 'EDGE': uri(e), 'EDGE_LOW': uri(h), 'LOGO': uri(draw()[0]), 'TRAIL': uri(trail(160, [hexa(c) for c in line], 3))}, n, len(f)
