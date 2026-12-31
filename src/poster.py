"""The High Agency Quest, cut-paper edition. 18x24 in = 1800x2400 units, plus 12.5 units (0.125 in) of bleed."""
import sys
from people import *
o = []; A = o.append
W, H, B = 1800, 2400, 12.5
# ---------- sky: rings of paper around the rising sun ----------
A(f'<rect x="-20" y="-20" width="1840" height="2440" fill="#27477f"/>')
cx, cy = 900, 700
rings = [(1010, '#2d5590'), (890, '#346aa3'), (775, '#3d86b4'), (665, '#56a7bf'), (560, '#86c6c1'), (460, '#bfdcb9'), (365, '#f6dfa0'), (275, '#fdc977'), (195, '#fbe0a2')]
for r, c in rings:
    p = []
    for i in range(48):
        a = 6.2832 * i / 48; q = r * (1 + .018 * math.sin(a * 9 + r) + .012 * math.sin(a * 5 + r * 2)); p.append((cx + q * math.cos(a) * 1.12, cy + q * math.sin(a)))
    A(P(C(p), c, 5, 2.2))
for i in range(24):   # rays
    a = 6.2832 * i / 24 + .06
    A(F(poly([(cx, cy), (cx + 1700*math.cos(a-.032), cy + 1500*math.sin(a-.032)), (cx + 1700*math.cos(a+.032), cy + 1500*math.sin(a+.032))]), '#fff2c4', .11))
A(glow(cx, cy - 60, 520, '#fff0b8', .75))
for _ in range(70):
    x, y = R.uniform(0, 1800), R.uniform(5, 420)
    if abs(x-900) > 330 + y*.6 or y < 34: A(F(star(x, y, R.uniform(2.5, 6), .3, 4), '#fff3cf', R.uniform(.5, .95)))
# ---------- far mountains ----------
def mount(pts, c, snow=True, sh=4):
    A(P(poly([(-40, 1100)] + pts + [(1840, 1100)]), c, sh, 2))
    for (x0, y0), (x, y), (x1, y1) in zip(pts, pts[1:], pts[2:]):
        if y < y0 and y < y1:
            A(F(poly([(x, y), (x+(x1-x)*.95, y+(y1-y)*.95), (x+(x1-x)*.35, y+(y1-y)*.98), (x+(x1-x)*.18, y+(y1-y)*.45)]), dk(c, .2), .35))
            if snow:
                k = min(.34, 58 / max(1, (y0-y+y1-y)/2)); l = (x+(x0-x)*k, y+(y0-y)*k); r = (x+(x1-x)*k, y+(y1-y)*k); w = r[0]-l[0]
                A(P(poly([(x, y), r, (l[0]+w*.76, r[1]-7), (l[0]+w*.60, max(l[1], r[1])+12), (l[0]+w*.42, r[1]-6), (l[0]+w*.24, l[1]+13), l]), '#fff8ea', 1, 1))
mount([(-40, 760), (90, 610), (210, 720), (330, 575), (480, 740), (640, 660), (760, 780), (1050, 780), (1180, 640), (1330, 745), (1480, 570), (1620, 715), (1730, 600), (1840, 720)], '#8d8fc4')
A(glow(cx, 800, 620, '#ffe9b0', .55))
mount([(-40, 830), (60, 740), (200, 830), (390, 720), (560, 850), (1240, 850), (1400, 730), (1560, 835), (1700, 745), (1840, 830)], '#6f9fb0', False)
for x, y, w, k in ((150, 520, 250, 1), (1655, 505, 270, 1), (430, 610, 170, 1), (1330, 590, 170, 1), (20, 655, 200, 1), (1790, 670, 220, 1)): A(T(cloud(w, '#fdf3e4'), x, y))
# ---------- land: hills from the castle down to the swamp ----------
def hill(pts, c, layers=3, step=30, sh=4):
    pts = [(-60, pts[0][1])] + pts + [(1860, pts[-1][1])]
    for l in range(layers):
        q = [(x, y + step*l*(1 + .25*math.sin(x*.011 + l*2 + y))) for x, y in pts]
        m = mix(c, dk(c, .25), l*.33) if l else c
        A(P(C(q, False) + f'V{n(q[-1][1]+560)}H-60Z', m, 5 if l == 0 else 3, 2.6))
def tuft(x0, x1, y, c, m=8):
    for _ in range(m): A(T(grass(c, R.uniform(16, 26)), R.uniform(x0, x1), y + R.uniform(-3, 6)))
