"""Nexora carousel: photo-led cover + minimal numbered problem/fix slides + photo CTA slide, 1080x1350 (4:5).
Usage: python3 tools/social/make_carousel.py spec.json OUT_DIR
Writes OUT_DIR/slide-01.jpg ... (Facebook / Instagram) and OUT_DIR/carousel.pdf (LinkedIn document post).
In any text, *word* is orange. Approved benchmark (Daniyal, 2026-12-19): tools/social/carousel/example-lead-leaks.json
Spec:
  cover: {bg, focus?("center 40%"), eyebrow, l1, l2 (mint), pill}
  slides: 3-5 items, each one of these kinds (mix them to fit the topic):
    {kind:"fix",   problem, fix, text}          numbered problem -> fix (default when kind is missing)
    {kind:"step",  title, text, label?}         numbered step / tip / sign; optional orange label above the title
    {kind:"point", label, title, text}          unnumbered idea (myth vs fact, comparisons, key points)
    {kind:"photo", bg, focus?, label, title, text}   a cinematic photo slide mid-carousel (use at most one)
    {kind:"compare", title, a_label, a_text, b_label, b_text}   before/after or option A vs option B
  Any content slide may add chips: ["24/7", "Your greeting"] (2-3 short tags shown above the footer).
  Headlines about 5 words, supporting text about 15 words at most.
  end: {bg, focus?, eyebrow, l1, l2 (mint), text, cta, url?}
Needs playwright + chromium + Pillow. Look at every slide before using it."""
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

def t(s):  # escape; no line break inside hyphenated words; *word* -> orange
    s = re.sub(r'(?<=\w)-(?=\w)', '\u2011', s)
    return re.sub(r'\*(.+?)\*', r'<span class="o">\1</span>', html.escape(s))

def bgfile(p, name):
    p = pathlib.Path(p);  p = p if p.is_absolute() else spec_path.parent / p
    shutil.copy(p, tmp / name);  return name

