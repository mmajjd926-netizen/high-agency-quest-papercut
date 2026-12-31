"""Cut-paper drawing kit: every piece gets a soft shadow, a light cut edge and a gentle gradient. Units: 100 per inch."""
import math, random, colorsys
R = random.Random(7)
defs, G = [], {}
def rgb(c): c = c.lstrip('#'); return [int(c[i:i+2], 16) for i in (0, 2, 4)]
def hx(v): return '#' + ''.join('%02x' % max(0, min(255, round(x))) for x in v)
def mix(a, b, t): return hx([x + (y - x) * t for x, y in zip(rgb(a), rgb(b))])
def lt(c, t=.2): return mix(c, '#fff6df', t)
def dk(c, t=.2): return mix(c, '#1b1440', t)
def grad(a, b, kind='v'):
    k = (a, b, kind)
    if k not in G:
        G[k] = f'g{len(G)}'
        v = {'v': 'x1="0" y1="0" x2="0" y2="1"', 'd': 'x1="0" y1="0" x2="1" y2="1"', 'h': 'x1="0" y1="0" x2="1" y2="0"'}.get(kind)
        tag = f'linearGradient id="{G[k]}" {v}' if v else f'radialGradient id="{G[k]}"'
        op = ('', ' stop-opacity="0"') if kind == 'glow' else ('', '')
        defs.append(f'<{tag}><stop offset="0" stop-color="{a}"{op[0]}/><stop offset="1" stop-color="{b}"{op[1]}/></{tag.split()[0]}>')
    return f'url(#{G[k]})'
SH = {1: (1, 1.6, 1.3, .30), 2: (2, 3, 2.6, .34), 3: (3, 5, 5, .38), 4: (4, 8, 9, .42), 5: (6, 13, 16, .45)}
def filters(): return ''.join(f'<filter id="s{k}" x="-35%" y="-35%" width="170%" height="180%"><feDropShadow dx="{a}" dy="{b}" stdDeviation="{s}" flood-color="#1b1440" flood-opacity="{o}"/></filter>' for k, (a, b, s, o) in SH.items())
n = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def fillof(c, g): return c if c.startswith('url') else grad(lt(c, .10), dk(c, .10)) if g else c
def P(d, c, sh=2, e=1.6, g=True):
    edge = '' if not e or c.startswith('url') else f'<path d="{d}" fill="{lt(c,.42)}" transform="translate({-e*.6:.2f},{-e:.2f})"/>'
    b = f'{edge}<path d="{d}" fill="{fillof(c, g)}"/>'
    return f'<g filter="url(#s{sh})">{b}</g>' if sh else b
def F(d, c, o=1): return f'<path d="{d}" fill="{c}"' + (f' opacity="{o}"' if o < 1 else '') + '/>'
def S(d, c, w, o=1): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' + (f' opacity="{o}"' if o < 1 else '') + '/>'
def L(d, c, w, sh=True):
    """a strip of paper following a line"""
    return (f'<g transform="translate(1.2,2.2)">{S(d, "#1b1440", w + 1.5, .16)}{S(d, "#1b1440", w, .16)}</g>' if sh else '') + f'<g transform="translate(-.6,-1)">{S(d, lt(c, .4), w)}</g>' + S(d, c, w)
def C(p, closed=True, k=6):
    """smooth curve through points"""
    m = len(p); q = (lambda i: p[i % m]) if closed else (lambda i: p[max(0, min(m - 1, i))])
    o = f'M{n(p[0][0])} {n(p[0][1])}'
    for i in range(m if closed else m - 1):
        a, b, c, d = q(i - 1), q(i), q(i + 1), q(i + 2)
        o += f'C{n(b[0]+(c[0]-a[0])/k)} {n(b[1]+(c[1]-a[1])/k)} {n(c[0]-(d[0]-b[0])/k)} {n(c[1]-(d[1]-b[1])/k)} {n(c[0])} {n(c[1])}'
    return o + ('Z' if closed else '')
def poly(p): return 'M' + 'L'.join(f'{n(x)} {n(y)}' for x, y in p) + 'Z'
def el(x, y, a, b=None): b = a if b is None else b; return f'M{n(x-a)} {n(y)}A{n(a)} {n(b)} 0 1 1 {n(x+a)} {n(y)}A{n(a)} {n(b)} 0 1 1 {n(x-a)} {n(y)}Z'
def rr(x, y, w, h, r): return f'M{n(x+r)} {n(y)}H{n(x+w-r)}Q{n(x+w)} {n(y)} {n(x+w)} {n(y+r)}V{n(y+h-r)}Q{n(x+w)} {n(y+h)} {n(x+w-r)} {n(y+h)}H{n(x+r)}Q{n(x)} {n(y+h)} {n(x)} {n(y+h-r)}V{n(y+r)}Q{n(x)} {n(y)} {n(x+r)} {n(y)}Z'
def wob(x, y, w, h, j=3, m=5):
    """hand-cut rectangle: slightly uneven sides"""
    p = []
    for i in range(m): p.append((x + w * i / m, y + R.uniform(-j, j)))
    for i in range(3): p.append((x + w + R.uniform(-j, j), y + h * i / 3))
    for i in range(m): p.append((x + w - w * i / m, y + h + R.uniform(-j, j)))
    for i in range(3): p.append((x + R.uniform(-j, j), y + h - h * i / 3))
    return poly(p)
