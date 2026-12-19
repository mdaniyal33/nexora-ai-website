"""Nexora photo post: full-background photo + brand overlay, 1080x1350.
Usage: python3 make_photo_post.py BG.jpg OUT.jpg "Headline line 1" "Headline line 2" "Benefit · Benefit · Benefit" [--orange WORD]
Line 2 is mint; --orange colors one word of line 2 orange. Run from anywhere; needs playwright + chromium.
Optional (2026-12-19 refresh): --eyebrow "AFTER HOURS" (small orange label above the headline),
--chips "24/7 answers|Jobs booked|Text summary" (rounded benefit chips above the footer; the footer then shows
--tagline on the left instead of the benefits line). Without these options the output is the approved layout."""
import argparse, base64, html, os, pathlib, shutil, tempfile
from playwright.sync_api import sync_playwright
here = pathlib.Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('bg'); ap.add_argument('out'); ap.add_argument('line1'); ap.add_argument('line2'); ap.add_argument('bottom')
ap.add_argument('--orange', default=''); ap.add_argument('--size', default='66')
ap.add_argument('--eyebrow', default=''); ap.add_argument('--chips', default=''); ap.add_argument('--tagline', default='AI automation for small businesses')
a = ap.parse_args()
logo = (here.parent / 'blog' / 'logo.b64').read_text().strip()
tmp = pathlib.Path(tempfile.mkdtemp())
shutil.copy(a.bg, tmp / 'bg.jpg')
for f in ('inter-tight.woff2', 'inter.woff2'): shutil.copy(here / 'fonts' / f, tmp / f)
l2 = html.escape(a.line2)
if a.orange and a.orange in a.line2:
    l2 = l2.replace(html.escape(a.orange), f'<span class="o">{html.escape(a.orange)}</span>', 1)
bottom = '<span class="d">·</span>'.join(html.escape(p.strip()) for p in a.bottom.split('·'))
chips = ''.join(f'<span class="chip">{html.escape(c.strip())}</span>' for c in a.chips.split('|') if c.strip())
eyebrow = f'<div class="eye">{html.escape(a.eyebrow)}</div>' if a.eyebrow else ''
foot_left = f'<span class="tag">{html.escape(a.tagline)}</span>' if chips else f'<span>{bottom}</span>'
h1top = 214 if a.eyebrow else 166
page = f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:'IT';src:url(inter-tight.woff2);font-weight:100 900}}
@font-face{{font-family:'IN';src:url(inter.woff2);font-weight:100 900}}
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{position:relative;font-family:IN;color:#fff;background:#0B1A14 url(bg.jpg) center/cover no-repeat}}
.ov{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,12,.88) 0%,rgba(6,16,12,.62) 22%,rgba(6,16,12,.18) 40%,rgba(6,16,12,0) 55%,rgba(6,16,12,0) 70%,rgba(6,16,12,.55) 86%,rgba(6,16,12,.9) 100%)}}
.brand{{position:absolute;left:72px;top:66px;display:flex;align-items:center;gap:16px;font-family:IT;font-weight:600;font-size:30px}}
.brand img{{width:62px;height:62px;border-radius:50%;box-shadow:0 0 0 2px rgba(255,255,255,.15)}} .brand b{{color:#8EF0C5;font-weight:600}}
h1{{position:absolute;left:72px;right:60px;top:{h1top}px;font-family:IT;font-weight:800;font-size:{a.size}px;line-height:1.04;letter-spacing:-.035em;text-shadow:0 2px 24px rgba(0,0,0,.35)}}
h1 .l{{display:block}} h1 .m{{color:#8EF0C5}} h1 .o{{color:#FF7A3D}}
.foot{{position:absolute;left:72px;right:72px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-size:27px;font-weight:500}}
.foot .d{{color:#FF7A3D;margin:0 10px}} .url{{color:#8EF0C5;font-weight:600}}
.eye{{position:absolute;left:74px;top:166px;font-size:24px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#FF7A3D;text-shadow:0 1px 10px rgba(0,0,0,.4)}}
.chips{{position:absolute;left:72px;right:72px;bottom:128px;display:flex;flex-wrap:wrap;gap:12px}}
.chip{{padding:12px 22px;border-radius:999px;background:rgba(8,19,15,.62);border:1px solid rgba(142,240,197,.45);font-size:25px;font-weight:600;color:#fff;backdrop-filter:blur(6px)}}
.tag{{color:rgba(255,255,255,.82);font-size:24px}}
</style></head><body><div class="ov"></div>
<div class="brand"><img src="data:image/png;base64,{logo}"><span>Nexora <b>Studios</b></span></div>
{eyebrow}<h1><span class="l">{html.escape(a.line1)}</span><span class="l m">{l2}</span></h1>
{f'<div class="chips">{chips}</div>' if chips else ''}<div class="foot">{foot_left}<span class="url">ai.nexorastudios.me</span></div></body></html>'''
(tmp / 'p.html').write_text(page)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    pg.goto((tmp / 'p.html').as_uri()); pg.wait_for_timeout(700)
    over = pg.evaluate("[...document.querySelectorAll('h1 .l,.foot,.chips')].filter(e=>e.getBoundingClientRect().right>1020).length")
    pg.screenshot(path=a.out, type='jpeg', quality=93); b.close()
print('saved', a.out, '| WARNING: text too wide, shorten it or lower --size' if over else '| layout ok')
