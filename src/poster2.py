from poster import *
import base64, os
# ---------- Stuck Swamp ----------
def dead(h, c='#1f4a50'): return P(f'M-15 0Q-7 {-h*.4} -8 {-h*.7}L{-h*.24} {-h*.95}L{-h*.05} {-h*.78}L{-h*.02} {-h*1.02}L{h*.05} {-h*.76}L{h*.26} {-h*.9}L8 {-h*.62}Q7 {-h*.3} 17 0Z', c, 2)
put(dead(150), 40, 2170); put(dead(130), 1770, 2160, 1, True)
hill([(0, 2210), (260, 2196), (560, 2215), (900, 2226), (1250, 2212), (1540, 2192), (1800, 2206)], '#1f5a5c', 2, 40)
A(P(C([(-60, 2262), (200, 2246), (520, 2264), (760, 2286), (1080, 2284), (1330, 2258), (1600, 2246), (1870, 2262), (1870, 2460), (-60, 2460)]), '#174a56', 4, 2))
for _ in range(34):
    x, y, l = R.uniform(0, 1780), R.uniform(2285, 2395), R.uniform(30, 80)
    if not 740 < x < 1030: A(S(f'M{n(x)} {n(y)}q{n(l/4)} -6 {n(l/2)} 0t{n(l/2)} 0', '#4f9a96', 2.6, .55))
def pad(w, c='#5fa648', fl=False): return P(f'M0 0L{w*.5} {-w*.12}A{w*.5} {w*.2} 0 1 0 {w*.5} {w*.09}Z', c, 2) + F(f'M0 0L{w*.36} {-w*.09}A{w*.36} {w*.14} 0 1 0 {w*.36} {w*.06}Z', lt(c, .2), .5) + (T(''.join(P(f'M0 0Q{-7} -13 0 -25Q7 -13 0 0Z', '#ffc2d8', 1, .8) .replace('<g filter', f'<g transform="rotate({a})" filter') for a in (-62, 62, -32, 32, 0)) + F(el(0, -6, 4), '#ffd35a'), -w*.1, -w*.02) if fl else '')
for x, y, w, c, f in ((150, 2300, 110, '#5fa648', 0), (1130, 2330, 120, '#6fb552', 1), (1660, 2362, 120, '#5fa648', 0), (700, 2330, 64, '#5fa648', 0), (1760, 2290, 90, '#6fb552', 1)): put(pad(w, c, f), x, y)
# crocodile who is only pretending to sleep
put(P(C([(-120, 6), (-96, -10), (-60, -14), (-30, -34), (-8, -16), (14, -34), (36, -14), (92, -12), (128, -20), (142, 6)]), '#5f9f52', 2) + F(el(-30, -21, 8, 9), '#fff3c0') + F(el(-28, -20, 3, 7), '#2a1838') + S('M4 -22Q14 -14 24 -22', '#2a1838', 3) + F(el(128, -10, 3), '#2a1838') + ''.join(P(f'M{x} -2l5 9l5 -9Z', '#fffaf0', 0, 0) for x in range(52, 124, 14)), 596, 2284, .82)
def sign(lines, w, h, r, x, y, post=90):
    s = L(f'M0 {h*.3}V{h*.5+post}', '#6b4433', 15) + P(wob(-w/2, -h/2, w, h, 4, 5), '#d8a468', 3, 2.4) + ''.join(S(f'M{-w*.44} {n(yy)}Q{n(-w*.1)} {n(yy+R.uniform(-5, 5))} {n(w*.44)} {n(yy+R.uniform(-3, 3))}', '#b98350', 1.8, .7) for yy in (-h*.3, -h*.02, h*.3)) + F(el(-w*.44, -h*.34, 3.4), '#6b4433') + F(el(w*.44, h*.34, 3.4), '#6b4433')
    k = 31; s += ''.join(text(t, 0, (j - (len(lines)-1)/2)*34 + 11, k, '#43261f', 'Grandstander900') for j, t in enumerate(lines)); put(s, x, y, 1, r=r)
