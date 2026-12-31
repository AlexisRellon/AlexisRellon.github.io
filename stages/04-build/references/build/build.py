import sys, os, base64, io
from PIL import Image
root = sys.argv[1]

# 8x8 Bayer
def bayer(n):
    if n == 1: return [[0]]
    m = bayer(n // 2); s = n // 2
    return [[4 * m[y % s][x % s] + [[0, 2], [3, 1]][y // s][x // s] for x in range(n)] for y in range(n)]
B = bayer(8)
W, H = 640, 400
im = Image.new('LA', (W, H), (0, 0))
px = im.load()
for y in range(H):
    for x in range(W):
        v = (1 - x / W) ** 1.6 * 0.85 + (1 - y / H) * 0.15
        v *= 0.75 + 0.25 * ((x * 7 + y * 3) % 13) / 13
        if v > (B[y % 8][x % 8] + .5) / 64:
            px[x, y] = (255, 255)
buf = io.BytesIO(); im.convert('RGBA').save(buf, 'WEBP', lossless=True, quality=100, method=6)
bgmask = base64.b64encode(buf.getvalue()).decode()
print('bg mask', len(buf.getvalue()) // 1024, 'KB')

def b64(p): return base64.b64encode(open(root + '/' + p, 'rb').read()).decode()
def w64(p, q=82, lossless=False):
    i = Image.open(root + '/' + p); i = i.convert('RGBA' if (i.mode in ('RGBA','LA','P') ) else 'RGB')
    o = io.BytesIO(); i.save(o, 'WEBP', quality=q, lossless=lossless, method=6); return base64.b64encode(o.getvalue()).decode()
def icon(n):
    i = Image.open(f'{root}/shared/icons/{n}.png').convert('RGBA'); i.thumbnail((88, 88), Image.LANCZOS); c = Image.new('RGBA', (96, 96), (255, 255, 255, 255)); c.paste(i, ((96 - i.width) // 2, (96 - i.height) // 2), i); i = c
    o = io.BytesIO(); i.save(o, 'WEBP', quality=85); return base64.b64encode(o.getvalue()).decode()

def favicon():
    i = Image.open(root + '/shared/web/portrait-mono.webp').convert('RGBA'); bb = i.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox() or (0, 0, i.width, i.height)
    w = bb[2] - bb[0]; i = i.crop((bb[0], bb[1], bb[2], min(bb[1] + w, i.height))).resize((96, 96), Image.LANCZOS)
    c = Image.new('RGBA', (96, 96), (10, 10, 10, 255)); c.alpha_composite(i)
    o = io.BytesIO(); c.convert('RGB').save(o, 'WEBP', quality=88); return base64.b64encode(o.getvalue()).decode()
def fav_png(sz):  # exception to the all-WebP rule: browsers/iOS need PNG for favicon + touch icon
    i = Image.open(root + '/shared/web/portrait-mono.webp').convert('RGBA'); bb = i.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox() or (0, 0, i.width, i.height)
    w = bb[2] - bb[0]; i = i.crop((bb[0], bb[1], bb[2], min(bb[1] + w, i.height))).resize((sz, sz), Image.LANCZOS)
    c = Image.new('RGBA', (sz, sz), (10, 10, 10, 255)); c.alpha_composite(i)
    o = io.BytesIO(); c.convert('RGB').save(o, 'PNG', optimize=True); return base64.b64encode(o.getvalue()).decode()
src = open(root + '/stages/04-build/references/portfolio.src.html', encoding='utf8').read()
for k, p in {'SORA': 'stages/04-build/references/fonts/sora-700.woff2', 'INTER': 'stages/04-build/references/fonts/inter-400.woff2',
             'LOGO': 'shared/Logo.png', 'LOGOW': 'shared/Logo-white.png', 'PORT': 'shared/web/portrait-mono.webp',
             'AGAILA': 'shared/web/agaila.jpg', 'ASIP': 'shared/web/asip.jpg', 'AECR': 'shared/web/aecreatives.jpg', 'MYCCS': 'shared/web/myccs.png'}.items():
    src = src.replace('{{' + k + '}}', w64(p, 85, lossless=(k in ('LOGO', 'LOGOW'))) if p.endswith(('.png', '.jpg')) else b64(p))
for k, n in {'AGAILA': 'agaila', 'ASIP': 'asip', 'AECR': 'aecr', 'NOAH': 'noah', 'LPU': 'lpu', 'MYCCS': 'myccs', 'JUNKHOP': 'junkhop'}.items():
    src = src.replace('{{IC_' + k + '}}', icon(n))
def certimg(n):
    i = Image.open(f'{root}/shared/certs/{n}.png').convert('RGB')
    o = io.BytesIO(); i.save(o, 'WEBP', quality=78); return base64.b64encode(o.getvalue()).decode()
for k in ['sololearn-php', 'sololearn-js', 'sololearn-css', 'sololearn-html', 'sap-business-one']:
    src = src.replace('{{CERT_' + k.split('-')[-1].upper() + '}}', certimg(k))
PAY = {}
def creative():
    import json, html as H
    man = json.load(open(root + '/shared/creative/creative.json', encoding='utf8'))
    feat = ['asip-poster', 'kabuddy-logo', 'from-afar', 'sata-sip-and-play', 'ccs-logo-main', 'moon-sets-sun-rise']
    man.sort(key=lambda m: feat.index(m['slug']) if m['slug'] in feat else 99)
    out = []
    for m in man:
        d = base64.b64encode(open(root + '/shared/creative/web/' + m['slug'] + '.webp', 'rb').read()).decode()
        PAY[m['slug']] = 'data:image/webp;base64,' + d
        t = H.escape(m['title'], quote=True); n = H.escape(m['note'], quote=True)
        out.append('<button type="button" class="cw" data-c="%s" data-t="%s" data-note="%s" aria-label="View %s"><img data-i="%s" width="%d" height="%d" alt="%s – %s" loading="lazy" decoding="async" fetchpriority="low" draggable="false"><span class="cap">%s</span></button>' % (m['cat'], t, n, t, m['slug'], m['w'], m['h'], t, n, t))
    return ''.join(out)
src = src.replace('{{CREATIVE_GRID}}', creative())
import json as _j
src = src.replace('</body>', '<script>(()=>{const M=' + _j.dumps(PAY) + ';document.querySelectorAll("img[data-i]").forEach(i=>{i.src=M[i.dataset.i]})})()</script>\n</body>')
import glob
for i, p in enumerate(sorted(glob.glob(root + '/shared/web/myccs/*.webp')), 1):
    src = src.replace('{{MYCCS_%d}}' % i, base64.b64encode(open(p, 'rb').read()).decode())
src = src.replace('{{FAVICON}}', favicon())
for _s in (32, 180, 192):
    src = src.replace('{{FAV%d}}' % _s, fav_png(_s))
src = src.replace('data:image/webp;base64,', 'data:image/webp;base64,')

tone = (':root{--bg:#f2f2f2;--surface:#f2f2f2;--text:#0a0a0a;--muted:#555;--accent:#0a0a0a;--border:#55555555;--cta:#0a0a0a;--cta-t:#f2f2f2;--ok:#0a0a0a;--scrim:#f2f2f2cc}'
        '[data-theme=dark]{--bg:#0a0a0a;--surface:#0e0e0e;--text:#f0f0f0;--muted:#9a9a9a;--accent:#fff;--border:#9a9a9a55;--cta:#f0f0f0;--cta-t:#0a0a0a;--ok:#fff;--scrim:#0a0a0acc}')
css = tone + '''
.hero{grid-template-columns:230px 1fr!important}.avatar{background:color-mix(in srgb,var(--text) 7%,var(--bg));border:0;border-radius:22px 22px 115px 115px;width:230px;height:290px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 16%,#000 84%,transparent),linear-gradient(#000,#000),radial-gradient(ellipse 58% 70% at 50% 30%,#000 38%,transparent 100%);-webkit-mask-composite:source-in,source-over;mask-image:linear-gradient(90deg,transparent,#000 16%,#000 84%,transparent),linear-gradient(#000,#000),radial-gradient(ellipse 58% 70% at 50% 30%,#000 38%,transparent 100%);mask-composite:intersect,add;-webkit-mask-size:100% 100%,100% 48%,100% 100%;mask-size:100% 100%,100% 48%,100% 100%;-webkit-mask-position:0 0,0 0,0 0;mask-position:0 0,0 0,0 0;-webkit-mask-repeat:no-repeat;mask-repeat:no-repeat}.avatar::after{display:none}.avatar img{object-fit:cover;object-position:50% 8%;background:transparent}@media(max-width:560px){.hero{grid-template-columns:1fr!important}}
.car{-webkit-mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent);mask-image:linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:-1;background:var(--text);opacity:.11;-webkit-mask:url(data:image/webp;base64,''' + bgmask + ''') center/cover;mask:url(data:image/webp;base64,''' + bgmask + ''') center/cover;image-rendering:pixelated}
.card,.empty,#pal>div{border-radius:14px}.pill,.ghost,.kb,#tt{border-radius:999px}
h1{letter-spacing:-.05em}.hero h1{font-size:clamp(2.2rem,6vw,3.2rem)}.label{text-transform:uppercase;letter-spacing:.12em;font-size:.75rem}
.card:hover{transform:none;box-shadow:none}.avail::before{background:var(--accent)}
/* nav groups */
aside nav{gap:0}.ng{display:flex;flex-direction:column;gap:.15rem;padding:.9rem 0;border-top:1px solid var(--border)}.ng:first-child{border-top:0;padding-top:0}
.ng-t{font:.75rem var(--m);text-transform:uppercase;letter-spacing:.14em;color:var(--muted);opacity:.8;margin-bottom:.35rem}
aside nav a{display:flex;align-items:center;gap:.65rem;min-height:32px}aside nav a svg{flex:none;opacity:.8}aside nav a.on::before{content:none}aside nav a.on svg{opacity:1;color:var(--accent)}
.note{display:inline-flex;align-items:center;gap:.4rem}#tt{display:grid;place-items:center}
@media(max-width:900px){.ng{flex-direction:row;flex-wrap:wrap;padding:0;border:0;gap:.2rem .8rem}.ng-t{display:none}aside nav{gap:.2rem .8rem}aside nav a span{display:none}aside nav a{min-width:36px;justify-content:center}}
/* project cards */
.car{height:330px}.slide{width:min(380px,82%);padding:1.3rem;border-radius:18px;background:var(--surface);cursor:pointer}
.slide .bd{display:inline-block;font:.75rem var(--m);background:var(--text);color:var(--bg);border-radius:999px;padding:.15rem .8rem;letter-spacing:.02em}
.slide .hd{display:flex;align-items:center;gap:.9rem;margin:1.1rem 0 .7rem}.slide .hd h3{font:700 1.2rem var(--m);letter-spacing:-.02em}
.ic{width:52px;height:52px;border-radius:12px;object-fit:cover;flex:none;display:grid;place-items:center}.ic.t{background:var(--text);color:var(--bg);font:700 1.1rem var(--h)}.ic.big{width:88px;height:88px;border-radius:20px;font-size:1.8rem}
.slide p{color:var(--muted);font-size:.95rem;min-height:3.1em}.slide .ft{display:flex;justify-content:space-between;align-items:center;margin-top:1.1rem;font:.78rem var(--m)}
.slide .links{margin:0;display:flex;gap:1rem}.pvh{color:var(--muted);opacity:0;transition:opacity .2s}.slide.act:hover .pvh,.slide.act:focus-within .pvh{opacity:1}
.slide:not(.act)>:not(.bd){opacity:.5}
/* preview: notch -> mini browser */
.pv{position:fixed;inset:0;z-index:90}.pv-bg{position:absolute;inset:0;background:var(--scrim);opacity:0;transition:opacity .45s}
.pv-n{position:absolute;left:50%;top:0;width:190px;height:38px;transform:translate(-50%,-110%);background:var(--bg);color:var(--text);border:1px solid var(--border);border-top:0;border-radius:0 0 22px 22px;overflow:hidden;box-shadow:0 20px 60px -20px #000;transition:transform .4s cubic-bezier(.5,0,.8,.4)}
.pv-n.s1{transform:translate(-50%,0);transition:all .55s cubic-bezier(.34,1.45,.64,1)}
.pv-n.s2{top:50%;width:min(900px,94vw);height:min(600px,84vh);transform:translate(-50%,-50%);border-top:1px solid var(--border);border-radius:20px;transition:all .7s cubic-bezier(.22,1,.36,1)}
.pv-top{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;gap:.55rem;font:.8rem var(--m);transition:opacity .2s}.pv-top .ic{width:20px;height:20px;border-radius:5px;font-size:.55rem}
.pv-n.s2 .pv-top{opacity:0;pointer-events:none}
.pv-body{position:absolute;inset:0;display:flex;flex-direction:column;opacity:0;transition:opacity .25s}.pv-n.s2 .pv-body{opacity:1;transition:opacity .4s .3s}
.pv-bar{display:flex;align-items:center;gap:.6rem;padding:.6rem .8rem;border-bottom:1px solid var(--border);background:var(--surface)}
.pv-dots{display:flex;gap:6px}.pv-dots i{width:10px;height:10px;border-radius:50%;background:var(--border)}
.pv-url{flex:1;min-width:0;text-align:center;font:.78rem var(--m);color:var(--muted);background:var(--bg);border:1px solid var(--border);border-radius:999px;padding:.3rem .8rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pv-b{font:.75rem var(--m);color:var(--text);background:none;border:1px solid var(--border);border-radius:999px;padding:.35rem .8rem;min-height:36px;cursor:pointer;text-decoration:none;display:inline-flex;align-items:center}.pv-b:hover{border-color:var(--accent)}
.pv-view{position:relative;flex:1;overflow:auto;background:var(--bg)}.pv-t{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.pv-img{display:block;width:100%;height:auto}.pv-if{position:absolute;inset:0;width:100%;height:100%;border:0;background:#fff}
.pv-card{max-width:460px;margin:12% auto 0;padding:0 1.5rem;text-align:center}.pv-card .ic{margin:0 auto 1.2rem}.pv-card h3{font:700 1.5rem var(--m);margin-bottom:.6rem}.pv-card p{color:var(--muted)}
'''
css += open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'theme.css'), encoding='utf8').read()
src = src.replace('{{THEME_CSS}}', '').replace('</style>', css + '</style>', 1)
src = src.replace('{{DEF}}', 'dark').replace('{{KEY}}', 'mono').replace('{{FX}}', 'mask')
open(root + '/stages/04-build/output/portfolio.html', 'w', encoding='utf8').write(src)
print(len(src) // 1024, 'KB unreplaced:', '{{' in src)