def put(s, x, y, k=1, flip=False, r=0, sh=0): A(T(s, x, y, k, r, flip, sh))
hill([(0, 862), (300, 828), (600, 800), (900, 792), (1200, 806), (1500, 850), (1800, 880)], '#b9d468', 2)
# ---------- Do-It Castle ----------
def castle():
    v, v2, v3, roof = '#8f6fd0', '#a88be0', '#7657b8', '#f0605c'; s = []; a = s.append
    def bricks(x, y, w, h, c, m):
        for _ in range(m): a(F(rr(R.uniform(x+4, x+w-20), R.uniform(y+6, y+h-12), 15, 7, 2), c, .55))
    def cren(x, y, w, c, k=5):
        u = w / (2*k-1); a(P('M' + f'{n(x)} {n(y+18)}' + ''.join(f'V{n(y)}H{n(x+u*(2*i+1))}V{n(y+10)}' + (f'H{n(x+u*(2*i+2))}' if i < k-1 else '') for i in range(k)) + f'V{n(y+18)}Z', c, 1))
    def win(x, y, w, h): a(P(f'M{x-w} {y+h}V{y}A{w} {w} 0 0 1 {x+w} {y}V{y+h}Z', '#5b4099', 0)); a(F(f'M{x-w+3} {y+h-2}V{y}A{w-3} {w-3} 0 0 1 {x+w-3} {y}V{y+h-2}Z', grad('#fff6bf', '#ffb93f'))); a(S(f'M{x} {y-w+3}V{y+h-2}M{x-w+3} {y+h*.42}H{x+w-3}', '#5b4099', 2)); a(glow(x, y+h*.3, w*3, '#ffe08a', .5))
    def tower(x, y, w, h, c, rh, win_=1, fl='#ffc531'):
        a(P(f'M{x-w/2} {y}L{x-w/2+2} {y-h}H{x+w/2-2}L{x+w/2} {y}Z', c, 3)); a(F(f'M{x+w*.18} {y}V{y-h}H{x+w/2-2}L{x+w/2} {y}Z', dk(c, .3), .28)); bricks(x-w/2, y-h, w, h, dk(c, .16), int(w*h/900))
        a(P(f'M{x-w/2-7} {y-h+13}V{y-h-1}H{x+w/2+7}V{y-h+13}Z', lt(c, .2), 1))
        a(L(f'M{x} {y-h-rh+4}V{y-h-rh-36}', '#6b4a3a', 3)); a(P(f'M{x+1} {y-h-rh-36}Q{x+16} {y-h-rh-43} {x+36} {y-h-rh-31}Q{x+20} {y-h-rh-24} {x+1} {y-h-rh-17}Z', fl, 1))
        a(P(f'M{x-w/2-15} {y-h}Q{x-w*.2} {y-h-rh*.4} {x} {y-h-rh}Q{x+w*.2} {y-h-rh*.4} {x+w/2+15} {y-h}Q{x} {y-h+10} {x-w/2-15} {y-h}Z', roof, 3)); a(F(f'M{x} {y-h-rh}Q{x+w*.2} {y-h-rh*.4} {x+w/2+15} {y-h}Q{x+w*.3} {y-h+6} {x+w*.12} {y-h+4}Z', dk(roof, .25), .35))
        for i in range(2, 5): yy = y-h-rh+rh*i/5.2; q = (w/2+13)*(i/5.2)**1.25; a(S(''.join(f'M{x-q+2*q*j/i:.1f} {yy:.1f}q{q/i:.1f} {8} {2*q/i:.1f} 0' for j in range(i)), dk(roof, .22), 1.8, .7))
        if win_: win(x, y-h+34, w*.15, 26)
    tower(-62, 0, 58, 268, v3, 74); tower(66, 0, 58, 250, v3, 70, 1, '#58b7a4')
    tower(-205, 4, 74, 158, v2, 86); tower(205, 4, 74, 150, v2, 82, 1, '#58b7a4')
    a(P('M-180 6V-104H180V6Z', v, 3)); bricks(-176, -100, 352, 100, dk(v, .16), 26); cren(-184, -122, 368, v2, 12)
    tower(0, 2, 118, 196, v2, 108)
    tower(-126, 6, 66, 128, v3, 72, 1, '#ff8f4a'); tower(126, 6, 66, 122, v3, 70, 1, '#ff8f4a')
    for x in (-88, 88): win(x, -62, 9, 24)
    a(P('M-42 8V-46A42 44 0 0 1 42 -46V8Z', lt(v2, .3), 2)); a(P('M-33 8V-44A33 35 0 0 1 33 -44V8Z', '#7a4a32', 0)); a(F('M-33 8V-44A33 35 0 0 1 33 -44V8Z', grad('#ffd98a', '#e08a3c'), .55)); a(S('M0 -78V8M-17 -74V8M17 -74V8', '#6b3d28', 2.2, .8)); a(F(el(-6, -30, 3.4), '#ffe08a')); a(F(el(6, -30, 3.4), '#ffe08a'))
    return ''.join(s)
CX, CY = 900, 812
for x, h, c in ((560, 86, '#3f8f6f'), (610, 110, '#357f68'), (1190, 104, '#357f68'), (1245, 84, '#3f8f6f'), (515, 64, '#4a9c6f'), (1290, 66, '#4a9c6f')): put(pine(h, c), x, 818)
put(castle(), CX, CY, 1.075)
for x, w, c in ((640, 74, '#5fae57'), (700, 52, '#7cc04a'), (1100, 52, '#7cc04a'), (1160, 78, '#5fae57'), (770, 40, '#5fae57'), (1032, 40, '#5fae57')): put(bush(w, c, R.choice(['#ffb3c7', '#ffd35a', '#ffffff'])), x, 822)
# hill ridges: (six stops, top to bottom); the scene stands on the ridge above its card
hill([(0, 965), (300, 985), (600, 925), (900, 858), (1200, 935), (1500, 950), (1800, 938)], '#a3cb5c', 3)
def at(f, dy):
    k = len(o); f(); b = ''.join(o[k:]); del o[k:]; A(T(b, 0, dy))
