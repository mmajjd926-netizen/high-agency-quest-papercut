"""Open Graph card 1200x630 (rendered from the poster's own scene) """
import os, base64, io, sys
from PIL import Image
h = os.path.dirname(os.path.abspath(__file__)); f = h + '/../docs/files/'
full = Image.open(f + 'claim.png').convert('RGB')
def uri(im): b = io.BytesIO(); im.save(b, 'JPEG', quality=93); return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
bg = full.crop((0, 380, 1800, 1325)).resize((1200, 630), Image.LANCZOS); po = full.resize((435, 580), Image.LANCZOS)
po2 = full.resize((870, 1160), Image.LANCZOS)
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="1200" height="630"><defs><filter id="s" x="-20%" y="-20%" width="150%" height="150%"><feDropShadow dx="6" dy="12" stdDeviation="13" flood-color="#1b1440" flood-opacity=".6"/></filter><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#27477f"/><stop offset=".6" stop-color="#3d86b4"/><stop offset="1" stop-color="#86c6c1"/></linearGradient><linearGradient id="t" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd447"/><stop offset="1" stop-color="#f7941e"/></linearGradient></defs>
<rect width="1200" height="630" fill="url(#g)"/><g stroke-linejoin="round" text-anchor="middle" font-family="Titan One">''' + ''.join(f'<text x="{x+dx}" y="{y+dy}" font-size="{z}" fill="{c}" stroke="{c if w else "none"}" stroke-width="{w}">{s}</text>' for s, x, y, z in (('THE HIGH AGENCY', 352, 170, 66), ('QUEST', 352, 300, 128)) for dx, dy, c, w in ((3, 6, '#5a1f2a', z*.17), (0, 0, '#fff6df', z*.09), (0, 0, 'url(#t)', 0))) + f'''</g>
<g filter="url(#s)"><rect x="82" y="346" width="540" height="62" fill="#fff3d6"/></g><text x="352" y="387" font-family="Grandstander900" font-size="29" text-anchor="middle" fill="#2a1f4a">Free 18×24 poster for kids: print it!</text>
<g filter="url(#s)"><rect x="152" y="450" width="400" height="66" rx="14" fill="#ee4f55"/></g><text x="352" y="493" font-family="Grandstander900" font-size="31" text-anchor="middle" fill="#fffaf0">poidh bounty #1650</text>
<g transform="rotate(3 930 315)" filter="url(#s)"><rect x="702" y="15" width="455" height="600" fill="#fffaf0"/><image x="712" y="25" width="435" height="580" xlink:href="{uri(po2)}"/></g></svg>'''
open(h + '/../out/og.svg', 'w').write(svg)
