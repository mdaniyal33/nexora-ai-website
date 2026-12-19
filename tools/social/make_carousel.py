"""Nexora carousel: photo-led cover + numbered content slides + CTA slide, 1080x1350 (4:5).
Usage: python3 tools/social/make_carousel.py spec.json OUT_DIR
Writes OUT_DIR/slide-01.jpg ... (Facebook / Instagram) and OUT_DIR/carousel.pdf (LinkedIn document post).
In any text, *word* is orange. Spec example: tools/social/carousel/example-lead-leaks.json
Spec:
  cover: {bg, focus?("center 40%"), l1, l2 (mint), sub}
  slides: [{kicker, title, rows: [[label, text], ...]}]   3-6 slides, rows 1-3, labels alternate orange/mint
  end: {bg?, l1, l2 (mint), text, cta, url?}
Needs playwright + chromium + Pillow. Check every slide image before using it."""
import html, json, pathlib, re, shutil, sys, tempfile
from PIL import Image
from playwright.sync_api import sync_playwright

here = pathlib.Path(__file__).resolve().parent
spec_path, out = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
spec = json.loads(spec_path.read_text())
out.mkdir(parents=True, exist_ok=True)
logo = (here.parent / 'blog' / 'logo.b64').read_text().strip()
tmp = pathlib.Path(tempfile.mkdtemp())
for f in ('inter-tight.woff2', 'inter.woff2'): shutil.copy(here / 'fonts' / f, tmp / f)

def t(s):  # escape, then *word* -> orange
    s = re.sub(r'(?<=\w)-(?=\w)', '\u2011', s)  # no line break inside hyphenated words
    return re.sub(r'\*(.+?)\*', r'<span class="o">\1</span>', html.escape(s))

def bgfile(p, name):
    p = pathlib.Path(p);  p = p if p.is_absolute() else spec_path.parent / p
    shutil.copy(p, tmp / name);  return name

n = len(spec['slides']) + 2
CSS = '''@font-face{font-family:IT;src:url(inter-tight.woff2);font-weight:100 900}
@font-face{font-family:IN;src:url(inter.woff2);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box} html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;font-family:IN;color:#fff;background:#08130F}
.o{color:#FF7A3D} .m{color:#8EF0C5}
.photo{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.brand{position:absolute;left:72px;top:66px;display:flex;align-items:center;gap:16px;font-family:IT;font-weight:600;font-size:30px;z-index:3}
.brand img{width:62px;height:62px;border-radius:50%;box-shadow:0 0 0 2px rgba(255,255,255,.15)} .brand b{color:#8EF0C5;font-weight:600}
.count{position:absolute;right:72px;top:82px;font-size:26px;font-weight:600;color:rgba(255,255,255,.6);letter-spacing:.06em;z-index:3}
.foot{position:absolute;left:72px;right:72px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-size:26px;font-weight:600;z-index:3}
.bar{display:flex;gap:8px} .bar i{display:block;width:34px;height:6px;border-radius:3px;background:rgba(255,255,255,.22)} .bar i.on{background:#8EF0C5}
.swipe{color:#8EF0C5} .url{color:#8EF0C5}
.dark{position:absolute;inset:0;background:radial-gradient(900px 700px at 85% 8%,rgba(46,140,98,.28),transparent 60%),radial-gradient(700px 600px at 0% 100%,rgba(255,122,61,.10),transparent 60%),linear-gradient(160deg,#0E241B 0%,#08130F 70%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(142,240,197,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(142,240,197,.05) 1px,transparent 1px);background-size:54px 54px;-webkit-mask-image:linear-gradient(180deg,#000,transparent 75%)}
.num{position:absolute;right:40px;top:160px;font-family:IT;font-weight:800;font-size:420px;line-height:1;color:transparent;-webkit-text-stroke:2px rgba(142,240,197,.16);letter-spacing:-.05em}
.kick{position:absolute;left:72px;top:270px;font-size:26px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#FF7A3D}
h2{position:absolute;left:72px;right:90px;top:322px;font-family:IT;font-weight:800;font-size:84px;line-height:1.03;letter-spacing:-.035em}
.rows{position:absolute;left:72px;right:72px;top:620px;bottom:150px;display:flex;flex-direction:column;justify-content:center;gap:32px}
.row{background:rgba(255,255,255,.05);border:1px solid rgba(142,240,197,.16);border-radius:24px;padding:38px 40px}
.row b{display:block;font-size:24px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;margin-bottom:10px}
.row:nth-child(odd) b{color:#FF7A3D} .row:nth-child(even) b{color:#8EF0C5}
.row p{font-size:40px;line-height:1.3;color:rgba(255,255,255,.92)}
.ovc{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,12,.9) 0%,rgba(6,16,12,.66) 26%,rgba(6,16,12,.2) 46%,rgba(6,16,12,0) 58%,rgba(6,16,12,.25) 72%,rgba(6,16,12,.92) 100%)}
h1{position:absolute;left:72px;right:60px;top:166px;font-family:IT;font-weight:800;font-size:78px;line-height:1.03;letter-spacing:-.035em;text-shadow:0 2px 24px rgba(0,0,0,.35)}
h1 span.l{display:block}
.sub{position:absolute;left:72px;right:72px;bottom:140px;font-size:36px;font-weight:600;line-height:1.3;text-shadow:0 2px 16px rgba(0,0,0,.5)}
.ove{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,12,.55) 0%,rgba(6,16,12,.82) 40%,rgba(6,16,12,.95) 100%)}
.endtext{position:absolute;left:72px;right:90px;top:560px;font-size:40px;line-height:1.4;color:rgba(255,255,255,.9)}
.cta{position:absolute;left:72px;top:850px;display:inline-block;background:#FF7A3D;color:#08130F;font-family:IT;font-weight:800;font-size:38px;padding:26px 44px;border-radius:999px}
.ctaurl{position:absolute;left:72px;top:975px;font-size:32px;font-weight:600;color:#8EF0C5}
'''