n = len(spec['slides']) + 2
CSS = '''@font-face{font-family:IT;src:url(inter-tight.woff2);font-weight:100 900}
@font-face{font-family:IN;src:url(inter.woff2);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box} html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;font-family:IN;color:#fff;background:#07120E}
.o{color:#FF7A3D} .m{color:#8EF0C5}
.brand{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:16px;font-family:IT;font-weight:600;font-size:30px;z-index:3}
.brand img{width:60px;height:60px;border-radius:50%;box-shadow:0 0 0 2px rgba(255,255,255,.14)} .brand b{color:#8EF0C5;font-weight:600}
.count{position:absolute;right:80px;top:90px;font-size:24px;font-weight:600;color:rgba(255,255,255,.5);letter-spacing:.08em;z-index:3}
.foot{position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:600;z-index:3}
.bar{display:flex;gap:7px} .bar i{display:block;width:28px;height:5px;border-radius:3px;background:rgba(255,255,255,.2)} .bar i.on{width:56px;background:#8EF0C5}
.swipe{color:rgba(255,255,255,.75)} .url{color:#8EF0C5}
/* content slides */
.bgc{position:absolute;inset:0;background:radial-gradient(1100px 800px at 100% 0%,rgba(46,140,98,.26),transparent 62%),radial-gradient(800px 700px at 0% 100%,rgba(255,122,61,.07),transparent 60%),linear-gradient(165deg,#0D2219 0%,#07120E 72%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(142,240,197,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(142,240,197,.035) 1px,transparent 1px);background-size:72px 72px;-webkit-mask-image:radial-gradient(900px 700px at 80% 10%,#000,transparent 75%)}
.stack{position:absolute;left:80px;right:100px;top:250px;bottom:170px;display:flex;flex-direction:column;justify-content:flex-start}
.num{font-family:IT;font-weight:700;font-size:260px;line-height:.88;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:3px #8EF0C5;opacity:.9;margin-bottom:70px}
.prob{font-family:IT;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.035em;text-wrap:balance}
.rule{width:96px;height:6px;border-radius:3px;background:#FF7A3D;margin:54px 0 44px}
.lab{font-size:26px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#FF7A3D;margin-bottom:14px}
.fix{font-family:IT;font-weight:800;font-size:80px;line-height:1.04;letter-spacing:-.03em;color:#8EF0C5;text-wrap:balance}
.txt{font-size:40px;line-height:1.38;color:rgba(255,255,255,.74);margin-top:38px;max-width:880px;text-wrap:pretty}
.ttl{font-family:IT;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.035em;text-wrap:balance}
.lab2{font-size:26px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#FF7A3D;margin-bottom:22px}
.mid{position:absolute;left:80px;right:100px;bottom:170px;text-shadow:0 2px 18px rgba(0,0,0,.6)}
.ovp{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,12,.75) 0%,rgba(6,16,12,.15) 22%,rgba(6,16,12,.2) 40%,rgba(6,16,12,.82) 62%,rgba(6,16,12,.96) 100%)}
.mid .txt{color:rgba(255,255,255,.88);text-shadow:0 2px 14px rgba(0,0,0,.5)}
.cmp{display:flex;flex-direction:column;gap:26px;margin-top:70px}
.cmp .side{padding:40px 0 40px 40px;border-left:6px solid rgba(255,255,255,.18)}
.cmp .side.b{border-left-color:#8EF0C5}
.cmp .sl{font-size:26px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.55);margin-bottom:12px}
.cmp .b .sl{color:#8EF0C5}
.cmp .st{font-family:IT;font-weight:700;font-size:64px;line-height:1.12;letter-spacing:-.02em;text-wrap:balance}
.cmp .a .st{color:rgba(255,255,255,.8)}
.chips{position:absolute;left:80px;right:80px;bottom:150px;display:flex;flex-wrap:wrap;gap:12px;z-index:3}
.chip{padding:12px 22px;border-radius:999px;background:rgba(142,240,197,.08);border:1px solid rgba(142,240,197,.4);font-size:25px;font-weight:600;color:#fff}
/* photo slides */
.photo{position:absolute;inset:0;background-size:cover;background-repeat:no-repeat}
.ovc{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,12,.92) 0%,rgba(6,16,12,.7) 24%,rgba(6,16,12,.18) 46%,rgba(6,16,12,0) 60%,rgba(6,16,12,.35) 78%,rgba(6,16,12,.9) 100%)}
.ove{position:absolute;inset:0;background:linear-gradient(180deg,rgba(6,16,12,.9) 0%,rgba(6,16,12,.72) 30%,rgba(6,16,12,.35) 55%,rgba(6,16,12,.7) 78%,rgba(6,16,12,.95) 100%)}
.eye{position:absolute;left:80px;top:184px;font-size:24px;font-weight:700;letter-spacing:.2em;text-transform:uppercase;color:#FF7A3D}
h1{position:absolute;left:80px;right:70px;top:226px;font-family:IT;font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-.035em;text-shadow:0 2px 24px rgba(0,0,0,.35)}
h1 span.l{display:block}
.pill{position:absolute;left:80px;bottom:150px;display:inline-flex;align-items:center;gap:12px;padding:16px 28px;border-radius:999px;background:rgba(8,19,15,.72);border:1px solid rgba(142,240,197,.35);font-size:27px;font-weight:600}
.pill .a{color:#8EF0C5}
.etext{position:absolute;left:80px;right:110px;top:470px;text-wrap:pretty;font-size:38px;line-height:1.4;color:rgba(255,255,255,.88);text-shadow:0 2px 14px rgba(0,0,0,.5)}
.cta{position:absolute;left:80px;bottom:200px;display:inline-block;background:#FF7A3D;color:#08130F;font-family:IT;font-weight:800;font-size:38px;padding:26px 46px;border-radius:999px}
'''

def page(body, i):
    bar = ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n))
    last = i == n - 1
    right = f'<span class="url">{html.escape(spec["end"].get("url", "ai.nexorastudios.me"))}</span>' if last else '<span class="swipe">Swipe &rarr;</span>'
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}
<div class="brand"><img src="data:image/png;base64,{logo}"><span>Nexora <b>Studios</b></span></div>
<div class="count">{i+1:02d} / {n:02d}</div>
<div class="foot"><div class="bar">{bar}</div>{right}</div></body></html>'''

def photo(d, name, ov):
    return f'<div class="photo" style="background-image:url({bgfile(d["bg"], name)});background-position:{d.get("focus", "center")}"></div><div class="{ov}"></div>'

c = spec['cover']
pages = [page(f'''{photo(c, 'c.jpg', 'ovc')}<div class="eye">{t(c['eyebrow'])}</div>
<h1><span class="l">{t(c['l1'])}</span><span class="l m">{t(c['l2'])}</span></h1>
<div class="pill">{t(c['pill'])} <span class="a">&rarr;</span></div>''', 0)]
DARK = '<div class="bgc"></div><div class="grid"></div>'
num = 0
for k, s in enumerate(spec['slides'], 1):
    kind = s.get('kind', 'fix')
    if kind in ('fix', 'step'): num += 1
    if kind == 'fix':
        body = f'''{DARK}<div class="stack"><div class="num">{num:02d}</div><div class="prob">{t(s['problem'])}</div><div class="rule"></div>