for x, h in ((22, 150), (62, 120), (330, 116), (716, 112), (1090, 104), (1420, 118), (1745, 130), (1785, 160)): put(reed(h, R.choice(['#2f7d6b', '#3b8d6f']), R.uniform(-12, 12)), x, 2300)
sign(['Someone else', 'will fix it'], 268, 98, -6, 188, 2196); sign(["I can't"], 168, 72, 5, 420, 2212, 70)
sign(["I'll wait until", 'someone says yes'], 326, 98, -4, 1290, 2204); sign(["That's just", 'how it is'], 214, 96, 6, 1610, 2190)
put(pad(190, '#6fb552'), 1498, 2356); put(frog(), 1492, 2350, 1.12)
put(snail('#8f9ac8'), 420, 2182, .62)
for ch, x, y, r in zip('STUCK SWAMP', (92, 137, 186, 237, 288, 326, 366, 424, 486, 545, 597), (2352, 2356, 2350, 2357, 2351, 0, 2352, 2358, 2350, 2357, 2351), (-5, 3, -2, 4, -3, 0, 4, -3, 2, -4, 5)):
    if ch != ' ': A(T(P(f'M-9 6q9 -4 18 0q-2 {R.uniform(14, 26):.0f} -8 {R.uniform(16, 30):.0f}q-8 -6 -10 -24Z', '#7cc04a', 1, .8) + text(ch, 0, 0, 66, '#c9ec8f', 'Titan One', stroke='#123a45', sw=13), x, y, 1, r))
# hero
A(glow(900, 2180, 230, '#ffe9a0', .55)); A(P(C([(730, 2368), (790, 2338), (900, 2326), (1010, 2338), (1070, 2368), (1010, 2392), (900, 2398), (790, 2392)]), '#3f8f62', 4, 2.4)); tuft(745, 800, 2362, '#58ab5e', 4); tuft(1000, 1056, 2362, '#58ab5e', 4)
put(kid(0, 0, e='joy', ra=[(32, -106), (44, -140)], la=[(-36, -78), (-20, -58)], capew=26), 900, 2368, 1.92)
A(P(C([(1010, 2052), (1040, 2030), (1130, 2024), (1222, 2030), (1252, 2060), (1248, 2108), (1214, 2130), (1130, 2134), (1062, 2130), (1012, 2160), (1024, 2116), (1008, 2092)], k=6.5), '#fffaf0', 4, 2, False)); A(text("Let's GO!", 1130, 2097, 50, '#d3263a', 'Grandstander900'))
for _ in range(60):
    x, y = R.uniform(20, 1780), R.uniform(2130, 2345)
    if any(a < x < b and c < y < d for a, b, c, d in ((40, 530, 2130, 2262), (60, 640, 2270, 2400), (740, 1060, 2050, 2400), (1110, 1735, 2130, 2262), (1000, 1260, 2020, 2170), (1420, 1570, 2260, 2400))): continue
    A(glow(x, y, 15, '#fff29a', .85)); A(F(el(x, y, 2.6), '#fffbd0'))
# ---------- things in the sky ----------
def balloon(c1, c2):
    s = L('M-26 -52L-15 0M26 -52L15 0M0 -48V0', '#8a5636', 2.2) + P(C([(0, -190), (62, -164), (76, -108), (32, -52), (-32, -52), (-76, -108), (-62, -164)]), c1, 3) + P(C([(0, -190), (34, -160), (40, -108), (17, -52), (-17, -52), (-40, -108), (-34, -160)]), c2, 1) + P(C([(0, -190), (11, -160), (13, -108), (6, -52), (-6, -52), (-13, -108), (-11, -160)]), c1, 1)
    return s + P(rr(-20, -4, 40, 30, 6), '#c08a52', 2) + S('M-18 6H18M-18 15H18', '#8a5636', 1.8)
put(balloon('#f0605c', '#ffd98a'), 205, 800, .98); put(owl(), 205, 797, .36); put(P(rr(-20, -4, 40, 30, 6), '#c08a52', 0) + S('M-18 6H18M-18 15H18', '#8a5636', 1.8), 205, 800, .98)
put(balloon('#58b7a4', '#fff3d0'), 1448, 728, .7)
put(bird(), 520, 560, 1.1); put(bird('#ffc531', False), 1290, 520, 1, True); put(bird('#f0805a'), 1370, 560, .8, True)
put(P('M-52 -12L46 -46L14 14L-4 -6Z', '#fffaf0', 2) + P('M46 -46L-4 -6L-14 22Z', '#cfd8ea', 1), 372, 470, .8, r=12); A(S('M112 560Q190 590 240 530Q280 480 330 484', '#fff6df', 3.4, .9).replace('stroke-linecap', 'stroke-dasharray="2 12" stroke-linecap'))
# ---------- title ----------
def title(s, y, size, r0, dr, xs):
    for ch, x, i in xs: A(T(text(ch, 0, 0, size, dk('#b5452f', .45), 'Titan One', stroke=dk('#b5452f', .45), sw=size*.17), x+3, y + dr*((x-900)/800)**2 + size*.05, 1, (x-900)/800*r0))
    for ch, x, i in xs: A(T(f'<g filter="url(#s2)">{text(ch, 0, 0, size, "#fff6df", "Titan One", stroke="#fff6df", sw=size*.085)}</g>' + text(ch, 0, 0, size, grad('#ffd447', '#f7941e'), 'Titan One'), x, y + dr*((x-900)/800)**2, 1, (x-900)/800*r0))
