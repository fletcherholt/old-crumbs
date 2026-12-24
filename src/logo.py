import random
from PIL import Image
from glyphs import bitmap

L = {
'c': ['', '', '', '', '..######..', '.########.', '####..####', '###....###', '###.......', '###.......', '###.......', '###.......', '###....###', '####..####', '.########.', '..######..'],
'r': ['', '', '', '', '###.####', '########', '########', '####....', '###.....', '###.....', '###.....', '###.....', '###.....', '###.....', '###.....', '###.....'],
'u': ['', '', '', ''] + ['###....###'] * 9 + ['####..####', '.#########', '..####.###'],
'm': ['', '', '', '', '###.###..###..', '#############.', '##############', '####..###..###'] + ['###...##...###'] * 8,
'b': ['###.......'] * 4 + ['###.####..', '#########.', '####..####'] + ['###....###'] * 6 + ['####..####', '#########.', '###.####..'],
's': ['', '', '', '', '..######.', '.########', '###...###', '###......', '####.....', '.######..', '..######.', '.....####', '......###', '###...###', '########.', '.######..'],
}
W, H, TOP = 96, 23, 5
HI, MID, LOW, CRUST, RED = '#f6e2b8', '#e3bf86', '#c4935a', '#7d5632', '#d8231f'

def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)

def draw(seed=5):
    r = random.Random(seed)
    cells, x = set(), 0
    for ch in 'crumbs':
        rows = L[ch]
        for y, row in enumerate(rows):
            for i, c in enumerate(row):
                if c == '#':
                    cells.add((x + i, y + TOP))
        x += max(map(len, rows)) + 1
    end = x - 1
    kept = set()
    for px, py in cells:
        reach = (px - (end - 13)) * .75 - (py - TOP - 3) * 1.15
        if reach > 0 and r.random() < min(.92, reach * .13):
            continue
        kept.add((px, py))
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for px, py in kept:
        if py + 1 < H and (px, py + 1) not in kept:
            im.putpixel((px, py + 1), rgb(CRUST))
    for px, py in kept:
        t = py - TOP
        if t < 5:
            c = HI
        elif t < 7:
            c = HI if (px + py) % 2 else MID
        elif t < 11:
            c = MID
        elif t < 13:
            c = MID if (px + py) % 2 else LOW
        else:
            c = LOW
        im.putpixel((px, py), rgb(c))
    for _ in range(46):
        d = r.expovariate(1 / 8)
        cx, cy = int(end - 9 + d * 1.25), int(TOP + 5 - d * .42 + r.gauss(0, 2.2))
        n = 2 if d < 5 and r.random() < .5 else 1
        for dx in range(n):
            for dy in range(n if r.random() < .5 else 1):
                q = (cx + dx, cy + dy)
                if 0 <= q[0] < W and 0 <= q[1] < TOP + 7 and q not in kept:
                    im.putpixel(q, rgb(r.choice([HI, MID, MID, LOW, CRUST])))
    x = end + 2
    for ch in '.wtf':
        pts, w = bitmap(ch)
        for a, b in pts:
            if x + a < W:
                im.putpixel((x + a, b + TOP + 9), rgb(RED))
        x += w + 1
    return im, end, x