# scene 6: ask for help
def s6():
    put(pine(120, '#3f9a63'), 1330, 946); put(tree(150, '#74b84f', '#ffb02e'), 1745, 950)
    A(P(C([(1520, 960), (1530, 870), (1560, 838), (1640, 826), (1730, 836), (1800, 830), (1860, 960)], False) + 'Z', '#c9a06a', 3)); A(P(C([(1512, 872), (1540, 842), (1640, 828), (1740, 838), (1850, 828), (1850, 860), (1740, 866), (1640, 854), (1560, 872)]), '#8fc653', 2))
    for x, y in ((1560, 905), (1610, 890), (1665, 915), (1590, 930)): A(F(rr(x, y, 30, 12, 5), '#a67f4d', .6))
    put(bear([(46, -62), (48, -34)], [(-66, -72), (-96, -32)]), 1628, 838, .98, sh=3)
    put(kid(0, 0, e='joy', la=[(-26, -72), (-20, -50)], ra=[(28, -100), (50, -132)], rl=[(20, -30), (24, -18)], ll=[(-10, -22), (-14, -7)], capew=14), 1478, 944, 1.02)
    put(bird('#f0605c'), 1290, 800, .8)
# scene 5: grown-ups are figuring it out too
def s5():
    put(tree(165, '#5fae57', '#ee4f55'), 62, 1150); put(pine(130, '#3f9a63'), 560, 1140)
    def block(ch, c, s=54): return P(rr(-s/2, -s, s, s, 7), c, 2) + P(rr(-s/2+7, -s+7, s-14, s-14, 5), lt(c, .55), 0) + text(ch, 0, -s*.27, s*.68, dk(c, .1), 'Titan One')
    for x, y, r, ch, c in ((398, 1152, 0, 'A', '#f0605c'), (456, 1152, 0, 'B', '#3f8fd0'), (426, 1098, -4, 'C', '#ffc531'), (512, 1152, 3, 'D', '#58b7a4')): put(block(ch, c), x, y, 1, r=r)
    plan = P(poly([(-40, -27), (40, -31), (43, 25), (-37, 29)]), '#3f78c0', 1) + S('M-24 14V-4L-8 -16L8 -4V14ZM18 14V-12H30V14M-30 -20H-14', '#dff0ff', 2.2) + text('?', 24, 0, 1, '#fff')
    put(person(e='think', hs='bob', hc='#5a3324', skin='#e8b48c', shirt='#f08a4b', pants='#46608f', shoe='#7a4a32', cape=None, t=(66, 58), big=1.2, hr=30, bdg=False, la=[(-40, -96), (-6, -92)], ra=[(44, -98), (52, -88)], tilt=7), 190, 1152, 1.05, sh=3)
    put(T(plan, 0, 0, 1, 176), 228, 1056, .95, sh=1); A(text('?', 128, 985, 46, '#fff6df', 'Titan One', stroke='#3f78c0', sw=9)); A(text('?', 262, 962, 32, '#ffc531', 'Titan One', stroke='#3f78c0', sw=8))
    put(kid(0, 0, e='joy', ra=[(30, -98), (52, -112)], la=[(-24, -100), (6, -118)], capew=8), 322, 1152, .98); put(block('!', '#8f6fd0', 40), 378, 1040, 1, r=9)
# scene 4: oops = clues
def s4():
    for x, h, c in ((1255, 150, '#35806a'), (1335, 190, '#2f7564'), (1720, 185, '#2f7564'), (1660, 140, '#35806a'), (1790, 150, '#3f8f6f')): put(pine(h, c, 5), x, 1345)
    A(L('M1800 1240Q1740 1250 1688 1236', '#7a4a32', 11)); put(owl(), 1738, 1244, .86, sh=2)
    # crashed paper plane and its trail
    A(S('M1262 1182q50 -62 96 -18q34 40 -8 50q-34 0 -14 -34q44 -52 118 26q34 38 48 74', '#fff6df', 4, .95).replace('stroke-linecap', 'stroke-dasharray="3 13" stroke-linecap'))
    put(P('M-52 -12L46 -46L14 14L-4 -6Z', '#fffaf0', 2) + P('M46 -46L-4 -6L-14 22Z', '#cfd8ea', 1) + P('M46 -46L-4 -6L14 14Z', '#eef2fa', 1), 1590, 1300, 1.0, r=62)
    for x, y, r in ((1520, 1338, 20), (1646, 1342, -30), (1666, 1330, 50)): A(T(P('M-9 -5L10 -3L2 8Z', '#fffaf0', 1), x, y, 1, r))
    put(kid(0, 0, e='wow', ra=[(34, -84), (58, -84)], la=[(-30, -78), (-20, -58)], capew=4, tilt=6), 1424, 1346, 1.06)
    put(L('M-34 34L-14 14', '#ff8f4a', 11) + P(el(0, 0, 33), '#ff8f4a', 2) + F(el(0, 0, 25), grad('#f4fdff', '#a9dcee')) + text('?', 0, 13, 38, '#5a9a1f', 'Titan One') + S('M-15 -8Q-10 -18 2 -19', '#fff', 4, .9), 1504, 1238, 1.05)
    for i in range(5): A(T(F(el(0, 0, 4, 7), '#4a7a3a', .75) + F(el(0, -9, 3), '#4a7a3a', .75), 1262 + i*26, 1349 - (i % 2)*8, 1, 80))
