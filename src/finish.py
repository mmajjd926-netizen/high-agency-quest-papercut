"""Print files: paper grain on the render, 300 DPI PNGs, a PDF with bleed and trim boxes, web previews."""
import sys, os, io, zlib, numpy as np
from PIL import Image, PngImagePlugin
from scipy.ndimage import gaussian_filter, zoom
Image.MAX_IMAGE_PIXELS = None
O, D = sys.argv[1], sys.argv[2]; os.makedirs(D, exist_ok=True)
a = np.asarray(Image.open(O).convert('RGB')).astype(np.float32); h, w = a.shape[:2]; assert (w, h) == (5475, 7275)
g = np.random.default_rng(5)
f = lambda s, k: (lambda z: z/z.std())(gaussian_filter(g.standard_normal((h//k + 4, w//k + 4)).astype(np.float32), s))
def up(z, k): return zoom(z, k, order=1)[:h, :w]
fib = up(f((.7, 4), 3), 3) + up(f((4, .7), 3), 3); mott = up(f(6, 6), 6)   # crossed fibres + slow mottling
a *= (1 + .0085*fib + .010*mott)[..., None]
yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); v = np.clip(np.hypot((xx - w/2)/(w*.75), (yy - h*.48)/(h*.72)) - .55, 0, 1); a *= (1 - .22*v)[..., None]   # soft vignette
im = Image.fromarray(np.clip(a + .5, 0, 255).astype(np.uint8)); srgb = None
t = im.crop((37, 37, 5437, 7237))   # exact 18x24 in
import multiprocessing as mp
def png(k): (im if k else t).save(f'{D}/high-agency-quest-papercut_18x24_{"bleed_" if k else ""}300dpi.png', dpi=(300, 300), compress_level=4)
ps = [mp.get_context('fork').Process(target=png, args=(k,)) for k in (0, 1)]; [p.start() for p in ps]
b = io.BytesIO(); im.save(b, 'JPEG', quality=95, subsampling=0, dpi=(300, 300)); j = b.getvalue()
W, H, B = 18.25*72, 24.25*72, 9
c = f'q {W} 0 0 {H} 0 0 cm /I Do Q'.encode()
ob = [b'<</Type/Catalog/Pages 2 0 R>>', b'<</Type/Pages/Kids[3 0 R]/Count 1>>',
 f'<</Type/Page/Parent 2 0 R/MediaBox[0 0 {W} {H}]/BleedBox[0 0 {W} {H}]/TrimBox[{B} {B} {W-B} {H-B}]/Resources<</XObject<</I 5 0 R>>>>/Contents 4 0 R>>'.encode(),
 b'<</Length %d>>stream\n%s\nendstream' % (len(c), c), b'<</Type/XObject/Subtype/Image/Width %d/Height %d/ColorSpace/DeviceRGB/BitsPerComponent 8/Filter/DCTDecode/Length %d>>stream\n' % (w, h, len(j)) + j + b'\nendstream',
 b'<</Title(The High Agency Quest, cut-paper edition)/Subject(18x24 in poster with 0.125 in bleed. CC BY 4.0)>>']
out = b'%PDF-1.6\n%\xe2\xe3\xcf\xd3\n'; pos = []
for i, x in enumerate(ob, 1): pos.append(len(out)); out += b'%d 0 obj' % i + x + b'\nendobj\n'
q = len(out); out += b'xref\n0 %d\n0000000000 65535 f \n' % (len(ob)+1) + b''.join(b'%010d 00000 n \n' % p for p in pos) + b'trailer<</Size %d/Root 1 0 R/Info 6 0 R>>\nstartxref\n%d\n%%%%EOF\n' % (len(ob)+1, q)
open(f'{D}/high-agency-quest-papercut_18x24_bleed.pdf', 'wb').write(out)
t.resize((1500, 2000), Image.LANCZOS).save(f'{D}/preview.jpg', quality=90)
t.resize((1800, 2400), Image.LANCZOS).save(f'{D}/claim.png')
for n, (x, y, W2, H2) in {'step1': (100, 5130, 1720, 1250), 'step2': (3640, 4590, 1720, 1210), 'step3': (100, 3990, 1720, 1210), 'step4': (3640, 3390, 1720, 1210), 'step5': (100, 2800, 1720, 1200), 'step6': (3640, 2020, 1720, 1370), 'hero': (1500, 6000, 2500, 1180)}.items(): t.crop((x, y, x+W2, y+H2)).resize((900, round(900*H2/W2)), Image.LANCZOS).save(f'{D}/{n}.jpg', quality=86)
[p.join() for p in ps]; assert all(p.exitcode == 0 for p in ps)
for f_ in sorted(os.listdir(D)): print(f_, os.path.getsize(f'{D}/{f_}')//1024, 'KB')
