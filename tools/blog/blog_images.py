#!/usr/bin/env python3
"""Nexora blog image generator.

Usage:  python3 tools/blog/blog_images.py <spec.json> <repo_root>

The spec describes one article's images. It writes:
  content/media/og/blog-<slug>.jpg          share image (1200x630) used by Google/LinkedIn/X
  content/media/blog/<slug>/<file>.webp     in-article images (hero, diagrams, data cards);
                                          diagrams also get <file>-m.webp, a narrow version the site shows on phones
and prints the Markdown to paste into the article for each in-article image.

Image types: photo (real Pixabay photo), cover (branded 16:9 top image), hero, steps, flow, compare, stats (see SPEC.md beside this file).
Find photos first:  PIXABAY_KEY=... python3 tools/blog/blog_images.py --search "dentist reception desk" /tmp/sheet.png
Every number shown in a compare/stats image must come from a cited source: put it in "source".
"""
import html, json, os, sys
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
LOGO = open(os.path.join(HERE, 'logo.b64')).read().strip()
OG_TPL = open(os.path.join(HERE, 'og_template.html')).read()
E = html.escape

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1200px;background:#070B0A}
body{font-family:Inter,sans-serif;color:#F4F7F5;position:relative;overflow:hidden;
background:radial-gradient(60% 70% at 100% 100%,rgba(255,106,43,.16),rgba(255,106,43,0) 55%),
radial-gradient(60% 70% at 0% 0%,rgba(22,110,78,.40),rgba(22,110,78,0) 60%),
linear-gradient(135deg,#0B1A14 0%,#070B0A 55%,#0A0908 100%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px);background-size:60px 60px;pointer-events:none}
.wrap{position:relative;padding:64px 64px 56px}
.top{display:flex;align-items:center;justify-content:space-between;margin-bottom:34px}
.eyebrow{display:inline-flex;align-items:center;gap:12px;font-size:22px;font-weight:600;letter-spacing:.14em;color:#8EF0C5;text-transform:uppercase}
.eyebrow:before{content:"";width:10px;height:10px;border-radius:50%;background:#8EF0C5;box-shadow:0 0 14px rgba(142,240,197,.8)}
.brand{display:flex;align-items:center;gap:12px;font-family:'Inter Display',Inter;font-weight:700;font-size:24px;color:#DDE6E1}
.brand img{width:42px;height:42px;border-radius:50%;box-shadow:0 0 0 2px rgba(142,240,197,.3)}
.brand b{color:#8EF0C5;font-weight:500}
h2{font-family:'Inter Display',Inter;font-weight:700;font-size:52px;line-height:1.08;letter-spacing:-.025em;max-width:1040px}
h2 em,.em{font-style:normal;color:#FF7A3D}
.source{margin-top:34px;font-size:21px;color:#8A9993;line-height:1.4}
.source b{color:#B9C6C0;font-weight:600}
"""

MOBILE_CSS = """
html,body{width:640px}
.wrap{padding:44px 36px 40px}
.top{margin-bottom:26px}.eyebrow{font-size:19px}.brand{font-size:0;gap:0}.brand img{width:40px;height:40px}
h2{font-size:42px}
.g{grid-template-columns:1fr!important;gap:18px!important;margin-top:32px!important}
.c{padding:26px 26px 28px!important}.t{font-size:31px}.d{font-size:25px}.v{font-size:64px!important}.l{font-size:26px!important}
.f{margin-top:32px}.r{flex-direction:column;align-items:flex-start;gap:14px;padding:22px 24px}.tag{min-width:0}.l{font-size:30px}.arrow{margin-left:40px;height:34px}
.tbl{margin-top:32px!important}.tbl div{padding:16px 14px!important;font-size:22px!important}.tbl .h{font-size:24px!important}.tbl .k{font-size:21px!important}
.source{font-size:19px;margin-top:26px}
"""
MODE = {'mobile': False}
def page(inner, extra_css=''):
    css = BASE_CSS + extra_css + (MOBILE_CSS if MODE['mobile'] else '')
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head><body><div class='grid'></div>{inner}</body></html>"

def header(eyebrow, title):
    return (f"<div class='top'><div class='eyebrow'>{E(eyebrow)}</div>"
            f"<div class='brand'><img src='data:image/png;base64,{LOGO}'>Nexora <b>Studios</b></div></div>"
            f"<h2>{title}</h2>")

def src_line(img):
    s = img.get('source')
    return f"<div class='source'><b>Source:</b> {E(s)}</div>" if s else ''

# ---------- hero: 1200x675, short headline + topic network ----------
def hero(img):
    labels = img.get('labels', [])[:6]
    center = E(img.get('center', 'AI'))
    pills = ''.join(f"<div class='pill' data-c='{'m' if i%2==0 else 'o'}'><i></i>{E(l)}</div>" for i, l in enumerate(labels))
    css = """
html,body{height:675px}
.copy{position:absolute;left:64px;top:160px;width:540px}
.copy h1{font-family:'Inter Display',Inter;font-weight:700;font-size:72px;line-height:1.03;letter-spacing:-.03em}
.copy h1 em{font-style:normal;color:#FF7A3D}
.copy p{margin-top:24px;font-size:27px;line-height:1.4;color:#A9B6B0}
.art{position:absolute;left:630px;top:90px;width:530px;height:540px}
.art svg{position:absolute;inset:0;width:530px;height:540px}
.core{position:absolute;left:200px;top:205px;width:130px;height:130px;border-radius:50%;display:flex;align-items:center;justify-content:center;
 font-family:'Inter Display',Inter;font-weight:700;font-size:28px;color:#8EF0C5;text-align:center;line-height:1.05;padding:12px;
 background:radial-gradient(circle,#123A2B,#0B1F17);border:2px solid #8EF0C5;box-shadow:0 0 50px rgba(142,240,197,.35)}
.pill{position:absolute;display:flex;align-items:center;gap:10px;padding:11px 18px;border-radius:999px;border:1.5px solid;background:rgba(10,20,16,.92);
 font-size:22px;font-weight:600;color:#E8EFEB;white-space:nowrap}
.pill i{width:9px;height:9px;border-radius:50%}
.pill[data-c=m]{border-color:rgba(142,240,197,.45)}.pill[data-c=m] i{background:#8EF0C5;box-shadow:0 0 12px #8EF0C5}
.pill[data-c=o]{border-color:rgba(255,122,61,.5)}.pill[data-c=o] i{background:#FF7A3D;box-shadow:0 0 12px #FF7A3D}
.brandpos{position:absolute;left:64px;top:56px}
"""
    inner = (f"<div class='brandpos brand'><img src='data:image/png;base64,{LOGO}'>Nexora <b>Studios</b></div>"
             f"<div class='copy'><div class='eyebrow'>{E(img.get('eyebrow',''))}</div>"
             f"<h1 style='margin-top:22px'>{img['title']}</h1>"
             + (f"<p>{E(img['subtitle'])}</p>" if img.get('subtitle') else '') + "</div>"
             "<div class='art'><svg id='sv'><circle cx='265' cy='270' r='215' fill='none' stroke='rgba(142,240,197,.08)'/>"
             "<circle cx='265' cy='270' r='135' fill='none' stroke='rgba(142,240,197,.12)' stroke-dasharray='4 9'/></svg>"
             f"<div class='core'>{center}</div>{pills}</div>")
    js = """<script>
const h=document.querySelector('.copy h1');let s=72;while(h.getBoundingClientRect().height>3*s*1.05&&s>44){s-=2;h.style.fontSize=s+'px'}
const W=530,H=540,cx=265,cy=270,R=205,ps=[...document.querySelectorAll('.pill')],sv=document.getElementById('sv');
ps.forEach((p,i)=>{const a=-Math.PI/2+i*2*Math.PI/ps.length+Math.PI/ps.length/2;const w=p.offsetWidth,hh=p.offsetHeight;
let x=cx+R*Math.cos(a)-w/2,y=cy+R*Math.sin(a)-hh/2;x=Math.max(0,Math.min(W-w,x));y=Math.max(0,Math.min(H-hh,y));p.style.left=x+'px';p.style.top=y+'px';
const col=p.dataset.c=='m'?'#8EF0C5':'#FF7A3D';const l=document.createElementNS('http://www.w3.org/2000/svg','line');
l.setAttribute('x1',cx);l.setAttribute('y1',cy);l.setAttribute('x2',x+w/2);l.setAttribute('y2',y+hh/2);l.setAttribute('stroke',col);l.setAttribute('stroke-opacity','.45');l.setAttribute('stroke-width','2');l.setAttribute('stroke-dasharray','6 7');sv.appendChild(l)});
</script>"""
    return page(inner + js, css), 675

# ---------- steps: numbered 2x2 / 3 / 4 cards ----------
def steps(img):
    items = img['steps'][:6]
    cols = 2 if len(items) in (2, 4) else 3
    css = f"""
.g{{display:grid;grid-template-columns:repeat({cols},1fr);gap:26px;margin-top:44px}}
.c{{position:relative;padding:34px 32px 36px;border-radius:24px;background:rgba(14,30,24,.75);border:1.5px solid rgba(142,240,197,.18)}}
.n{{width:58px;height:58px;border-radius:16px;display:flex;align-items:center;justify-content:center;font-family:'Inter Display',Inter;font-weight:700;font-size:28px;
 color:#06090A;background:#8EF0C5;box-shadow:0 0 24px rgba(142,240,197,.35)}}
.c:nth-child(even) .n{{background:#FF7A3D;box-shadow:0 0 24px rgba(255,122,61,.35)}}
.t{{margin-top:22px;font-family:'Inter Display',Inter;font-weight:700;font-size:36px;letter-spacing:-.02em;line-height:1.1}}
.d{{margin-top:12px;font-size:27px;line-height:1.38;color:#B3C1BA}}
"""
    cards = ''.join(f"<div class='c'><div class='n'>{i+1}</div><div class='t'>{E(s['t'])}</div><div class='d'>{E(s.get('d',''))}</div></div>" for i, s in enumerate(items))
    return page(f"<div class='wrap'>{header(img.get('eyebrow','How it works'), img['title'])}<div class='g'>{cards}</div>{src_line(img)}</div>", css), None

# ---------- flow: trigger -> actions chain, vertical-friendly rows ----------
def flow(img):
    nodes = img['nodes'][:5]
    css = """
.f{margin-top:46px;display:flex;flex-direction:column;gap:0}
.r{display:flex;align-items:center;gap:26px;padding:24px 30px;border-radius:22px;background:rgba(14,30,24,.75);border:1.5px solid rgba(142,240,197,.18)}
.r.first{border-color:rgba(255,122,61,.55);background:rgba(36,20,12,.7)}
.tag{flex:none;min-width:150px;text-align:center;padding:10px 16px;border-radius:999px;font-size:20px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#06090A;background:#8EF0C5}
.r.first .tag{background:#FF7A3D}
.l{font-family:'Inter Display',Inter;font-weight:700;font-size:34px;letter-spacing:-.015em}
.s{font-size:25px;color:#A9B6B0;margin-top:4px}
.arrow{height:46px;margin-left:104px;border-left:3px dashed rgba(142,240,197,.5);position:relative}
.arrow:after{content:"";position:absolute;left:-10px;bottom:-2px;border:8.5px solid transparent;border-top:11px solid rgba(142,240,197,.8)}
"""
    out = []
    for i, n in enumerate(nodes):
        tag = n.get('tag') or ('Trigger' if i == 0 else f'Step {i}')
        out.append(f"<div class='r{' first' if i==0 else ''}'><div class='tag'>{E(tag)}</div><div><div class='l'>{E(n['t'])}</div>"
                   + (f"<div class='s'>{E(n['d'])}</div>" if n.get('d') else '') + "</div></div>")
    body = "<div class='arrow'></div>".join(out)
    return page(f"<div class='wrap'>{header(img.get('eyebrow','Workflow'), img['title'])}<div class='f'>{body}</div>{src_line(img)}</div>", css), None

# ---------- compare: data card table ----------
def compare(img):
    cols = img['columns'][:4]
    rows = img['rows'][:6]
    hl = img.get('highlight')  # optional column index (0-based within cols) to highlight
    n = len(cols)
    css = f"""
.t{{margin-top:44px;display:grid;grid-template-columns:1.05fr repeat({n},1fr);border-radius:24px;overflow:hidden;border:1.5px solid rgba(142,240,197,.2)}}
.t div{{padding:22px 24px;font-size:25px;line-height:1.32;color:#C6D3CC;border-bottom:1px solid rgba(255,255,255,.07);background:rgba(10,20,16,.6)}}
.t .h{{background:rgba(142,240,197,.10);font-family:'Inter Display',Inter;font-weight:700;font-size:30px;color:#F4F7F5}}
.t .k{{font-weight:600;color:#8EF0C5;font-size:24px}}
.t .hl{{background:rgba(255,122,61,.10)}}
.t .h.hl{{background:rgba(255,122,61,.22);color:#FFB089}}
"""
    cells = "<div class='h'></div>" + ''.join(f"<div class='h{' hl' if hl==i else ''}'>{E(c)}</div>" for i, c in enumerate(cols))
    for r in rows:
        cells += f"<div class='k'>{E(r[0])}</div>" + ''.join(f"<div class='{'hl' if hl==i else ''}'>{E(v)}</div>" for i, v in enumerate(r[1:n+1]))
    return page(f"<div class='wrap'>{header(img.get('eyebrow','At a glance'), img['title'])}<div class='t tbl'>{cells}</div>{src_line(img)}</div>", css), None

# ---------- stats: 2-4 big figures ----------
def stats(img):
    items = img['items'][:4]
    cols = 2 if len(items) in (2, 4) else 3
    css = f"""
.g{{display:grid;grid-template-columns:repeat({cols},1fr);gap:26px;margin-top:44px}}
.c{{padding:38px 34px;border-radius:24px;background:rgba(14,30,24,.75);border:1.5px solid rgba(142,240,197,.18)}}
.v{{font-family:'Inter Display',Inter;font-weight:700;font-size:76px;letter-spacing:-.03em;line-height:1;color:#8EF0C5}}
.c:nth-child(even) .v{{color:#FF7A3D}}
.l{{margin-top:16px;font-size:28px;line-height:1.35;color:#C6D3CC}}
"""
    cards = ''.join(f"<div class='c'><div class='v'>{E(s['v'])}</div><div class='l'>{E(s['l'])}</div></div>" for s in items)
    return page(f"<div class='wrap'>{header(img.get('eyebrow','Key numbers'), img['title'])}<div class='g'>{cards}</div>{src_line(img)}</div>", css), None


# ---------- real photos from Pixabay (free for commercial use; we credit Pixabay in the caption) ----------
import urllib.request, urllib.parse, io
def pixabay(params):
    key = os.environ.get('PIXABAY_KEY')
    if not key:
        sys.exit('Set the PIXABAY_KEY environment variable (the key is kept in the scheduled task, never in this repo).')
    q = urllib.parse.urlencode(dict(params, key=key))
    return json.loads(fetch('https://pixabay.com/api/?' + q))

def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'curl/8.5.0', 'Accept': '*/*'})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()

def search_sheet(query, out_png, n=12):
    """Contact sheet of the top Pixabay photos for a query, each labelled with its id, so a person (or Claude) can choose."""
    res = pixabay({'q': query, 'image_type': 'photo', 'safesearch': 'true', 'orientation': 'horizontal', 'per_page': n, 'min_width': 1600})
    hits = res.get('hits', [])
    if not hits:
        print('no results'); return
    from PIL import ImageDraw
    W, H, cols = 400, 250, 4
    rows = (len(hits) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * W, rows * (H + 34)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for i, h in enumerate(hits):
        im = Image.open(io.BytesIO(fetch(h['webformatURL']))).convert('RGB')
        im.thumbnail((W, H))
        x, y = (i % cols) * W, (i // cols) * (H + 34)
        sheet.paste(im, (x + (W - im.width) // 2, y))
        d.text((x + 8, y + H + 8), f"id {h['id']}  {h['tags'][:40]}", fill=(230, 230, 230))
        print(h['id'], h['imageWidth'], 'x', h['imageHeight'], '|', h['tags'], '|', h['user'])
    sheet.save(out_png)
    print('contact sheet:', out_png)

def photo(img, out_path):
    """Download a chosen Pixabay photo (by id), crop to 16:9, save as WebP. Returns the credit text."""
    res = pixabay({'id': img['pixabay_id']})
    h = res['hits'][0]
    im = Image.open(io.BytesIO(fetch(h['largeImageURL']))).convert('RGB')
    tw, th = 1600, 900
    r = max(tw / im.width, th / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    fy = img.get('focus_y', 0.5)  # 0 = keep top, 1 = keep bottom
    left = (im.width - tw) // 2
    top = round((im.height - th) * fy)
    im.crop((left, top, left + tw, top + th)).save(out_path, 'WEBP', quality=78, method=6)
    # smaller copy for phones and card thumbnails (the site uses it automatically through srcset)
    small = Image.open(out_path); small.resize((800, 450), Image.LANCZOS).save(out_path.replace('.webp', '-800.webp'), 'WEBP', quality=78, method=6)
    return f"Photo: {h['user']} / Pixabay"


def cover(img, out_path, b):
    """Branded 16:9 cover (1600x900 + 800x450). Background: a Pixabay photo (pixabay_id), a local image (bg_file,
    e.g. an AI-generated photo), or none (brand gradient). Optional minimal overlay: eyebrow + title (+ chips)."""
    import base64, tempfile
    bg_css = ''
    if img.get('pixabay_id') or img.get('bg_file'):
        if img.get('pixabay_id'):
            h = pixabay({'id': img['pixabay_id']})['hits'][0]
            raw = fetch(h['largeImageURL']); credit = f"Photo: {h['user']} / Pixabay"
        else:
            raw = open(img['bg_file'], 'rb').read(); credit = img.get('credit', '')
        im = Image.open(io.BytesIO(raw)).convert('RGB')
        r = max(1600 / im.width, 900 / im.height)
        im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
        fy = img.get('focus_y', 0.5); left = (im.width - 1600) // 2; top = round((im.height - 900) * fy)
        buf = io.BytesIO(); im.crop((left, top, left + 1600, top + 900)).save(buf, 'JPEG', quality=90)
        bg_css = f"background:#0B1A14 url(data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}) center/cover no-repeat;"
    else:
        credit = ''
        bg_css = ("background:radial-gradient(70% 90% at 100% 100%,rgba(255,106,43,.30),rgba(255,106,43,0) 60%),"
                  "radial-gradient(70% 90% at 0% 0%,rgba(22,110,78,.60),rgba(22,110,78,0) 62%),linear-gradient(135deg,#0B1A14 0%,#08110D 55%,#0C0A08 100%);")
    title = img.get('title', ''); has_text = bool(title)
    shade = ("linear-gradient(90deg,rgba(6,16,12,.86) 0%,rgba(6,16,12,.55) 42%,rgba(6,16,12,0) 72%)" if has_text and (img.get('pixabay_id') or img.get('bg_file'))
             else "linear-gradient(180deg,rgba(6,16,12,0) 60%,rgba(6,16,12,.35) 100%)")
    chips = ''.join(f"<span class='chip'>{E(c)}</span>" for c in img.get('chips', [])[:5])
    doc = f"""<!doctype html><html><head><meta charset='utf-8'><style>
*{{margin:0;padding:0;box-sizing:border-box}} html,body{{width:1600px;height:900px;overflow:hidden}}
body{{position:relative;font-family:Inter,sans-serif;color:#fff;{bg_css}}}
.sh{{position:absolute;inset:0;background:{shade}}}
.brand{{position:absolute;left:84px;top:72px;display:flex;align-items:center;gap:16px;font-family:'Inter Display',Inter;font-weight:700;font-size:30px}}
.brand img{{width:58px;height:58px;border-radius:50%}} .brand b{{color:#8EF0C5;font-weight:500}}
.copy{{position:absolute;left:84px;bottom:{img.get('copy_bottom', 96)}px;width:{img.get('text_width', 860)}px}}
.eb{{font-size:24px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#8EF0C5}}
h1{{margin-top:20px;font-family:'Inter Display',Inter;font-weight:800;font-size:84px;line-height:1.02;letter-spacing:-.035em;text-shadow:0 2px 30px rgba(0,0,0,.35)}}
h1 em{{font-style:normal;color:#FF7A3D}}
.chips{{margin-top:34px;display:flex;gap:14px;flex-wrap:wrap}}
.mark{{position:absolute;right:70px;top:50%;transform:translateY(-52%);font-family:'Inter Display',Inter;font-weight:800;font-size:{img.get('mark_size',460)}px;line-height:1;letter-spacing:-.05em;color:transparent;-webkit-text-stroke:2.5px rgba(142,240,197,.42);text-shadow:0 0 80px rgba(142,240,197,.10)}}
.mark em{{font-style:normal;-webkit-text-stroke:2.5px rgba(255,122,61,.65)}}
.ring{{position:absolute;right:-180px;top:50%;width:900px;height:900px;transform:translateY(-50%);border-radius:50%;border:1.5px solid rgba(142,240,197,.10)}}
.ring.b{{width:640px;height:640px;right:-50px;border-color:rgba(255,122,61,.12)}}
.chip{{padding:12px 22px;border-radius:999px;border:1.5px solid rgba(142,240,197,.45);background:rgba(10,24,18,.7);font-size:26px;font-weight:600;color:#E8EFEB}}
</style></head><body><div class='sh'></div>""" + (("<div class='ring'></div><div class='ring b'></div><div class='mark'>" + img['mark'] + "</div>") if img.get('mark') and not (img.get('pixabay_id') or img.get('bg_file')) else '') + (f"<div class='brand'><img src='data:image/png;base64,{LOGO}'>Nexora <b>Studios</b></div><div class='copy'>"
        + (f"<div class='eb'>{E(img.get('eyebrow',''))}</div>" if img.get('eyebrow') else '') + f"<h1>{title}</h1>"
        + (f"<div class='chips'>{chips}</div>" if chips else '') + "</div>" if has_text else '') + """<script>
const h=document.querySelector('h1');let s=84;while(h&&h.getBoundingClientRect().height>3*s*1.03&&s>52){s-=2;h.style.fontSize=s+'px'}</script></body></html>"""
    pg = b.new_page(viewport={'width': 1600, 'height': 900}); pg.set_content(doc); pg.wait_for_timeout(350)
    tmp = out_path + '.png'; pg.screenshot(path=tmp); pg.close()
    Image.open(tmp).convert('RGB').save(out_path, 'WEBP', quality=80, method=6); os.remove(tmp)
    Image.open(out_path).resize((800, 450), Image.LANCZOS).save(out_path.replace('.webp', '-800.webp'), 'WEBP', quality=80, method=6)
    return credit

RENDER = {'hero': hero, 'steps': steps, 'flow': flow, 'compare': compare, 'stats': stats}

def main():
    if sys.argv[1] == '--search':
        search_sheet(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else '/tmp/pixabay-sheet.png'); return
    spec = json.load(open(sys.argv[1]))
    root = sys.argv[2]
    slug = spec['slug']
    out_dir = os.path.join(root, 'content', 'media', 'blog', slug)
    og_dir = os.path.join(root, 'content', 'media', 'og')
    os.makedirs(out_dir, exist_ok=True); os.makedirs(og_dir, exist_ok=True)
    md = []
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        # share image
        og = spec.get('og')
        if og:
            pg = b.new_page(viewport={'width': 1200, 'height': 630})
            h = OG_TPL.replace('__LOGO__', LOGO).replace('__EYEBROW__', E(og['eyebrow'])).replace('__TITLE__', og['title']).replace('__SUB__', '')
            pg.set_content(h); pg.wait_for_timeout(250)
            tmp = os.path.join(out_dir, '_og.png'); pg.screenshot(path=tmp); pg.close()
            Image.open(tmp).convert('RGB').save(os.path.join(og_dir, f'blog-{slug}.jpg'), quality=82, optimize=True); os.remove(tmp)
        for img in spec.get('images', []):
            if img['type'] in ('photo', 'cover'):
                dest = os.path.join(out_dir, img['file'] + '.webp')
                credit = photo(img, dest) if img['type'] == 'photo' else cover(img, dest, b)
                print(f'wrote {dest} ({os.path.getsize(dest)//1024} KB)', file=sys.stderr)
                alt = img['alt'].replace(']', '').replace('"', "'")
                cap = ((img.get('caption', '').rstrip('.') + '. ') if img.get('caption') else '') + credit
                cap = cap.strip()
                md.append(f'![{alt}](/media/blog/{slug}/{img["file"]}.webp' + (f' "{cap.replace(chr(34), chr(39))}"' if cap else '') + ')')
                continue
            variants = [(False, 1200, '')] + ([] if img['type'] == 'hero' else [(True, 640, '-m')])
            for mobile, W, suf in variants:
                MODE['mobile'] = mobile
                doc, h = RENDER[img['type']](img)
                pg = b.new_page(viewport={'width': W, 'height': h or 800}, device_scale_factor=1.5)
                pg.set_content(doc); pg.wait_for_timeout(250)
                if not h:
                    h = pg.evaluate("Math.ceil(document.querySelector('.wrap').getBoundingClientRect().height)")
                    pg.set_viewport_size({'width': W, 'height': h})
                tmp = os.path.join(out_dir, '_tmp.png')
                pg.screenshot(path=tmp, clip={'x': 0, 'y': 0, 'width': W, 'height': h}); pg.close()
                dest = os.path.join(out_dir, img['file'] + suf + '.webp')
                Image.open(tmp).convert('RGB').save(dest, 'WEBP', quality=80, method=6); os.remove(tmp)
                print(f'wrote {dest} ({os.path.getsize(dest)//1024} KB)', file=sys.stderr)
            MODE['mobile'] = False
            alt = img['alt'].replace(']', '').replace('"', "'")
            cap = img.get('caption', '').replace('"', "'")
            md.append(f'![{alt}](/media/blog/{slug}/{img["file"]}.webp' + (f' "{cap}"' if cap else '') + ')')
        b.close()
    print('\n'.join(md))

if __name__ == '__main__':
    main()