# scene 3: hard isn't impossible
def s3():
    c = '#8d95c8'; b = 1540
    put(pine(110, '#35806a'), 58, 1532); put(pine(80, '#3f8f6f'), 100, 1536)
    for pts, col in (([(360, b), (420, 1455), (470, 1408), (520, 1470), (585, b)], '#a9b0d8'), ([(92, b), (130, 1478), (178, 1452), (214, 1420), (262, 1400), (300, 1388), (346, 1396), (372, 1430), (412, 1462), (470, b)], c)):
        A(P(poly(pts), col, 4, 2)); m = min(pts, key=lambda v: v[1]); i = pts.index(m); A(F(poly([m] + pts[i+1:] + [(m[0]+10, b), (m[0]-14, m[1]+90), (m[0]+20, m[1]+46)]), dk(col, .25), .38))
    A(P(poly([(262, 1400), (300, 1388), (346, 1396), (366, 1422), (346, 1418), (330, 1436), (306, 1416), (284, 1434), (262, 1414), (244, 1424), (232, 1412)]), '#fff8ea', 2)); A(P(poly([(470, 1408), (496, 1440), (478, 1436), (464, 1450), (448, 1428)]), '#fff8ea', 1))
    for x, y in ((360, 1500), (400, 1520), (330, 1470)): A(F(poly([(x, y), (x+20, y-8), (x+34, y+6), (x+10, y+10)]), dk(c, .2), .5))
    A(L('M352 1398V1356', '#6b4a3a', 4)); A(P('M353 1356Q374 1347 388 1356Q402 1364 416 1356L409 1382Q396 1388 382 1381Q370 1375 353 1383Z', '#ffc531', 2)); put(goat(), 300, 1394, .56, True, sh=2)
    # the ladder leans on the mountain, a cloud holds nobody up
    A(L('M136 1540L222 1398M164 1544L248 1406', '#b97a45', 6.5)); A(L(''.join(f'M{140+i*12:.0f} {1533-i*19.6:.0f}l28 5' for i in range(7)), '#d99a5a', 5))
    put(person(e='brave', ra=[(28, -112), (34, -134)], la=[(-6, -116), (10, -142)], ll=[(-14, -30), (-10, -7)], rl=[(20, -36), (16, -24)], capew=24), 176, 1500, .84, r=8, sh=3)
    A(L('M536 1540V1486', '#8a5636', 7)); A(P(poly([(498, 1464), (560, 1458), (578, 1476), (561, 1494), (500, 1498)]), '#e0ae74', 2)); A(text('UP', 533, 1488, 26, '#6b3d28', 'Titan One'))
    put(cloud(86, '#fdf3e4'), 470, 1392)
# scene 2: one tiny step
def s2():
    put(tree(150, '#58b06a', '#ffd35a'), 1775, 1748); put(bush(90, '#4d9a68', '#ffb3c7'), 1695, 1750); put(bush(64, '#5fae57'), 1262, 1742)
    A(P(C([(1300, 1700), (1420, 1690), (1560, 1698), (1690, 1690), (1720, 1722), (1700, 1770), (1500, 1776), (1330, 1768), (1284, 1735)]), '#e9d49a', 2)); A(P(C([(1318, 1706), (1430, 1698), (1560, 1706), (1676, 1699), (1700, 1724), (1684, 1762), (1500, 1766), (1340, 1758), (1300, 1732)]), '#4fb3cf', 0))
    for x, y, l in ((1340, 1726, 44), (1470, 1718, 36), (1604, 1716, 50), (1530, 1752, 40), (1640, 1744, 30), (1390, 1752, 36)): A(S(f'M{x} {y}q{l/4} -7 {l/2} 0t{l/2} 0', '#d9f4fb', 3.2, .8))
    for i, (x, y, w) in enumerate(((1366, 1722, 74), (1462, 1734, 66), (1548, 1728, 60), (1628, 1732, 54))): A(P(el(x, y, w/2, w*.22), '#b9b4c8', 2, 2)); A(F(el(x - 4, y - 3, w*.32, w*.10), '#d9d5e4', .8))
    put(kid(0, 0, e='brave', la=[(-30, -92), (-44, -72)], ra=[(30, -86), (46, -104)], ll=[(-14, -26), (-22, -8)], rl=[(26, -38), (38, -20)], capew=26), 1386, 1723, .87)
    put(snail(cape=True), 1546, 1726, 1.02, sh=1); A(S('M1452 1690q18 -16 30 0M1494 1668q10 -14 24 -4', '#fff6df', 4, .8))
    for i in range(4): x = 1236 + i*30; A(T(F(el(0, 0, 5.5, 9), '#f0805a') + ''.join(F(el(-5 + 3.4*j, -12 + abs(j-1.2)*1.2, 1.9), '#f0805a') for j in range(4)), x, 1756 - (i % 2)*13, 1, 78))