<div class="lab">{t(s.get('fix_label', 'The fix'))}</div><div class="fix">{t(s['fix'])}</div><div class="txt">{t(s['text'])}</div></div>'''
    elif kind == 'step':
        lab = f'<div class="lab2">{t(s["label"])}</div>' if s.get('label') else ''
        body = f'''{DARK}<div class="stack"><div class="num">{num:02d}</div>{lab}<div class="ttl">{t(s['title'])}</div><div class="rule"></div>
<div class="txt" style="margin-top:0">{t(s['text'])}</div></div>'''
    elif kind == 'point':
        body = f'''{DARK}<div class="stack" style="justify-content:center"><div class="lab2">{t(s['label'])}</div><div class="ttl" style="font-size:100px">{t(s['title'])}</div>
<div class="rule"></div><div class="txt" style="margin-top:0">{t(s['text'])}</div></div>'''
    elif kind == 'compare':
        body = f'''{DARK}<div class="stack" style="justify-content:center"><div class="ttl">{t(s['title'])}</div><div class="cmp">
<div class="side a"><div class="sl">{t(s['a_label'])}</div><div class="st">{t(s['a_text'])}</div></div>
<div class="side b"><div class="sl">{t(s['b_label'])}</div><div class="st">{t(s['b_text'])}</div></div></div></div>'''
    elif kind == 'photo':
        body = f'''{photo(s, f'p{k}.jpg', 'ovp')}<div class="mid"><div class="lab2">{t(s['label'])}</div><div class="ttl">{t(s['title'])}</div>
<div class="txt">{t(s['text'])}</div></div>'''
    else:
        sys.exit(f'unknown slide kind: {kind}')
    if s.get('chips'):
        body += '<div class="chips">' + ''.join(f'<span class="chip">{t(c)}</span>' for c in s['chips']) + '</div>'
    pages.append(page(body, k))
e = spec['end']
pages.append(page(f'''{photo(e, 'e.jpg', 'ove')}<div class="eye">{t(e.get('eyebrow', ''))}</div>
<h1><span class="l">{t(e['l1'])}</span><span class="l m">{t(e['l2'])}</span></h1>
<div class="etext">{t(e['text'])}</div><div class="cta">{t(e['cta'])}</div>''', n - 1))

files, warn = [], []
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
    for i, h in enumerate(pages):
        (tmp / f'p{i}.html').write_text(h); pg.goto((tmp / f'p{i}.html').as_uri()); pg.wait_for_timeout(500)
        bad = pg.evaluate("""() => { const foot=document.querySelector('.foot').getBoundingClientRect().top;
          const st=document.querySelector('.stack'); if (st && st.scrollHeight>st.clientHeight+2) return 1;
          const ch=document.querySelector('.chips'); const lim=ch?ch.getBoundingClientRect().top:foot; return [...document.querySelectorAll('h1,.stack > *,.mid,.etext,.cta,.pill')].filter(e=>{const r=e.getBoundingClientRect();
            return r.right>1030||r.bottom>(e.closest('.stack')?lim:foot)-10||r.top<170}).length}""")
        if bad: warn.append(i + 1)
        f = out / f'slide-{i+1:02d}.jpg'; pg.screenshot(path=str(f), type='jpeg', quality=93); files.append(f)
    b.close()
ims = [Image.open(f).convert('RGB') for f in files]
ims[0].save(out / 'carousel.pdf', save_all=True, append_images=ims[1:], resolution=72)
print('saved', len(files), 'slides + carousel.pdf to', out, f'| WARNING: text too long or overlapping on slide(s) {warn}' if warn else '| layout ok')