def page(body, i, last_label):
    bar = ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n))
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}
<div class="brand"><img src="data:image/png;base64,{logo}"><span>Nexora <b>Studios</b></span></div>
<div class="count">{i+1:02d} / {n:02d}</div>
<div class="foot"><div class="bar">{bar}</div><span class="{'url' if i == n-1 else 'swipe'}">{last_label}</span></div></body></html>'''

c = spec['cover']
pages = [page(f'''<div class="photo" style="background-image:url({bgfile(c['bg'],'c.jpg')});background-position:{c.get('focus','center')}"></div><div class="ovc"></div>
<h1><span class="l">{t(c['l1'])}</span><span class="l m">{t(c['l2'])}</span></h1><div class="sub">{t(c['sub'])}</div>''', 0, 'Swipe &rarr;')]
for k, s in enumerate(spec['slides'], 1):
    rows = ''.join(f'<div class="row"><b>{t(a)}</b><p>{t(b)}</p></div>' for a, b in s['rows'])
    pages.append(page(f'''<div class="dark"></div><div class="grid"></div><div class="num">{k}</div>
<div class="kick">{t(s['kicker'])}</div><h2>{t(s['title'])}</h2><div class="rows">{rows}</div>''', k, 'Swipe &rarr;'))
e = spec['end']
ebg = (f'<div class="photo" style="background-image:url({bgfile(e["bg"],"e.jpg")});background-position:{e.get("focus","center")}"></div><div class="ove"></div>'
       if e.get('bg') else '<div class="dark"></div><div class="grid"></div>')
pages.append(page(f'''{ebg}<h1 style="top:270px"><span class="l">{t(e['l1'])}</span><span class="l m">{t(e['l2'])}</span></h1>
<div class="endtext">{t(e['text'])}</div><div class="cta">{t(e['cta'])}</div><div class="ctaurl">{t(e.get('url','ai.nexorastudios.me'))}</div>''', n-1, html.escape(e.get('url', 'ai.nexorastudios.me'))))

files, warn = [], []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, h in enumerate(pages):
        (tmp / f'p{i}.html').write_text(h); pg.goto((tmp / f'p{i}.html').as_uri()); pg.wait_for_timeout(500)
        bad = pg.evaluate("""() => { const r=[...document.querySelectorAll('h1,h2,.rows,.sub,.endtext,.cta,.ctaurl')];
          const foot=document.querySelector('.foot').getBoundingClientRect().top;
          return r.filter(e=>{const b=e.getBoundingClientRect();return b.right>1030||b.bottom>foot-20}).length}""")
        if bad: warn.append(i + 1)
        f = out / f'slide-{i+1:02d}.jpg'; pg.screenshot(path=str(f), type='jpeg', quality=93); files.append(f)
    b.close()
ims = [Image.open(f).convert('RGB') for f in files]
ims[0].save(out / 'carousel.pdf', save_all=True, append_images=ims[1:], resolution=72)
print('saved', len(files), 'slides + carousel.pdf to', out, f'| WARNING: text too long on slide(s) {warn}' if warn else '| layout ok')