# scene 1: paper wall
def s1():
    put(pine(120, '#2f7a66'), 40, 1932); w = '#d98a62'
    x0, x1, y0, y1 = 250, 575, 1748, 1940
    A(P(wob(x0, y0, x1-x0, y1-y0, 4, 7), dk(w, .22), 4, 2.2)); yy = y0 + 5; r = 0; hole = (330, 1846)
    while yy < y1 - 8:
        x = x0 + 5 - (r % 2)*24
        while x < x1 - 8:
            a, b = max(x, x0+5), min(x + 48, x1 - 5)
            if b - a > 9: A(P(rr(a, yy, b-a-4, 22, 4), mix(w, R.choice(['#f2b98a', '#c46f50', '#e59a6c']), R.uniform(0, .6)), 1, 1))
            x += 48
        yy += 26; r += 1
    for hx_, hy_, rad, m in ((hole[0], hole[1], 40, 9), (492, 1880, 25, 8)):
        A(P(star(hx_, hy_, rad*1.42, .74, m, 12), '#fff3da', 2, 1.4)); d = star(hx_, hy_, rad, .78, m, 30); A(F(d, grad('#fff3b0', '#ffc05a')))
        for j in range(m): a = 6.283*j/m; q = rad*1.04; px, py = hx_+q*math.cos(a), hy_+q*math.sin(a); A(T(P('M-9 0Q-4 -13 6 -15L10 0Z', '#fffaf0', 1, .8), px, py, 1, math.degrees(a)+90))
    A(glow(*hole, 105, '#ffe9a0', .8))
    # a hedgehog looks through the small hole
    A(T(P(star(0, 0, 21, .78, 13), '#7a5a4a', 0) + P(el(3, 3, 14, 12), '#f3cf9a', 0) + F(el(-1, 0, 2.3), '#2a1838') + F(el(9, 0, 2.3), '#2a1838') + F(el(5, 6, 3, 2.4), '#2a1838'), 492, 1882, .86))
    put(kid(0, 0, e='joy', ra=[(38, -86), (74, -84)], la=[(-34, -88), (-28, -62)], capew=18, ll=[(-16, -26), (-24, -7)], rl=[(14, -26), (16, -7)]), 226, 1938, 1.1)
    for x, y, r_ in ((298, 1930, 20), (352, 1936, -25), (380, 1928, 60), (276, 1900, 10)): A(T(P('M-10 -4L8 -7L4 7Z', '#fff3da', 1), x, y, 1, r_))
    put(mush(38), 92, 1938); put(mush(26, '#ffb02e'), 118, 1941)
at(s6, -6); tuft(1230, 1800, 950, '#7fb84a', 9)
hill([(0, 1140), (300, 1146), (600, 1132), (900, 1075), (1200, 1110), (1500, 1165), (1800, 1185)], '#86bd58', 3); at(s5, -14); tuft(0, 600, 1150, '#66a94c', 10)
hill([(0, 1365), (300, 1360), (600, 1290), (900, 1275), (1200, 1325), (1500, 1338), (1800, 1330)], '#69ad5a', 3); at(s4, -8); tuft(1210, 1800, 1346, '#4f9850', 10)
hill([(0, 1536), (300, 1540), (600, 1532), (900, 1490), (1200, 1530), (1500, 1580), (1800, 1590)], '#52a062', 3); at(s3, 0); tuft(0, 600, 1548, '#3f8f58', 9)
hill([(0, 1765), (300, 1760), (600, 1700), (900, 1690), (1200, 1735), (1500, 1738), (1800, 1728)], '#3f9268', 3); at(s2, -32); tuft(1210, 1330, 1748, '#34805e', 4)
hill([(0, 1925), (300, 1932), (600, 1925), (900, 1890), (1200, 1935), (1500, 1985), (1800, 1990)], '#35826a', 3); at(s1, -22); tuft(0, 600, 1940, '#2f7560', 9)
hill([(0, 2128), (250, 2112), (500, 2130), (760, 2160), (1050, 2158), (1300, 2118), (1550, 2108), (1800, 2122)], '#2a6a62', 1)
# ---------- the winding path ----------
way = [(900, 817), (902, 838), (950, 884), (1100, 952), (1160, 1030), (1060, 1110), (760, 1160), (640, 1230), (740, 1310), (1040, 1360), (1160, 1430), (1050, 1510), (760, 1550), (640, 1620), (740, 1710), (1040, 1760), (1160, 1830), (1050, 1910), (770, 1945), (640, 2010), (690, 2090), (790, 2150), (850, 2225)]
def sample(p, k=14):
    r = []
    for i in range(len(p)-1):
        a, b, c, d = p[max(0, i-1)], p[i], p[i+1], p[min(len(p)-1, i+2)]
        for j in range(k):
            t = j/k; r.append(tuple(.5*(2*b[m] + (c[m]-a[m])*t + (2*a[m]-5*b[m]+4*c[m]-d[m])*t*t + (3*b[m]-a[m]-3*c[m]+d[m])*t**3) for m in (0, 1)))
    return r + [p[-1]]
def even(p, d):
    """resample a polyline at equal steps"""
    r, need = [p[0]], d
    for (x0, y0), (x1, y1) in zip(p, p[1:]):
        q = math.hypot(x1-x0, y1-y0); t = need
        while t <= q: r.append((x0 + (x1-x0)*t/q, y0 + (y1-y0)*t/q)); t += d
        need = t - q
    return r