from fontTools.ttLib import TTFont
f = TTFont(os.path.dirname(os.path.abspath(__file__)) + '/../fonts/TitanOne-Regular.ttf'); cm, hm, u = f.getBestCmap(), f['hmtx'], f['head'].unitsPerEm
def place(s, size, gap):
    ws = [hm[cm[ord(c)]][0]/u*size + gap for c in s]; x = 900 - sum(ws)/2; out = []
    for i, (c, w) in enumerate(zip(s, ws)):
        if c != ' ': out.append((c, x + w/2, i))
        x += w
    return out
title('THE HIGH AGENCY', 156, 140, 7, 34, place('THE HIGH AGENCY', 140, 8)); title('QUEST', 312, 168, 5, 20, place('QUEST', 168, 10))
def ribbon(x, y, w, h, c, bow=14):
    for sg in (-1, 1): A(P(poly([(x+sg*(w/2-34), y+12), (x+sg*(w/2+58), y+22), (x+sg*(w/2+30), y+22+h*.5), (x+sg*(w/2+58), y+22+h), (x+sg*(w/2-34), y+h+10)]), dk(c, .22), 3)); A(P(poly([(x+sg*(w/2-34), y+h-2), (x+sg*w/2, y+h-6), (x+sg*(w/2-34), y+h+11)]), dk(c, .5), 0, 0))
    A(P(f'M{x-w/2} {y}Q{x} {y-bow} {x+w/2} {y}V{y+h}Q{x} {y+h-bow} {x-w/2} {y+h}Z', c, 4, 2.2))
ribbon(900, 342, 1060, 56, '#fff3d6', 12)
A(f'<text x="900" y="374" font-family="Grandstander900" font-size="33" text-anchor="middle" fill="#2a1f4a">Find your way from <tspan fill="#2f7d3a">STUCK</tspan> to <tspan fill="#c8265a">DOING</tspan>, one brave step at a time!</text>')
ribbon(900, 640, 640, 66, '#ee4f55', 12); A(text('I can make things happen.', 900, 679, 42, '#fffaf0', 'Grandstander900', stroke='#8f1f35', sw=6))
A(P(wob(790, 716, 220, 40, 2, 4), '#ffc531', 3, 2)); A(text('DO-IT CASTLE', 900, 746, 28, '#3a2230', 'Titan One'))
# ---------- papercut frame of leaves ----------
for x, y, h, r, c, k in ((-14, 2330, 120, 24, '#2a7d62', .8), (1814, 2330, 120, -24, '#2a7d62', .8), (-14, 60, 130, 118, '#2f8068', 1), (30, -14, 120, 160, '#3f9a78', 1), (1814, 60, 130, -118, '#2f8068', 1), (1770, -14, 120, -160, '#3f9a78', 1)): put(sprig(h, c, 6, 14, 15), x, y, 1.1*k, r=r)
cr = 'Inspired by “High Agency” by George Mack · highagency.com'
A(text(cr, 1786, 2388, 19.5, '#e9f7e4', 'Nunito900', 'end', stroke='#0f3540', sw=5)); A(text('After “The High Agency Quest Map” by webski101 · CC BY 4.0', 14, 2388, 15.5, '#cfe9dc', 'Nunito700', 'start', stroke='#0f3540', sw=4))
svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-B} {-B} {W+2*B} {H+2*B}" width="18.25in" height="24.25in"><defs>{"".join(defs)}{filters()}</defs>{"".join(x for x in o if x)}</svg>'
open(os.path.dirname(os.path.abspath(__file__)) + '/../out/poster.src.svg', 'w').write(svg); print(len(svg), len(defs))