def star(x, y, r, k=.45, m=5, a0=-90): return poly([(x + (r if i % 2 == 0 else r * k) * math.cos(math.radians(a0 + 180 * i / m)), y + (r if i % 2 == 0 else r * k) * math.sin(math.radians(a0 + 180 * i / m))) for i in range(2 * m)])
def T(s, x=0, y=0, k=1, r=0, flip=False, sh=0):
    t = f'translate({n(x)},{n(y)})' + (f' rotate({r:.1f})' if r else '') + (f' scale({-k if flip else k:.3f},{k:.3f})' if k != 1 or flip else '')
    return f'<g transform="{t}">' + (f'<g filter="url(#s{sh})">{s}</g>' if sh else s) + '</g>'
def text(s, x, y, size, fill, font='Grandstander900', anchor='middle', stroke=None, sw=0, extra=''):
    s = s.replace('&', '&amp;')
    a = f'x="{n(x)}" y="{n(y)}" font-family="{font}" font-size="{size}" text-anchor="{anchor}" {extra}'
    return (f'<text {a} fill="{stroke}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round">{s}</text>' if stroke else '') + f'<text {a} fill="{fill}">{s}</text>'
def glow(x, y, r, c, o=.8): return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" fill="{grad(c, c, "glow")}" opacity="{o}"/>'
# ---------- nature ----------
def sprig(h=90, c='#3f8f5f', m=6, lean=0, w=13):
    """a papercut stem with paired leaves, growing up from 0,0"""
    o = L(f'M0 0Q{lean*.2} {-h*.5} {lean} {-h}', dk(c, .15), 2.6)
    for i in range(m):
        t = (i + 1) / (m + .4); x = 2*(1-t)*t*lean*.2 + t*t*lean; y = -h * t; l = w * (1.25 - .75 * t)
        for sgn in (-1, 1):
            o += P(f'M{n(x)} {n(y)}Q{n(x+sgn*l*.5)} {n(y-l*1.05)} {n(x+sgn*l*1.7)} {n(y-l*.95)}Q{n(x+sgn*l*1.15)} {n(y+l*.05)} {n(x)} {n(y)}Z', mix(c, lt(c, .25), t), 1, .9)
    return o + P(f'M{lean} {-h+3}Q{lean-w*.45} {-h-w*.7} {lean} {-h-w*1.5}Q{lean+w*.45} {-h-w*.7} {lean} {-h+3}Z', lt(c, .25), 1, .9)
def cloud(w=200, c='#ffffff', layers=2):
    o = ''
    for l in range(layers):
        W = w * (1 - l * .3); b = [(-.36, .10), (-.20, .155), (.0, .20), (.19, .165), (.35, .105)]
        d = rr(-W*.5, -W*.16, W, W*.16, W*.08) + ''.join(el(W*x*R.uniform(.92, 1.08), -W*(.06 + r*.72), W*r) for x, r in b)
        o += T(P(d, mix(c, '#ffffff', l * .6), 3 if l == 0 else 2), W*.07*l, w*.012*l)
    return o
def pine(h=110, c='#2f7d5b', tiers=4):
    o = P(f'M-5 0L-4 {-h*.3}H4L5 0Z', '#7a4a32', 1)
    for i in range(tiers):
        y = -h * (.14 + .2 * i); w = h * (.33 - .055 * i); t = y - h * .34; p = f'M0 {n(t)}'
        p += f'Q{n(w*.35)} {n(y-h*.12)} {n(w)} {n(y)}'; k = 5
        for j in range(k): a = w - 2*w*j/k; b = w - 2*w*(j+1)/k; p += f'Q{n((a+b)/2)} {n(y+h*.055)} {n(b)} {n(y)}'
        o += P(p + f'Q{n(-w*.35)} {n(y-h*.12)} 0 {n(t)}Z', mix(c, lt(c, .3), i / tiers), 2, 1.2)
    return o