sp = even(sample(way), 17)
def off(k):
    l, r = [], []
    for i, (x, y) in enumerate(sp):
        x0, y0 = sp[max(0, i-1)]; x1, y1 = sp[min(len(sp)-1, i+1)]; dx, dy = x1-x0, y1-y0; q = math.hypot(dx, dy); w = (30 + 32*(max(0, y-822)/1430)**.7)*k + 1.3*math.sin(i*1.3)*(i > 3)
        l.append((x - dy/q*w, y + dx/q*w*.86)); r.append((x + dy/q*w, y - dx/q*w*.86))
    return l, r
for k, c, s in ((1.22, '#c08a52', 4), (1.0, '#f3d596', 2)): l, r = off(k); A(P(C(l + r[::-1]), c, s, 2.4))
cs = even(sample(way), 4); i = 5; row = 0   # cobbles: rows spaced by stone size
while i < len(cs) - 4:
    (x0, y0), (x1, y1) = cs[i-3], cs[i+3]; dx, dy = x1-x0, y1-y0; q = math.hypot(dx, dy); w = 30 + 32*(max(0, cs[i][1]-822)/1430)**.7; an = math.degrees(math.atan2(dy, dx)); z = w*.25; row += 1
    for j in (-.62, 0, .62):
        jj = j + (.15 if row % 2 else -.15); e = R.uniform(.88, 1.06)
        A(T(P(C([(-z*1.15*e, -z*.6), (-z*.2, -z*.86), (z*1.1*e, -z*.64), (z*1.2*e, z*.5), (z*.1, z*.8), (-z*1.1*e, z*.58)]), mix('#e6bd74', R.choice(['#fff0c9', '#d9a55e', '#f0cd8c']), R.uniform(.2, .8)), 0, 1.2), cs[i][0] - dy/q*w*jj, cs[i][1] + dx/q*w*jj*.86, 1, an))
    i += max(4, round(z*2.75/4))
A(P(wob(850, 806, 102, 24, 1.2, 4), '#cfc3dc', 2, 2)); A(P(wob(862, 798, 76, 11, 1, 4), '#e2d8ec', 1, 1.6))   # castle steps
# ---------- small things to discover between the bends ----------
put(bush(80, '#7cc04a', '#ffffff'), 740, 1040); put(tree(105, '#8cc152', '#f0605c'), 830, 1062); put(mush(30), 905, 1068)
put(P(C([(-90, 0), (-60, -24), (30, -28), (92, -6), (60, 20), (-50, 22)]), '#4fb3cf', 2) + S('M-50 -4q12 -8 24 0t24 0M10 6q12 -8 24 0t24 0', '#d9f4fb', 3), 965, 1235, 1); put(reed(74, '#3f8f58'), 1062, 1240); put(reed(58, '#3f8f58', -8), 1078, 1246); put(P(C([(-20, 0), (-24, -14), (-6, -16), (6, -12), (12, -30), (24, -32), (26, -20), (20, -4), (6, 4)]), '#fffaf0', 1) + P('M25 -26L36 -23L25 -20Z', '#ffb02e', 0) + F(el(20, -26, 2), '#2a1838'), 950, 1232, 1.1)
put(tree(118, '#5fae57', '#ffd35a'), 775, 1462); put(rock(60), 850, 1470); put(flower('#ffd9e6', 10), 900, 1474); put(flower('#ffffff', 9), 925, 1466); put(bush(64, '#58a858', '#ffd35a'), 700, 1470)
# campfire tent
put(P('M-62 0L0 -84L62 0Z', '#f08a4b', 3) + P('M-16 0L0 -84L22 0Z', '#7a3f55', 0) + P('M0 -84L-30 0H-10Z', '#ffb067', 1) + L('M0 -84V-98', '#6b4a3a', 3) + P('M0 -98L20 -92L0 -86Z', '#58b7a4', 1), 985, 1655, .92); A(glow(1080, 1645, 60, '#ffd36a', .9)); put(L('M-16 0L14 -7M-14 -7L16 0', '#7a4a32', 6) + P('M-11 -5Q-17 -22 -3 -36Q0 -24 7 -28Q15 -14 9 -5Z', '#ff8a3c', 1) + P('M-5 -5Q-8 -14 0 -22Q7 -13 4 -5Z', '#ffe07a', 0), 1080, 1660)
put(rock(74, '#7f86a3'), 760, 1850); put(mush(40, '#f0805a'), 815, 1856); put(mush(28, '#ffb02e'), 842, 1858); put(tree(112, '#3f9a68'), 900, 1852); put(flower('#ffd9e6', 11, 24), 958, 1856)
put(P(C([(-14, 0), (-18, -20), (-4, -28), (12, -20), (16, 0)]), '#c9a7a0', 1) + P(C([(-4, -22), (0, -42), (16, -46), (26, -34), (20, -20), (6, -16)]), '#c9a7a0', 1) + P('M4 -42Q-4 -72 6 -74Q14 -66 10 -43Z', '#c9a7a0', 1) + P('M13 -44Q14 -72 24 -70Q28 -58 19 -43Z', '#dcbcb4', 1) + F(el(17, -34, 2.5), '#2a1838') + F(el(26, -31, 2), '#e0607a') + P(el(-17, -6, 7), '#fffaf0', 1), 735, 1262, .85)
for x, y, c in ((640, 905, '#ffffff'), (690, 915, '#ffd9e6'), (1120, 905, '#ffffff'), (480, 905, '#ffd9e6'), (420, 890, '#ffffff'), (1300, 880, '#ffffff'), (908, 1204, '#ffd9e6'), (1105, 1200, '#ffffff'), (1090, 1705, '#ffd9e6'), (868, 1672, '#ffffff'), (1100, 1300, '#ffffff'), (690, 1500, '#ffd9e6'), (700, 1880, '#ffd9e6'), (1240, 1990, '#ffffff'), (1010, 2010, '#ffd9e6')): put(flower(c, R.uniform(8, 11), R.uniform(14, 24)), x, y)
# meadow left of the castle road: a windmill and grazing goats
for x, h, c in ((40, 92, '#4a9c6f'), (92, 116, '#3f8f6f'), (150, 84, '#58a878')): put(pine(h, c), x, 896 - x*.05)
def mill():
    s = P('M-24 0L-15 -86H15L24 0Z', '#fff3d9', 3) + F('M6 0L4 -86H15L24 0Z', '#d9c2a0', .6) + P('M-21 -84Q0 -124 21 -84Z', '#f0605c', 2) + P('M-8 0V-20A8 8 0 0 1 8 -20V0Z', '#8a5636', 0) + P(el(0, -56, 6), '#8fd0e6', 0)
    return s + '<g transform="translate(0,-92) rotate(20)">' + ''.join(f'<g transform="rotate({a})">' + L('M0 0V-60', '#8a5636', 3.4) + P('M2 -16L18 -20L18 -60L2 -58Z', '#fffaf0', 1, 1) + S('M10 -18V-59M3 -30L18 -33M3 -44L18 -46', '#d9c2a0', 1.4) + '</g>' for a in (0, 90, 180, 270)) + P(el(0, 0, 6), '#ffc531', 1) + '</g>'
put(mill(), 392, 902, 1.02); put(tree(84, '#7cc04a', '#f0605c'), 500, 915); put(goat(), 582, 915, .5); put(goat(), 300, 918, .42, True); put(bush(54, '#7cc04a', '#ffffff'), 448, 918)
# forest edge above the swamp on the right
for x, h, c in ((1268, 96, '#2f7a66'), (1330, 128, '#2a6e60'), (1392, 90, '#35806a'), (1600, 100, '#2f7a66'), (1660, 138, '#2a6e60'), (1722, 104, '#2f7a66'), (1785, 126, '#2a6e60')): put(pine(h, c), x, 2098 + 6*math.sin(x))
put(bush(80, '#35886a', '#ffd35a'), 1452, 2100); put(mush(36), 1512, 2102); put(mush(24, '#ffb02e'), 1538, 2104)
def fox():
    c = '#f0803c'; return P(C([(-20, -4), (-52, -8), (-66, -34), (-52, -44), (-34, -24), (-14, -18)]), c, 1) + P(C([(-66, -34), (-60, -44), (-50, -42), (-54, -30)]), '#fffaf0', 0) + P(C([(-24, 0), (-22, -26), (-2, -44), (14, -36), (18, 0)]), c, 1) + P(C([(2, 0), (4, -24), (14, -30), (17, 0)]), '#fffaf0', 0) + P('M-6 -58L-8 -80L8 -68ZM22 -66L32 -80L34 -58Z', c, 1) + P(C([(-12, -54), (4, -70), (26, -70), (38, -52), (18, -34)]), c, 1) + P(C([(-8, -50), (8, -50), (18, -36), (30, -49), (36, -51), (18, -33)]), '#fffaf0', 0) + F(el(6, -55, 3, 4), '#2a1838') + F(el(26, -55, 3, 4), '#2a1838') + F(el(18, -38, 4, 3), '#2a1838')