def tree(h=120, c='#5fae57', fruit=None):
    o = P(f'M-9 0Q-5 {-h*.25} -5 {-h*.5}L5 {-h*.5}Q5 {-h*.25} 10 0Z', '#8a5636', 1) + L(f'M0 {-h*.36}L{n(-h*.14)} {-h*.52}M0 {-h*.42}L{n(h*.13)} {-h*.56}', '#8a5636', 4)
    for i, (x, y, r) in enumerate(((0, -.62, .30), (-.17, -.56, .20), (.18, -.58, .21), (0, -.74, .22))):
        m = 11; o += P(C([(h*x + h*r*(1 + .13*(j % 2)) * math.cos(2*math.pi*j/m), h*y + h*r*(1 + .13*(j % 2)) * math.sin(2*math.pi*j/m)) for j in range(m)]), mix(c, lt(c, .35), i / 4), 2, 1.3)
    for _ in range(14): a = R.uniform(0, 6.28); q = R.uniform(.05, .26) * h; x, y = q*math.cos(a), -h*.65 + q*.85*math.sin(a); o += F(f'M{n(x)} {n(y)}q4 -7 9 -4q-3 7 -9 4Z', lt(c, .5), .75)
    if fruit:
        for _ in range(7): a = R.uniform(0, 6.28); q = R.uniform(.08, .28) * h; o += P(el(q*math.cos(a), -h*.64 + q*.85*math.sin(a), h*.032), fruit, 1, .8)
    return o
def bush(w=70, c='#4d9a58', fl=None):
    p = [(-w/2, 0)] + [(-w/2 + w*(i+.5)/5, -w*(.25 + .2*math.sin(math.pi*(i+.5)/5)) * R.uniform(.85, 1.15)) for i in range(5)] + [(w/2, 0)]
    o = P(C(p, False) + 'Z', c, 2) + T(P(C(p, False) + 'Z', lt(c, .15), 1), w*.05, 0, .68)
    if fl:
        for _ in range(6): x = R.uniform(-.36, .36)*w; o += P(star(x, -R.uniform(.06, .32)*w, w*.06, .55), fl, 1, .7)
    return o
def grass(c='#4d9a58', h=22):
    return ''.join(P(f'M{x-3} 0Q{x+l*.3} {-h*k*.6:.1f} {x+l} {-h*k:.1f}Q{x+l*.5+3} {-h*k*.5:.1f} {x+4} 0Z', mix(c, lt(c, .3), k - .5), 1, .6) for x, l, k in ((-8, -7, .7), (-3, -2, 1), (3, 5, .85), (8, 10, .6)))
def flower(c='#ffffff', r=9, stem=20, mid='#ffc93c', k=6):
    o = L(f'M0 0Q3 {-stem*.5} 0 {-stem}', '#3f8f4f', 2.2) + P(f'M1 {-stem*.35}q9 -9 14 -3q-7 6 -14 3Z', '#58ab5e', 0) if stem else ''
    o += '<g filter="url(#s1)">' + ''.join(F(el(r*.72*math.cos(6.283*i/k), -stem + r*.72*math.sin(6.283*i/k), r*.5), mix(c, '#d9c8f0', .12*(i % 2))) for i in range(k)) + '</g>'
    return o + P(el(0, -stem, r*.36), mid, 1, .6)
def mush(h=34, c='#e8504f'):
    o = P(f'M{-h*.16} 0Q{-h*.1} {-h*.4} {-h*.13} {-h*.6}H{h*.13}Q{h*.1} {-h*.4} {h*.18} 0Z', '#f6e7cf', 1) + P(f'M{-h*.48} {-h*.5}Q{-h*.42} {-h*1.05} 0 {-h*1.05}Q{h*.42} {-h*1.05} {h*.48} {-h*.5}Q0 {-h*.36} {-h*.48} {-h*.5}Z', c, 1)
    return o + ''.join(F(el(h*x, -h*y, h*r), '#fff3e0') for x, y, r in ((-.2, .72, .08), (.08, .88, .07), (.24, .65, .06)))
def rock(w=50, c='#8f95ad'): h = w*.6; return P(poly([(-w/2, 0), (-w*.42, -h*.55), (-w*.12, -h), (w*.22, -h*.85), (w*.45, -h*.4), (w/2, 0)]), c, 2) + F(poly([(-w*.12, -h), (w*.22, -h*.85), (w*.05, -h*.4), (-w*.2, -h*.5)]), lt(c, .3), .8)
def reed(h=120, c='#3b7d6b', lean=8, tail=True):
    o = L(f'M0 0Q{lean*.2} {-h*.5} {lean} {-h}', c, 3.2) + P(f'M0 0Q{-14} {-h*.35} {-26} {-h*.62}Q{-6} {-h*.4} 5 0Z', lt(c, .12), 1, .8)
    return o + (L(f'M{lean*.93} {-h*.93}L{lean*1.02} {-h*1.12}', '#8a5636', 9) if tail else '')