put(fox(), 1580, 2104, .8, True, sh=1)
# butterflies, and six golden stars to find (one near every stop)
def fly(c): return P('M0 0Q-18 -20 -20 -4Q-20 8 0 2Q-16 14 -8 18Q0 16 1 3ZM1 0Q12 -22 18 -8Q20 4 1 2Q14 12 8 17Q2 16 1 3Z', c, 1, .8) + S('M0 -4L1 10', '#2a1838', 2)
for x, y, c, a in ((1010, 1010, '#ffb3c7', 15), (870, 1300, '#ffd35a', -20), (1110, 1580, '#8fd0f0', 10), (735, 1795, '#ffb3c7', -12), (980, 1900, '#ffd35a', 20), (260, 860, '#8fd0f0', -10)): put(fly(c), x, y, .9, r=a)
STARS = ((543, 1822), (1722, 1722), (92, 1490), (1296, 1250), (596, 1112), (1742, 858))
# ---------- stop markers and cards ----------
STOPS = {1: (640, 2010, '#ee4f55', 'L', ["What's |REALLY", 'stopping me?'], ['Some walls are just paper.', 'Poke them.']), 2: (1160, 1830, '#f5803a', 'R', ['Try one tiny step', '|NOW!'], ['Small moves beat', 'big waiting.']), 3: (640, 1620, '#f2ab1d', 'L', ["Hard isn't", 'impossible'], ['Ask: what would', 'need to change?']), 4: (1160, 1430, '#6fab22', 'R', ['Oops = clues'], ['Every mistake teaches', 'you something.']), 5: (640, 1230, '#2c86cf', 'L', ['Grown-ups are', 'figuring it out too'], ['Nobody has it all solved.', 'You can build things too!']), 6: (1160, 1030, '#7a52b8', 'R', ['Ask for help,', 'then keep going'], ['Asking is a power move.'])}
def ic1(): return P(poly([(-30, -34), (24, -38), (33, -20), (28, 34), (-26, 38), (-34, 12)]), '#f3d08a', 0) + S('M-20 -24H6M-22 22H14', '#c99b4c', 2.4) + P(star(1, 1, 20, .62, 8), '#fffaf0', 0) + F(star(1, 1, 14, .66, 8), '#8ad0ea')
def ic2(): return ''.join(T(P(C([(-9, -14), (9, -14), (10, 4), (5, 20), (-6, 20), (-10, 4)]), '#f5803a', 0) + ''.join(P(el(-10 + 6.6*j, -23 - (2 if j in (1, 2) else 0), 4 - .4*j), '#f5803a', 0, .8) for j in range(4)), x, y, 1, a) for x, y, a in ((-20, 14, -8), (20, -14, 12)))
def ic3(): return P(poly([(-48, 34), (-12, -20), (6, 4), (18, -8), (50, 34)]), '#8d95c8', 0) + P(poly([(-12, -20), (0, -3), (-9, -1), (-16, 4), (-24, -2)]), '#fff8ea', 0) + L('M-12 -20V-52', '#6b4a3a', 3.4, False) + P('M-11 -52L18 -43L-11 -33Z', '#ffc531', 0)
def ic4(): return L('M14 14L34 36', '#6fab22', 11, False) + P(el(-6, -8, 30), '#6fab22', 0) + F(el(-6, -8, 23), '#eaf8fd') + text('?', -6, 5, 35, '#4f8a12', 'Titan One')
def ic5():
    k = lambda ch, c, x, y: P(rr(x-17, y-17, 34, 34, 5), c, 1) + text(ch, x, y+8, 23, '#fffaf0', 'Titan One')
    return k('A', '#ee4f55', -18, 18) + k('B', '#2c86cf', 18, 18) + k('C', '#f2ab1d', 0, -18)
def ic6(): c = '#a8693f'; return ''.join(L(f'M{x0} 4L{x1} {y1}', c, 11, False) for x0, x1, y1 in ((-14, -20, -24), (-4, -6, -33), (7, 8, -32), (17, 21, -22))) + L('M14 20L33 2', c, 11, False) + P(C([(-21, 0), (22, 0), (20, 26), (8, 38), (-12, 38), (-21, 22)]), c, 0) + S('M-10 18Q2 10 13 20', dk(c, .3), 2.2) + S('M-34 -38L-28 -30M-8 -54V-45M34 -42L28 -34', '#7a52b8', 3.4)
ICON = {1: ic1, 2: ic2, 3: ic3, 4: ic4, 5: ic5, 6: ic6}; ICK = {1: 1.06, 2: 1.05, 3: .98, 4: 1.12, 5: .92, 6: 1.12}
for i, (x, y, c, side, head, body) in STOPS.items():
    w, h = 512, 188; x0 = 50 if side == 'L' else 1238; y0 = y - 84
    A(P(wob(x0-9, y0-8, w+18, h+17, 3, 6), c, 4, 2)); A(P(wob(x0+3, y0+4, w-6, h-7, 2.5, 6), '#fff6e2', 1, 1.2, False)); A(S(f'M{x0+13} {y0+14}H{x0+w-13}V{y0+h-13}H{x0+13}Z', c, 2.4, .55).replace('stroke-linecap', 'stroke-dasharray="9 9" stroke-linecap'))
    fs, bs = 42, 27.5; lines = len(head)*43 + len(body)*30.5; ty = y0 + h/2 - lines/2 + 33
    for s in head:
        a, *b = s.split('|'); hot = {1: '#d3263a', 2: '#d9560f'}.get(i, c)
        t = (f'<tspan fill="#2a1f4a">{a}</tspan>' if a else '') + (f'<tspan fill="{hot}">{b[0]}</tspan>' if b else ''); A(f'<text x="{x0+36}" y="{n(ty)}" font-family="Grandstander900" font-size="{fs}">{t}</text>'); ty += 43
    ty -= 6.5
    for s in body: A(text(s, x0+36, ty, bs, '#4a3f6b', 'Nunito900' if 0 else 'Nunito700', 'start')); ty += 30.5
    A(T(ICON[i](), x0 + w - 70, y0 + (h - 58 if i in (2, 3, 5) else h/2), ICK[i], 0, False, 2))
    A(P(star(x, y, 74, .86, 14), dk(c, .12), 4, 2)); A(P(el(x, y, 55), c, 2, 2)); A(S(el(x, y, 46), lt(c, .6), 3, .8)); A(text(str(i), x, y+25, 72, '#fffaf0', 'Titan One', stroke=dk(c, .45), sw=9))

for x, y in STARS: A(T(P(star(0, 0, 11, .5), '#ffc21f', 1, 1.4), x, y, 1, 12))
