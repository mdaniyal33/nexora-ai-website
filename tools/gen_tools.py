# Generates the three new pages (design files, SEO heads, pages.json entries) for the Nexora AI website.
# Usage: python3 gen_tools.py <src dir unpacked from source.zip>
import json, sys, os, html, shutil

SRC = sys.argv[1]
SITE = 'https://ai.nexorastudios.me'
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700;800&amp;family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap">'

CSS = """
body{margin:0;background:#06090A}
.tc-field{display:block;padding:14px 16px;border-radius:14px;border:1px solid rgba(255,255,255,0.1);background:rgba(10,16,14,0.7);transition:border-color .2s}
.tc-field:focus-within{border-color:#8EF0C5}
.tc-lab{display:block;font-size:14.5px;font-weight:600;line-height:1.35;color:#E6EDEA}
.tc-hint{display:block;margin-top:3px;font-size:12.5px;line-height:1.45;color:#8E9B95}
.tc-row{margin-top:10px;display:flex;align-items:center;gap:8px}
.tc-aff{font-family:'JetBrains Mono',monospace;font-size:14px;color:#8EF0C5;flex-shrink:0}
.tc-inp{width:100%;min-width:0;min-height:44px;padding:0 12px;border-radius:10px;border:1px solid rgba(255,255,255,0.16);background:#06090A;color:#F4F7F5;font:inherit;font-size:17px;font-weight:600;font-variant-numeric:tabular-nums;box-sizing:border-box}
.tc-inp:focus{outline:2px solid #8EF0C5;outline-offset:1px;border-color:transparent}
select.tc-inp{font-size:15px;font-weight:500;appearance:auto}
.tc-grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.tc-full{grid-column:1/-1}
.tc-big{font-family:'Inter Tight',sans-serif;font-weight:700;font-size:clamp(40px,5vw,60px);line-height:1;letter-spacing:-0.04em;font-variant-numeric:tabular-nums}
.tc-stat{padding:14px 16px;border-radius:14px;border:1px solid rgba(255,255,255,0.08);background:rgba(6,9,10,0.5)}
.tc-stat b{display:block;font-family:'Inter Tight',sans-serif;font-size:24px;font-weight:700;letter-spacing:-0.02em;color:#F4F7F5;font-variant-numeric:tabular-nums}
.tc-stat span{display:block;margin-top:2px;font-size:12.5px;line-height:1.4;color:#98A6A0}
.tc-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:44px;padding:0 18px;border-radius:999px;font:inherit;font-weight:500;font-size:14px;cursor:pointer;background:transparent;color:#C8D3CE;border:1px solid rgba(255,255,255,0.16)}
.tc-btn:focus-visible{outline:2px solid #8EF0C5;outline-offset:3px}
.tc-num{font-family:'Inter Tight',sans-serif;font-weight:700;font-size:56px;line-height:1;letter-spacing:-0.04em;color:transparent;-webkit-text-stroke:1.2px rgba(142,240,197,0.55)}
.tc-warn{padding:14px 16px;border-radius:14px;border:1px solid rgba(255,138,92,0.35);background:rgba(255,106,43,0.06);font-size:14px;line-height:1.6;color:#E6D3C9}
.dg-card{display:flex;flex-direction:column;border-radius:24px;border:1px solid rgba(255,255,255,0.08);background:#0A100E;overflow:hidden}
.dg-video{display:block;width:100%;height:auto;aspect-ratio:9/16;max-height:640px;object-fit:contain;background:#000}
.dg-tr summary{cursor:pointer;min-height:44px;display:flex;align-items:center;font-size:14px;font-weight:600;color:#8EF0C5}
.dg-tool{display:flex;flex-direction:column;padding:26px;border-radius:20px;border:1px solid rgba(255,255,255,0.08);background:#0A100E;color:#F4F7F5;transition:border-color .2s,transform .2s}
.dg-tool:hover{border-color:rgba(142,240,197,0.4);transform:translateY(-2px)}
@media (max-width:560px){.tc-grid{grid-template-columns:minmax(0,1fr)}.tc-panel{padding:22px 16px!important}}
@media (prefers-reduced-motion:reduce){.dg-tool{transition:none}}
"""

BG_SVG = '<svg aria-hidden="true" viewBox="0 0 100 100" preserveAspectRatio="none" style="position: absolute; inset: 0; width: 100%; height: 100%"><polyline points="4,22 18,12 38,8 55,26 70,14 96,10" fill="none" stroke="#8EF0C5" stroke-width="0.08" opacity="0.28"/><polyline points="10,64 31,40 42,52 47,70 66,62 76,52 84,30" fill="none" stroke="#8EF0C5" stroke-width="0.08" opacity="0.22"/><polyline points="23,86 47,70 62,90 90,78" fill="none" stroke="#8EF0C5" stroke-width="0.08" opacity="0.18"/></svg>\n<div class="nx-drift" aria-hidden="true" style="position: absolute; width: 900px; height: 900px; right: -200px; top: -180px; border-radius: 50%; background: radial-gradient(circle, rgba(20,82,58,0.5), rgba(6,9,10,0) 62%)"></div>'

MONO = "font-family: 'JetBrains Mono', monospace"
H2 = "margin: 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(34px, 3.8vw, 54px); line-height: 1.04; letter-spacing: -0.045em"


def crumbs(name):
    return f'<nav aria-label="Breadcrumb" class="nx-in" style="{MONO}; font-size: 12px; letter-spacing: 0.08em; color: #7D8B85"><ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 10px"><li><a href="Main.dc.html" class="nx-link" style="color: #98A6A0">Home</a></li><li aria-hidden="true">/</li><li aria-current="page" style="color: #E6EDEA">{name}</li></ol></nav>'


def hero_left(eyebrow, h1a, h1b, h1c, intro, bullets, note):
    lis = ''.join(f'<li style="display: flex; align-items: center; gap: 12px"><span aria-hidden="true" style="flex-shrink: 0; width: 24px; height: 24px; border-radius: 50%; border: 1px solid rgba(142,240,197,0.45); display: grid; place-items: center; color: #8EF0C5; font-size: 12px">✓</span>{b}</li>' for b in bullets)
    return f'''<div style="flex: 1 1 440px; min-width: 0; padding-top: 8px">
<p class="nx-in" style="margin: 0 0 24px; display: flex; align-items: center; gap: 10px; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5; animation-delay: .05s"><span class="nx-pulse" aria-hidden="true" style="width: 7px; height: 7px; border-radius: 50%; background: #8EF0C5"></span>{eyebrow}</p>
<h1 id="tc-h1" class="nx-in" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(44px, 5.4vw, 78px); line-height: 0.98; letter-spacing: -0.05em; animation-delay: .1s"><span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 55%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">{h1a}</span> {h1b} <span style="font-weight: 300; color: #A3B1AA">{h1c}</span></h1>
<p class="nx-in" style="margin: 28px 0 0; max-width: 560px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">{intro}</p>
<ul class="nx-in" style="list-style: none; margin: 30px 0 0; padding: 0; display: flex; flex-direction: column; gap: 12px; font-size: 15.5px; color: #E6EDEA; animation-delay: .22s">{lis}</ul>
<aside aria-label="Please note" class="nx-in" style="margin-top: 34px; max-width: 560px; padding: 16px 18px; border-radius: 14px; border: 1px solid rgba(255,138,92,0.28); background: rgba(255,106,43,0.05); font-size: 13.5px; line-height: 1.6; color: #B7C3BD; animation-delay: .28s"><strong style="color: #FFB28F; font-weight: 600">Please note:</strong> {note}</aside>
</div>'''


FIELDS = '''<sc-for list="{{fields}}" as="f" hint-placeholder-count="5"><div class="{{f.cls}}"><label class="tc-field" for="{{f.id}}"><span class="tc-lab">{{f.label}}</span><span class="tc-hint" id="{{f.hid}}">{{f.hint}}</span><span class="tc-row"><sc-if value="{{f.pre}}" hint-placeholder-val="{{false}}"><span class="tc-aff" aria-hidden="true">{{f.pre}}</span></sc-if><input class="tc-inp" id="{{f.id}}" type="number" inputmode="decimal" min="{{f.min}}" max="{{f.max}}" step="{{f.step}}" value="{{f.val}}" aria-describedby="{{f.hid}}" onChange="{{f.set}}"><sc-if value="{{f.suf}}" hint-placeholder-val="{{false}}"><span class="tc-aff" aria-hidden="true">{{f.suf}}</span></sc-if></span></label></div></sc-for>'''


def faq_section(hid, h2a, h2b, side):
    return f'''<section aria-labelledby="{hid}" style="padding: 120px 32px; background: #080D0C">
<div style="max-width: 1320px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 48px 72px">
<div style="flex: 1 1 340px; min-width: 0">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">FAQ</p>
<h2 id="{hid}" style="{H2}">{h2a} <span style="font-weight: 300; color: #8E9B95">{h2b}</span></h2>
<p style="margin: 18px 0 0; max-width: 380px; font-size: 15.5px; color: #A3B1AA">{side}</p>
</div>
<div style="flex: 1.3 1 560px; min-width: 0; display: flex; flex-direction: column; gap: 10px">
<sc-for list="{{{{faqs}}}}" as="q" hint-placeholder-count="5">
<details open="{{{{q.open}}}}" class="nx-acc" style="border-radius: 16px; border: 1px solid rgba(255,255,255,0.08); background-color: #0A100E; padding: 0 22px">
<summary style="display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 20px 0; min-height: 44px; font-family: 'Inter Tight', sans-serif; font-size: 17.5px; font-weight: 600">{{{{q.q}}}}<span class="nx-pm" aria-hidden="true" style="flex-shrink: 0; width: 28px; height: 28px; border-radius: 50%; border: 1px solid rgba(255,255,255,0.2); display: grid; place-items: center; font-size: 17px; color: #C8D3CE">+</span></summary>
<p style="margin: 0 0 22px; font-size: 15px; color: #A3B1AA">{{{{q.a}}}}</p>
<sc-if value="{{{{q.has}}}}" hint-placeholder-val="{{{{false}}}}"><a href="{{{{q.href}}}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -14px 0 12px; color: #8EF0C5; font-size: 14.5px; font-weight: 600">{{{{q.label}}}} ›</a></sc-if>
</details>
</sc-for>
</div>
</div>
</section>'''


def steps_section(hid, eyebrow, h2a, h2b, intro, steps):
    lis = ''.join(f'<li style="padding: 28px 26px 30px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.08); background: #0A100E"><span class="tc-num" aria-hidden="true">0{i+1}</span><h3 style="margin: 20px 0 10px; font-family: \'Inter Tight\', sans-serif; font-size: 20px; font-weight: 600; letter-spacing: -0.02em">{t}</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">{d}</p></li>' for i, (t, d) in enumerate(steps))
    return f'''<section aria-labelledby="{hid}" style="padding: 120px 32px; border-bottom: 1px solid rgba(255,255,255,0.05)">
<div style="max-width: 1320px; margin: 0 auto">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">{eyebrow}</p>
<h2 id="{hid}" style="{H2}; max-width: 820px">{h2a} <span style="font-weight: 300; color: #8E9B95">{h2b}</span></h2>
<p style="margin: 20px 0 0; max-width: 720px; font-size: 16.5px; color: #A3B1AA">{intro}</p>
<ol style="list-style: none; margin: 48px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 16px">{lis}</ol>
</div>
</section>'''


def page(title, desc, body, code, height, active='none'):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>{CSS}</style>
</helmet>
<div style="background: #06090A; color: #F4F7F5; font-family: Inter, system-ui, sans-serif; font-size: 16px; line-height: 1.6; overflow-x: clip">
<dc-import name="Header" active="{active}" hint-size="100%,73px"></dc-import>
<main id="main" tabindex="-1">
{body}
</main>
<dc-import name="Footer" hint-size="100%,560px"></dc-import>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{height}}}}}'>
{code}
</script>
</body>
</html>
'''


def hero_wrap(crumb, left, panel_label, panel_inner):
    return f'''<section aria-labelledby="tc-h1" style="position: relative; padding: 48px 32px 110px; overflow: hidden; border-bottom: 1px solid rgba(255,255,255,0.06)">
{BG_SVG}
<div style="position: relative; max-width: 1320px; margin: 0 auto">
{crumbs(crumb)}
<div style="margin-top: 36px; display: flex; flex-wrap: wrap; gap: 56px 64px; align-items: flex-start">
{left}
<div style="flex: 1 1 540px; min-width: 0; position: relative">
<div aria-hidden="true" style="position: absolute; inset: 10% -6% -8% -6%; border-radius: 40px; background: radial-gradient(ellipse at 50% 60%, rgba(142,240,197,0.14), rgba(6,9,10,0) 70%); filter: blur(30px)"></div>
<div role="region" aria-label="{panel_label}" class="tc-panel nx-in" style="position: relative; padding: 30px 30px 26px; border-radius: 26px; border: 1px solid rgba(142,240,197,0.28); background: linear-gradient(180deg, rgba(13,26,22,0.96), rgba(8,13,12,0.96)); box-shadow: 0 40px 100px rgba(0,0,0,0.5); animation-delay: .2s">
{panel_inner}
</div>
</div>
</div>
</div>
</section>'''


# shared component code: number fields, formatting, consent-gated "tool used" event
COMMON_JS = r'''
  _num(k, d) { const st = this.state || {}; const v = st.v && k in st.v ? st.v[k] : d; const x = parseFloat(v); return isFinite(x) ? x : 0; }
  _raw(k, d) { const st = this.state || {}; return st.v && k in st.v ? st.v[k] : String(d); }
  _set(k) { return (e) => { this._used(); const st = this.state || {}; this.setState({ v: Object.assign({}, st.v || {}, { [k]: e && e.target ? e.target.value : '' }) }); }; }
  _used() { if (this._u) return; this._u = true; try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: this._tool } })); } catch (e) {} }
  _fields(list) {
    return list.map(([k, label, hint, pre, suf, d, min, max, step, full]) => ({
      id: 'tc-' + k, hid: 'tc-' + k + '-h', label, hint, pre, suf, min, max, step, cls: full ? 'tc-full' : '',
      val: this._raw(k, d), set: this._set(k)
    }));
  }
  _usd(n) { const r = Math.round(n); return (r < 0 ? '-$' : '$') + Math.abs(r).toLocaleString('en-US'); }
  _n(n) { return n < 10 && n % 1 ? (Math.round(n * 10) / 10).toLocaleString('en-US') : Math.round(n).toLocaleString('en-US'); }
  _clamp(x, a, b) { return Math.min(b, Math.max(a, x)); }
  _faqList() { return this._faqs().map(([q, a, label, href], i) => ({ q, a, label, href, has: !!href, open: i === 0 })); }
'''

# ---------------------------------------------------------------- 1. missed-call calculator
MC_FAQS = [
    ["How do you calculate the cost of missed calls?", "The calculator takes your weekly call volume and the share of calls that go unanswered to estimate missed calls per month. It then applies the share of those callers who never get through to you, the share who would have become customers and the average value of a new customer. The result is the revenue at risk each month and each year, based only on the numbers you enter.", "", ""],
    ["What numbers should I use if I am not sure?", "Your phone system or carrier can usually show total and missed calls for a typical week. For the other figures, use a cautious estimate from your own experience: how many callers usually book or buy, and what a new customer is worth to you. The calculator starts with example numbers, so replace them with yours.", "", ""],
    ["Will an AI receptionist win back all of this revenue?", "No tool can promise that. An AI receptionist makes sure every call is answered, the caller's details are taken and a booking or callback is offered. Whether those callers become customers still depends on your service, pricing and follow-up. Use the result as a sense of scale, not a forecast.", "", ""],
    ["What does an AI receptionist do with a call?", "It answers in a natural voice, responds to common questions from information you approve, takes the caller's name and needs, offers a booking link or callback, and sends you an alert straight away. Anything it cannot answer is passed to a person to follow up.", "See our AI receptionist service", "Service-Chatbots.dc.html"],
    ["Are my numbers sent to Nexora Studios?", "No. The calculation runs in your browser. Nothing you type is sent to or stored by Nexora Studios, and refreshing the page clears it.", "", ""],
]

MC_PANEL = '''<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; ''' + MONO + '''; font-size: 12px; letter-spacing: 0.12em"><span style="color: #8EF0C5">YOUR NUMBERS</span><span style="color: #7D8B85; letter-spacing: 0.04em">Example values shown</span></div>
<h2 style="margin: 18px 0 16px; font-family: 'Inter Tight', sans-serif; font-size: clamp(22px, 2vw, 26px); font-weight: 700; letter-spacing: -0.025em">What are missed calls costing you?</h2>
<div class="tc-grid">''' + FIELDS + '''</div>
<div aria-live="polite" style="margin-top: 18px; padding: 22px 20px; border-radius: 18px; border: 1px solid rgba(255,138,92,0.4); background: rgba(255,106,43,0.07)">
<p style="margin: 0; ''' + MONO + '''; font-size: 11px; letter-spacing: 0.16em; color: #FFB28F">REVENUE AT RISK EACH MONTH</p>
<p class="tc-big" style="margin: 10px 0 0; color: #F4F7F5">{{revMonth}}</p>
<p style="margin: 8px 0 0; font-size: 15px; color: #E6D3C9">That is about <strong style="color: #FFFFFF">{{revYear}} a year</strong> from calls nobody answered.</p>
</div>
<div style="margin-top: 10px; display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 10px">
<div class="tc-stat"><b>{{missed}}</b><span>missed calls a month</span></div>
<div class="tc-stat"><b>{{lost}}</b><span>callers who never reach you</span></div>
<div class="tc-stat"><b>{{customers}}</b><span>potential customers lost a month</span></div>
</div>
<div style="margin-top: 16px; display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between">
<a href="#tc-fix-h" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; color: #8EF0C5; font-weight: 600; font-size: 15px">See how an AI receptionist answers every call ›</a>
<button type="button" class="tc-btn" onClick="{{reset}}">↺ Reset to examples</button>
</div>
<p style="margin: 14px 0 0; font-size: 12.5px; line-height: 1.6; color: #7D8B85">An estimate based only on the numbers you enter, not a forecast or a guarantee. Your numbers stay in this browser tab.</p>'''

MC_FIX = '''<section aria-labelledby="tc-fix-h" style="padding: 120px 32px; border-bottom: 1px solid rgba(255,255,255,0.05); position: relative; overflow: hidden">
<div aria-hidden="true" style="position: absolute; width: 700px; height: 700px; left: -260px; top: -200px; border-radius: 50%; background: radial-gradient(circle, rgba(255,106,43,0.08), rgba(6,9,10,0) 62%)"></div>
<div style="position: relative; max-width: 1320px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 48px 72px; align-items: center">
<div style="flex: 1 1 460px; min-width: 0">
<p style="margin: 0 0 22px; ''' + MONO + '''; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">THE FIX</p>
<h2 id="tc-fix-h" style="''' + H2 + '''">Every call answered. <span style="font-weight: 300; color: #8E9B95">Day or night.</span></h2>
<p style="margin: 20px 0 0; max-width: 560px; font-size: 17px; color: #B7C3BD">With your current numbers, <strong style="color: #F4F7F5">{{missed}} calls a month</strong> go unanswered. An AI receptionist picks up each one, so callers get help instead of a voicemail.</p>
<div style="margin-top: 30px; display: flex; flex-wrap: wrap; gap: 10px">
<a href="Demos.dc.html#demos" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 52px; padding: 0 24px; border-radius: 999px; background: #8EF0C5; color: #06090A; font-weight: 600; font-size: 15.5px">Watch our AI systems at work<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
<a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 24px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 15.5px">Book Your AI Discovery Call</a>
</div>
<p style="margin: 18px 0 0; font-size: 14.5px; color: #98A6A0">Want the details first? Read <a href="/blog/ai-receptionist-for-small-business/" class="nx-link" style="color: #8EF0C5">how an AI receptionist works for a small business</a> or see our <a href="Service-Chatbots.dc.html" class="nx-link" style="color: #8EF0C5">AI chatbots and receptionist service</a>.</p>
</div>
<ol style="flex: 1 1 460px; min-width: 0; list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">
<li style="display: flex; gap: 16px; padding: 18px 20px; border-radius: 16px; border: 1px solid rgba(255,255,255,0.08); background: #0A100E"><span aria-hidden="true" style="''' + MONO + '''; font-size: 12px; color: #8EF0C5; padding-top: 3px">01</span><span><strong style="display: block; font-size: 16px">The call is answered</strong><span style="font-size: 14.5px; color: #A3B1AA">In a natural voice, at any hour, even when your team is busy.</span></span></li>
<li style="display: flex; gap: 16px; padding: 18px 20px; border-radius: 16px; border: 1px solid rgba(255,255,255,0.08); background: #0A100E"><span aria-hidden="true" style="''' + MONO + '''; font-size: 12px; color: #8EF0C5; padding-top: 3px">02</span><span><strong style="display: block; font-size: 16px">Questions get answers</strong><span style="font-size: 14.5px; color: #A3B1AA">From information you approve: services, hours, areas and next steps.</span></span></li>
<li style="display: flex; gap: 16px; padding: 18px 20px; border-radius: 16px; border: 1px solid rgba(255,255,255,0.08); background: #0A100E"><span aria-hidden="true" style="''' + MONO + '''; font-size: 12px; color: #8EF0C5; padding-top: 3px">03</span><span><strong style="display: block; font-size: 16px">Details are captured</strong><span style="font-size: 14.5px; color: #A3B1AA">The caller's name, need and how to reach them, plus a booking link or callback.</span></span></li>
<li style="display: flex; gap: 16px; padding: 18px 20px; border-radius: 16px; border: 1px solid rgba(255,138,92,0.3); background: #0A100E"><span aria-hidden="true" style="''' + MONO + '''; font-size: 12px; color: #FF8A5C; padding-top: 3px">04</span><span><strong style="display: block; font-size: 16px">You are alerted straight away</strong><span style="font-size: 14.5px; color: #A3B1AA">A summary lands in your inbox, and a person follows up on anything complex.</span></span></li>
</ol>
</div>
</section>'''

MC_JS = '''class Component extends DCLogic {
  _faqs() { return ''' + json.dumps(MC_FAQS) + '''; }
''' + COMMON_JS + '''
  renderVals() {
    this._tool = 'missed_call_calculator';
    const F = [
      ['calls', 'Calls per week', 'All inbound calls to your business.', '', '', 50, 0, 100000, 1, false],
      ['miss', 'Calls that go unanswered', 'After hours, busy lines or no one free.', '', '%', 20, 0, 100, 1, false],
      ['gone', 'Missed callers who never get through', 'They do not leave a message or call back.', '', '%', 50, 0, 100, 1, false],
      ['conv', 'Callers who become customers', 'Of the callers you do speak to.', '', '%', 30, 0, 100, 1, false],
      ['value', 'Average value of a new customer', 'What a typical new customer spends with you.', '$', '', 300, 0, 10000000, 10, true]
    ];
    const g = (k, i) => this._num(k, F[i][5]);
    const calls = Math.max(0, g('calls', 0)), miss = this._clamp(g('miss', 1), 0, 100), gone = this._clamp(g('gone', 2), 0, 100), conv = this._clamp(g('conv', 3), 0, 100), value = Math.max(0, g('value', 4));
    const missed = calls * 52 / 12 * miss / 100;
    const lost = missed * gone / 100;
    const customers = lost * conv / 100;
    const rev = customers * value;
    return {
      fields: this._fields(F),
      missed: this._n(missed), lost: this._n(lost), customers: this._n(customers),
      revMonth: this._usd(rev), revYear: this._usd(rev * 12),
      reset: () => this.setState({ v: {} }),
      faqs: this._faqList()
    };
  }
}'''

MC_BODY = '\n'.join([
    '<!-- 1 · HERO + CALCULATOR -->',
    hero_wrap('Missed-Call Cost Calculator', hero_left(
        'FREE TOOL · 1 MINUTE', 'Missed-Call', 'Cost Calculator', 'for Small Businesses.',
        'Every unanswered call can be a customer who calls someone else. Enter five numbers to see what missed calls could be costing your business each month and each year.',
        ['Five quick numbers, no sign-up', 'Results update as you type', 'Shows exactly how the estimate is worked out'],
        'This calculator gives an estimate based only on the numbers you enter. It is not a forecast or a guarantee of results, and no personal or financial details are needed.'),
        'Missed-call cost calculator', MC_PANEL),
    '<!-- 2 · THE FIX -->', MC_FIX,
    '<!-- 3 · HOW IT IS CALCULATED -->',
    steps_section('tc-how-h', 'HOW IT IS CALCULATED', 'Simple math,', 'shown in full.', 'No hidden assumptions: these four steps turn your numbers into the estimate above.', [
        ('Missed calls a month', 'Calls per week × 52 ÷ 12 × the share of calls that go unanswered.'),
        ('Callers you never reach', 'Missed calls × the share of those callers who do not leave a message or call back.'),
        ('Customers lost', 'Callers you never reach × the share of callers who usually become customers.'),
        ('Revenue at risk', 'Customers lost × the average value of a new customer, shown per month and per year.')]),
    '<!-- 4 · FAQ -->',
    faq_section('tc-faq-h', 'Missed-call questions,', 'answered.', 'Want to talk it through? <a href="Contact.dc.html" class="nx-link" style="color: #8EF0C5">Book a discovery call</a> or try the <a href="Roi.dc.html" class="nx-link" style="color: #8EF0C5">AI automation ROI calculator</a>.'),
])

# ---------------------------------------------------------------- 2. ROI calculator
ROI_FAQS = [
    ["How does this AI automation ROI calculator work?", "It multiplies the hours your team spends on a task by the share of that work automation could take over, then values those hours at your hourly cost. From the yearly value it subtracts the running cost and the one-time setup cost, and shows how many months the setup takes to pay for itself.", "", ""],
    ["What hourly cost should I enter?", "Use the full cost of the person doing the task, not just their pay rate. Include payroll taxes, benefits and other costs of employing them. If you do the task yourself, use what your time is worth to the business.", "", ""],
    ["Why not assume automation takes over 100% of the work?", "Most good automations keep a person in the loop to check exceptions, approve messages or handle unusual cases. Entering a cautious share, such as 40% to 70%, gives a more realistic result.", "", ""],
    ["What setup and running costs should I use?", "Use a quote if you have one. Setup cost covers designing, building and testing the automation. Running cost covers the software subscriptions and usage fees it needs each month. A discovery call can give you a scoped estimate for your process.", "Book a discovery call", "Contact.dc.html"],
    ["Are my numbers sent to Nexora Studios?", "No. The calculation runs in your browser. Nothing you type is sent to or stored by Nexora Studios, and refreshing the page clears it.", "", ""],
]

ROI_TASKS = [
    ['entry', 'Data entry and copying between apps', 'AI Business Automation', 'Service-Automation.dc.html'],
    ['enquiries', 'Answering routine customer questions', 'AI Chatbots & Support', 'Service-Chatbots.dc.html'],
    ['leads', 'Following up with leads', 'AI Marketing Automation', 'Service-Marketing.dc.html'],
    ['reports', 'Building reports', 'AI Dashboards & Intelligence', 'Service-Dashboards.dc.html'],
    ['social', 'Creating and scheduling social posts', 'AI Marketing Automation', 'Service-Marketing.dc.html'],
    ['other', 'Another repetitive task', 'AI Consulting & Implementation', 'Service-Consulting.dc.html'],
]

ROI_PANEL = '''<div style="display: flex; justify-content: space-between; align-items: center; gap: 12px; ''' + MONO + '''; font-size: 12px; letter-spacing: 0.12em"><span style="color: #8EF0C5">YOUR NUMBERS</span><span style="color: #7D8B85; letter-spacing: 0.04em">Example values shown</span></div>
<h2 style="margin: 18px 0 16px; font-family: 'Inter Tight', sans-serif; font-size: clamp(22px, 2vw, 26px); font-weight: 700; letter-spacing: -0.025em">Is automating this task worth it?</h2>
<div class="tc-grid">
<div class="tc-full"><label class="tc-field" for="tc-task"><span class="tc-lab">Which task?</span><span class="tc-hint" id="tc-task-h">Pick the closest match. It changes the service we suggest, not the math.</span><span class="tc-row"><select class="tc-inp" id="tc-task" aria-describedby="tc-task-h" value="{{task}}" onChange="{{pickTask}}"><sc-for list="{{tasks}}" as="t" hint-placeholder-count="6"><option value="{{t.v}}">{{t.label}}</option></sc-for></select></span></label></div>
''' + FIELDS + '''</div>
<div aria-live="polite">
<div style="margin-top: 18px; padding: 22px 20px; border-radius: 18px; border: 1px solid rgba(142,240,197,0.4); background: rgba(142,240,197,0.07)">
<p style="margin: 0; ''' + MONO + '''; font-size: 11px; letter-spacing: 0.16em; color: #8EF0C5">VALUE OF TIME SAVED EACH YEAR</p>
<p class="tc-big" style="margin: 10px 0 0; color: #F4F7F5">{{valueYr}}</p>
<p style="margin: 8px 0 0; font-size: 15px; color: #C3D0CA">About <strong style="color: #FFFFFF">{{hoursYr}} hours a year</strong> ({{hoursWk}} a week) handed to automation.</p>
</div>
<div style="margin-top: 10px; display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 10px">
<div class="tc-stat"><b>{{payback}}</b><span>to pay back the setup cost</span></div>
<div class="tc-stat"><b>{{net1}}</b><span>net result in year one</span></div>
<div class="tc-stat"><b>{{netOn}}</b><span>net result each year after</span></div>
</div>
<sc-if value="{{noPay}}" hint-placeholder-val="{{false}}"><p class="tc-warn" style="margin: 10px 0 0">At these numbers, the running cost is higher than the value of the time saved, so this automation would not pay for itself. Try a task that takes more hours, or check the running cost.</p></sc-if>
<p style="margin: 14px 0 0; font-size: 14.5px; color: #C3D0CA">Suggested starting point: <a href="{{svcHref}}" class="nx-link" style="color: #8EF0C5; font-weight: 600">{{svcName}} ›</a></p>
</div>
<div style="margin-top: 12px; display: flex; flex-wrap: wrap; gap: 10px; align-items: center; justify-content: space-between">
<a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 48px; padding: 0 22px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 15px">Book Your AI Discovery Call</a>
<button type="button" class="tc-btn" onClick="{{reset}}">↺ Reset to examples</button>
</div>
<p style="margin: 14px 0 0; font-size: 12.5px; line-height: 1.6; color: #7D8B85">An estimate based only on the numbers you enter, not a quote, a forecast or a guarantee. Your numbers stay in this browser tab.</p>'''

ROI_JS = '''class Component extends DCLogic {
  _faqs() { return ''' + json.dumps(ROI_FAQS) + '''; }
''' + COMMON_JS + '''
  renderVals() {
    this._tool = 'ai_roi_calculator';
    const T = ''' + json.dumps(ROI_TASKS) + ''';
    const F = [
      ['hours', 'Hours spent on it each week', 'Across everyone who does this task.', '', 'hrs', 10, 0, 1000, 0.5, false],
      ['rate', 'Hourly cost of that time', 'Include taxes and benefits, not just pay.', '$', '', 25, 0, 10000, 1, false],
      ['share', 'Share automation could take over', 'Be cautious: a person usually still reviews.', '', '%', 60, 0, 100, 5, false],
      ['setup', 'One-time setup cost', 'Building and testing the automation.', '$', '', 1500, 0, 10000000, 100, false],
      ['run', 'Monthly running cost', 'Software subscriptions and usage fees.', '$', '', 50, 0, 1000000, 5, true]
    ];
    const st = this.state || {};
    const task = T.some((t) => t[0] === st.task) ? st.task : T[0][0];
    const tk = T.find((t) => t[0] === task);
    const g = (k, i) => this._num(k, F[i][5]);
    const hours = Math.max(0, g('hours', 0)), rate = Math.max(0, g('rate', 1)), share = this._clamp(g('share', 2), 0, 100), setup = Math.max(0, g('setup', 3)), run = Math.max(0, g('run', 4));
    const hoursWk = hours * share / 100, hoursYr = hoursWk * 52, valueYr = hoursYr * rate;
    const netOn = valueYr - run * 12, net1 = netOn - setup, monthlyNet = netOn / 12;
    const noPay = monthlyNet <= 0;
    let payback;
    if (noPay) payback = 'Does not pay back';
    else if (setup === 0) payback = 'Right away';
    else { const m = setup / monthlyNet; payback = m < 1 ? 'Under 1 month' : (m >= 120 ? 'Over 10 years' : (Math.round(m * 10) / 10).toLocaleString('en-US') + ' months'); }
    return {
      tasks: T.map((t) => ({ v: t[0], label: t[1] })), task,
      pickTask: (e) => { this._used(); this.setState({ task: e && e.target ? e.target.value : task }); },
      fields: this._fields(F),
      hoursWk: this._n(hoursWk), hoursYr: this._n(hoursYr), valueYr: this._usd(valueYr),
      net1: this._usd(net1), netOn: this._usd(netOn), payback, noPay,
      svcName: tk[2], svcHref: tk[3],
      reset: () => this.setState({ v: {}, task: T[0][0] }),
      faqs: this._faqList()
    };
  }
}'''

ROI_BODY = '\n'.join([
    '<!-- 1 · HERO + CALCULATOR -->',
    hero_wrap('AI Automation ROI Calculator', hero_left(
        'FREE TOOL · 1 MINUTE', 'AI Automation', 'ROI Calculator', 'for Small Businesses.',
        'Before you invest in automation, check whether it pays off. Enter the hours a task takes and what it costs to automate, and see the yearly savings and how quickly the setup pays for itself.',
        ['No sign-up, results as you type', 'Includes setup and running costs', 'Tells you plainly if it does not pay back'],
        'This calculator gives an estimate based only on the numbers you enter. It is not a quote, a forecast or a guarantee of results, and no personal or financial details are needed.'),
        'AI automation ROI calculator', ROI_PANEL),
    '<!-- 2 · HOW IT IS CALCULATED -->',
    steps_section('tc-how-h', 'HOW IT IS CALCULATED', 'Transparent math,', 'no hidden assumptions.', 'These four steps turn your numbers into the result above. Change any number to see its effect.', [
        ('Hours handed over', 'Hours per week × the share automation could take over, then × 52 for a year.'),
        ('Value of that time', 'Hours handed over each year × the hourly cost of that time.'),
        ('Net result', 'Value of the time saved − 12 months of running cost, then − the setup cost in year one.'),
        ('Payback period', 'Setup cost ÷ the monthly value left after running costs.')]),
    '<!-- 3 · FAQ -->',
    faq_section('tc-faq-h', 'ROI questions,', 'answered.', 'Not sure which task to start with? Take the <a href="Assessment.dc.html" class="nx-link" style="color: #8EF0C5">AI readiness assessment</a> or try the <a href="MissedCalls.dc.html" class="nx-link" style="color: #8EF0C5">missed-call cost calculator</a>.'),
])

# ---------------------------------------------------------------- 3. Free Tools page (feature rows, Enterprise 47-style structure, Nexora design)
# Rows show in this order. Each video is a real recording: calculator walkthroughs are screen recordings of the live calculators;
# demos are in-house Nexora systems. Add the AI receptionist recording by setting "ready": True and filling in its fields.
ROWS = [
    {"ready": True, "id": "receptionist", "eyebrow": "LISTEN · 4 DEMO CALLS", "title": "Hear an AI receptionist book the job", "desc": "Four demo calls for a plumber, a dentist, a law firm and a salon. Press play and watch the caller's details, the booking and the text to the owner appear as each call happens.", "cta": "Play a demo call", "href": "Receptionist.dc.html", "video": "/assets/receptionist-video.mp4", "poster": "/assets/receptionist-video-poster.jpg", "seconds": 35, "date": "2026-12-26", "portrait": False, "ratio": "16/9", "vlabel": "35-second video: an after-hours call, answered by AI"},
    {"ready": True, "id": "missed-calls", "eyebrow": "CALCULATOR · 1 MINUTE", "title": "What are missed calls costing your business?", "desc": "Enter your weekly calls and what a new customer is worth, and see the revenue that unanswered calls could be putting at risk each month and each year.", "cta": "Calculate my number", "href": "MissedCalls.dc.html", "video": "/assets/missed-call-video.mp4", "poster": "/assets/missed-call-video-poster.jpg", "seconds": 27, "date": "2026-12-26", "portrait": False, "ratio": "16/9", "vlabel": "27-second video: the problem, then the real calculator"},
    {"ready": True, "id": "roi", "eyebrow": "CALCULATOR · 1 MINUTE", "title": "Is automating a task worth the money?", "desc": "Add the hours a task takes, what that time costs and what automation would cost to set up and run. See the yearly savings and how many months it takes to pay back.", "cta": "Check my ROI", "href": "Roi.dc.html", "video": "/assets/roi-video.mp4", "poster": "/assets/roi-video-poster.jpg", "seconds": 28, "date": "2026-12-26", "portrait": False, "ratio": "16/9", "vlabel": "28-second video: what repetitive admin costs, then the real calculator"},
    {"ready": True, "id": "marketing", "eyebrow": "DEMO · 25 SECONDS", "title": "Watch our social media automation run", "desc": "The real system Nexora Studios uses for its own social media: content is created, captions are written for each platform, and posts are scheduled and published through Buffer.", "cta": "See AI Marketing Automation", "href": "Service-Marketing.dc.html", "video": "/assets/marketing-automation-demo.mp4", "poster": "/assets/marketing-automation-demo-poster.jpg", "seconds": 25, "date": "2026-12-22", "portrait": True, "vlabel": "In-house system, works without sound",
     "transcript": ["Content is created: a reel is built from a simple spec with 3 video clips, 5 captions, an end card and an original music bed.", "Captions for each platform: the same idea is written one way for the Facebook page and another way for the LinkedIn page.", "Scheduled and published via Buffer: the December 21 posts went out automatically to the Facebook page, the LinkedIn page and the founder's LinkedIn profile at 9:05, 9:06 and 9:32 AM ET.", "Live on the platforms: the published Facebook and LinkedIn posts, with Facebook showing \u201cPublished by Buffer\u201d.", "One content calendar: every post is planned and tracked in one place. Planned posts are hidden in this demo; only published posts are shown."]},
    {"ready": True, "id": "creative", "eyebrow": "DEMO · 20 SECONDS", "title": "See what our AI Creative Studio makes", "desc": "A short reel of content produced in-house, from UGC-style video ads and cinematic reels to carousels and social graphics, with human creative direction throughout.", "cta": "See AI Creative Studio", "href": "Service-Creative.dc.html", "video": "/assets/creative-portfolio.mp4", "poster": "/assets/creative-portfolio-poster.jpg?v=2", "seconds": 20, "date": "2026-12-22", "portrait": True, "vlabel": "In-house samples, captions on screen", "transcript": []},
]
DEMOS = ROWS  # used by the page head for VideoObject schema

FT_FAQS = [
    ["Are these tools really free?", "Yes. Every tool on this page is free to use, with no sign-up, no email address and no trial. They exist so you can see what AI and automation could be worth to your business before you spend anything.", "", ""],
    ["Do you see or store the numbers I enter?", "No. The calculators and the assessment run entirely in your browser. Nothing you type is sent to or stored by Nexora Studios, and refreshing the page clears it.", "", ""],
    ["Which tool should I start with?", "If phone calls bring in your customers, start with the missed-call cost calculator. If your team loses hours to repetitive admin, try the ROI calculator. If you are not sure where AI fits yet, take the AI readiness assessment.", "", ""],
    ["Are the demo videos real?", "Yes. The calculator walkthroughs are screen recordings of the calculators on this site, and the demos show systems Nexora Studios built and runs for itself. None of them are client projects, and none are mockups.", "", ""],
    ["Who are these tools for?", "Owners and managers of small and growing businesses who want a practical, numbers-first view of AI before deciding anything. No technical knowledge is needed.", "Book a discovery call", "Contact.dc.html"],
]

FT_CSS = """
.ft-row{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,4vw,56px);align-items:center;padding:clamp(22px,3.2vw,44px);border-radius:30px;border:1px solid rgba(255,255,255,0.08);background:linear-gradient(180deg,#0B1210,#080D0C)}
.ft-row[data-first="true"]{border-color:rgba(142,240,197,0.32);background:radial-gradient(circle at 85% 15%,rgba(20,82,58,0.45),rgba(6,9,10,0) 55%),linear-gradient(180deg,#0B1411,#080D0C)}
.ft-row[data-flip="true"] .ft-media{order:-1}
.ft-media{min-width:0;border-radius:22px;border:1px solid rgba(255,255,255,0.1);background:#050807;overflow:hidden}
.ft-media video{display:block;width:100%;height:auto;background:#000}
.ft-media[data-portrait="true"]{justify-self:center;width:min(100%,330px)}
.ft-media[data-portrait="true"] video{aspect-ratio:9/16}
.ft-media[data-portrait="false"] video{aspect-ratio:16/10}
.ft-vlabel{display:block;padding:12px 16px;font-size:13px;color:#8E9B95;border-top:1px solid rgba(255,255,255,0.06)}
.ft-pill{display:inline-flex;align-items:center;gap:8px;min-height:52px;padding:0 26px;border-radius:999px;background:#8EF0C5;color:#06090A;font-weight:600;font-size:15.5px;transition:transform .2s,box-shadow .2s}
.ft-pill:hover{transform:translateY(-2px);box-shadow:0 12px 30px rgba(142,240,197,0.25)}
.ft-pill:focus-visible{outline:2px solid #8EF0C5;outline-offset:3px}
.ft-small{display:flex;flex-direction:column;padding:clamp(24px,3vw,34px);border-radius:26px;border:1px solid rgba(255,255,255,0.08);background:#0A100E;color:#F4F7F5;transition:border-color .2s,transform .2s}
.ft-small:hover{border-color:rgba(142,240,197,0.4);transform:translateY(-2px)}
.ft-ico{width:52px;height:52px;border-radius:14px;border:1px solid rgba(142,240,197,0.35);background:rgba(142,240,197,0.07);display:grid;place-items:center;color:#8EF0C5}
.ft-faq{border-bottom:1px solid rgba(255,255,255,0.1)}
.ft-faq summary{display:flex;justify-content:space-between;align-items:center;gap:18px;padding:24px 0;min-height:44px;cursor:pointer;font-family:'Inter Tight',sans-serif;font-size:clamp(18px,1.7vw,21px);font-weight:600;list-style:none}
.ft-faq summary::-webkit-details-marker{display:none}
.ft-faq .ft-pm{flex-shrink:0;color:#8EF0C5;font-size:24px;line-height:1;transition:transform .2s}
.ft-faq[open] .ft-pm{transform:rotate(45deg)}
.ft-tr summary{cursor:pointer;min-height:44px;display:inline-flex;align-items:center;font-size:14px;font-weight:600;color:#8EF0C5}
@media (max-width:900px){.ft-row{grid-template-columns:minmax(0,1fr)}.ft-row[data-flip="true"] .ft-media{order:0}}
@media (prefers-reduced-motion:reduce){.ft-pill,.ft-small,.ft-faq .ft-pm{transition:none}}
"""
CSS = CSS + FT_CSS

ICON = lambda paths: '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + ''.join(f'<path d="{p}"/>' for p in paths) + '</svg>'

DG_BODY = f'''<!-- 1 · HERO -->
<section aria-labelledby="dg-h1" style="position: relative; padding: 48px 32px 56px; overflow: hidden">
{BG_SVG}
<div style="position: relative; max-width: 1240px; margin: 0 auto">
{crumbs('Free Tools')}
<p class="nx-in" style="margin: 36px 0 0; display: inline-flex; align-items: center; gap: 10px; padding: 8px 16px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.35); background: rgba(142,240,197,0.06); {MONO}; font-size: 12px; letter-spacing: 0.14em; color: #8EF0C5">100% FREE · NO SIGN-UP · RUNS IN YOUR BROWSER</p>
<h1 id="dg-h1" class="nx-in" style="margin: 26px 0 0; max-width: 1000px; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(42px, 5.6vw, 80px); line-height: 0.98; letter-spacing: -0.05em; animation-delay: .1s">Free AI tools for <span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 50%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">small businesses.</span></h1>
<p class="nx-in" style="margin: 26px 0 0; max-width: 640px; font-size: 18.5px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Find out what AI and automation could be worth to your business before you spend anything. Put a number on missed calls, check the payback of automating a task, and watch real systems we built at work.</p>
</div>
</section>

<!-- 2 · FEATURE ROWS -->
<section aria-label="Free tools and demos" style="padding: 0 32px 40px">
<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-direction: column; gap: 20px">
<sc-for list="{{{{rows}}}}" as="r" hint-placeholder-count="4"><article class="ft-row" id="{{{{r.id}}}}" data-first="{{{{r.first}}}}" data-flip="{{{{r.flip}}}}" aria-labelledby="{{{{r.hid}}}}">
<div style="min-width: 0">
<p style="margin: 0; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">{{{{r.eyebrow}}}}</p>
<h2 id="{{{{r.hid}}}}" style="margin: 16px 0 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(28px, 3vw, 42px); line-height: 1.06; letter-spacing: -0.035em">{{{{r.title}}}}</h2>
<p style="margin: 16px 0 0; max-width: 520px; font-size: 16.5px; line-height: 1.65; color: #A3B1AA">{{{{r.desc}}}}</p>
<a href="{{{{r.href}}}}" class="ft-pill" style="margin-top: 28px">{{{{r.cta}}}} <span aria-hidden="true">›</span></a>
<sc-if value="{{{{r.hasTr}}}}" hint-placeholder-val="{{{{false}}}}"><details class="ft-tr" style="margin-top: 14px"><summary>Read the video transcript</summary><ol style="margin: 4px 0 0; padding-left: 20px; display: flex; flex-direction: column; gap: 6px; font-size: 14px; color: #A3B1AA"><sc-for list="{{{{r.tr}}}}" as="t" hint-placeholder-count="3"><li>{{{{t.t}}}}</li></sc-for></ol></details></sc-if>
</div>
<figure class="ft-media" data-portrait="{{{{r.portrait}}}}" style="margin: 0"><video style="aspect-ratio: {{{{r.ratio}}}}" controls playsinline preload="none" poster="{{{{r.poster}}}}" aria-label="{{{{r.aria}}}}"><source src="{{{{r.video}}}}" type="video/mp4"></video><figcaption class="ft-vlabel">{{{{r.vlabel}}}}</figcaption></figure>
</article></sc-for>

<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 320px), 1fr)); gap: 20px">
<a href="Assessment.dc.html" class="ft-small"><span class="ft-ico">{ICON(['M9 11l3 3L22 4', 'M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11'])}</span><span style="margin-top: 22px; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">ASSESSMENT · 2 MINUTES</span><strong style="margin-top: 12px; font-family: 'Inter Tight', sans-serif; font-size: clamp(22px, 2vw, 27px); letter-spacing: -0.025em">AI readiness assessment</strong><span style="margin-top: 10px; font-size: 15.5px; color: #A3B1AA">Six multiple-choice questions that show your readiness stage and the best place to start with AI.</span><span style="margin-top: 20px; color: #8EF0C5; font-weight: 600">Take the assessment ›</span></a>
<a href="Main.dc.html#assessment" class="ft-small"><span class="ft-ico">{ICON(['M12 2a7 7 0 0 0-4 12.7c.6.5 1 1.3 1 2.3h6c0-1 .4-1.8 1-2.3A7 7 0 0 0 12 2z', 'M9 18h6', 'M10 22h4'])}</span><span style="margin-top: 22px; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">QUICK CHECK · 30 SECONDS</span><strong style="margin-top: 12px; font-family: 'Inter Tight', sans-serif; font-size: clamp(22px, 2vw, 27px); letter-spacing: -0.025em">Which AI system should you build first?</strong><span style="margin-top: 10px; font-size: 15.5px; color: #A3B1AA">Four quick answers about your business give you an instant starting suggestion.</span><span style="margin-top: 20px; color: #8EF0C5; font-weight: 600">Do the quick check ›</span></a>
</div>
</div>
</section>

<!-- 3 · FAQ -->
<section aria-labelledby="ft-faq-h" style="padding: 100px 32px 40px">
<div style="max-width: 1240px; margin: 0 auto">
<p style="margin: 0 0 18px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">FAQ</p>
<h2 id="ft-faq-h" style="{H2}">Questions about <span style="font-weight: 300; color: #8E9B95">our free tools.</span></h2>
<div style="margin-top: 36px; border-top: 1px solid rgba(255,255,255,0.1)">
<sc-for list="{{{{faqs}}}}" as="q" hint-placeholder-count="5"><details class="ft-faq"><summary>{{{{q.q}}}}<span class="ft-pm" aria-hidden="true">+</span></summary><p style="margin: 0 0 24px; max-width: 880px; font-size: 16px; color: #A3B1AA">{{{{q.a}}}}</p><sc-if value="{{{{q.has}}}}" hint-placeholder-val="{{{{false}}}}"><a href="{{{{q.href}}}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -12px 0 14px; color: #8EF0C5; font-size: 15px; font-weight: 600">{{{{q.label}}}} ›</a></sc-if></details></sc-for>
</div>
</div>
</section>

<!-- 4 · CTA -->
<section aria-labelledby="ft-cta-h" style="padding: 60px 32px 120px">
<div style="box-sizing: border-box; max-width: 1240px; margin: 0 auto; padding: clamp(30px, 4.5vw, 56px); border-radius: 30px; border: 1px solid rgba(142,240,197,0.28); background: radial-gradient(circle at 92% 20%, rgba(255,106,43,0.14), rgba(6,9,10,0) 50%), radial-gradient(circle at 10% 100%, rgba(20,82,58,0.5), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 460px; min-width: 0"><h2 id="ft-cta-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(30px, 3.4vw, 46px); font-weight: 700; line-height: 1.05; letter-spacing: -0.04em">Prefer to talk it through?</h2><p style="margin: 14px 0 0; max-width: 560px; font-size: 16.5px; color: #A3B1AA">Book a free 30-minute call. We will look at where your time and enquiries go, and tell you honestly where AI would help and where it would not.</p></div>
<a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 54px; padding: 0 28px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 16px">Book Your AI Discovery Call<svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></a>
</div>
</section>'''

DG_JS = """class Component extends DCLogic {
  renderVals() {
    const R = """ + json.dumps(ROWS) + """;
    const F = """ + json.dumps(FT_FAQS) + """;
    const rows = R.filter((r) => r.ready);
    return {
      rows: rows.map((r, i) => ({
        id: r.id, hid: 'ft-' + r.id, first: i === 0 ? 'true' : 'false', flip: i % 2 ? 'true' : 'false',
        eyebrow: r.eyebrow, title: r.title, desc: r.desc, cta: r.cta, href: r.href,
        video: r.video, poster: r.poster, portrait: r.portrait ? 'true' : 'false', ratio: r.ratio || '9/16', vlabel: r.vlabel,
        aria: r.title + ' (video, ' + r.seconds + ' seconds)',
        tr: (r.transcript || []).map((t) => ({ t })), hasTr: !!(r.transcript && r.transcript.length)
      })),
      faqs: F.map(([q, a, label, href]) => ({ q, a, label, href, has: !!href }))
    };
  }
}"""

# ---------------------------------------------------------------- 1b. missed-call page v2 (Enterprise 47-style layout, Nexora design)
MC_CSS = """
.mc-card{box-sizing:border-box;border-radius:28px;border:1px solid rgba(255,255,255,0.09);background:linear-gradient(180deg,#0B1210,#080D0C);padding:clamp(22px,3vw,36px)}
.mc-res{border-color:rgba(142,240,197,0.32);background:radial-gradient(circle at 85% 0%,rgba(20,82,58,0.55),rgba(6,9,10,0) 55%),radial-gradient(circle at 0% 100%,rgba(255,106,43,0.08),rgba(6,9,10,0) 50%),#0A100E}
.mc-sl{display:block;margin-top:22px}
.mc-sl-top{display:flex;justify-content:space-between;align-items:baseline;gap:12px;font-size:15.5px;font-weight:500;color:#E6EDEA}
.mc-sl-top b{font-family:'JetBrains Mono',monospace;font-size:15px;font-weight:500;color:#F4F7F5}
.mc-range{-webkit-appearance:none;appearance:none;width:100%;height:30px;margin:8px 0 0;background:transparent;cursor:pointer}
.mc-range:focus{outline:none}
.mc-range::-webkit-slider-runnable-track{height:6px;border-radius:6px;background:linear-gradient(90deg,#8EF0C5 0%,#8EF0C5 var(--p),rgba(255,255,255,0.12) var(--p))}
.mc-range::-moz-range-track{height:6px;border-radius:6px;background:linear-gradient(90deg,#8EF0C5 0%,#8EF0C5 var(--p),rgba(255,255,255,0.12) var(--p))}
.mc-range::-webkit-slider-thumb{-webkit-appearance:none;width:24px;height:24px;margin-top:-9px;border-radius:50%;background:#06090A;border:3px solid #8EF0C5;box-shadow:0 0 0 6px rgba(142,240,197,0.12)}
.mc-range::-moz-range-thumb{width:18px;height:18px;border-radius:50%;background:#06090A;border:3px solid #8EF0C5}
.mc-range:focus-visible::-webkit-slider-thumb{box-shadow:0 0 0 4px rgba(142,240,197,0.45)}
.mc-hint{margin:2px 0 0;font-size:12.5px;line-height:1.5;color:#7D8B85}
.mc-sel,.mc-num{box-sizing:border-box;width:100%;min-height:52px;margin-top:10px;padding:0 16px;border-radius:14px;border:1px solid rgba(255,255,255,0.14);background:#06090A;color:#F4F7F5;font:inherit;font-size:16px}
.mc-num{font-size:18px;font-weight:600;font-variant-numeric:tabular-nums}
.mc-sel:focus,.mc-num:focus{outline:2px solid #8EF0C5;outline-offset:1px;border-color:transparent}
.mc-big{font-family:'Inter Tight',sans-serif;font-weight:700;font-size:clamp(48px,6.4vw,88px);line-height:0.95;letter-spacing:-0.05em;font-variant-numeric:tabular-nums}
.mc-tile{padding:16px 18px;border-radius:16px;border:1px solid rgba(255,255,255,0.09);background:rgba(6,9,10,0.55)}
.mc-tile span{display:block;font-size:13px;color:#98A6A0}
.mc-tile b{display:block;margin-top:6px;font-family:'Inter Tight',sans-serif;font-size:26px;font-weight:700;letter-spacing:-0.02em;font-variant-numeric:tabular-nums}
.mc-bar{height:10px;border-radius:10px;background:rgba(255,255,255,0.08);overflow:hidden}
.mc-bar i{display:block;height:100%;border-radius:10px;transition:width .35s cubic-bezier(.2,.7,.2,1)}
.mc-share{display:inline-flex;align-items:center;min-height:40px;padding:0 14px;border-radius:12px;border:1px solid rgba(255,255,255,0.14);background:transparent;color:#C8D3CE;font:inherit;font-size:13.5px;cursor:pointer}
.mc-share:hover{border-color:rgba(142,240,197,0.45);color:#F4F7F5}
.mc-share:focus-visible{outline:2px solid #8EF0C5;outline-offset:2px}
.mc-vid{border-radius:24px;border:1px solid rgba(142,240,197,0.28);background:#050807;overflow:hidden;box-shadow:0 40px 100px rgba(0,0,0,0.5)}
.mc-vid video{display:block;width:100%;height:auto;aspect-ratio:16/9;background:#000}
.mc-math{padding:26px 26px 28px;border-radius:22px;border:1px solid rgba(255,255,255,0.08);background:#0A100E}
.mc-grid2{display:grid;grid-template-columns:minmax(0,0.95fr) minmax(0,1.05fr);gap:20px;align-items:start}
.mc-sticky{position:sticky;top:96px}
@media (max-width:960px){.mc-grid2{grid-template-columns:minmax(0,1fr)}.mc-sticky{position:static}}
@media (prefers-reduced-motion:reduce){.mc-bar i{transition:none}}
"""
CSS = CSS + MC_CSS

MC_FAQS = [
    ["Why do missed calls matter so much for a small business?", "Many people who call a small business are ready to book or buy, and if nobody answers they often try the next business on the list instead. Each unanswered call can be a lost job, appointment or sale, which is why the cost adds up quickly over a year.", "", ""],
    ["How can I find my real missed-call rate?", "Most phone systems and carriers show total and missed calls in a call log or report. Look at one normal week, including evenings, weekends and lunch breaks, and divide missed calls by total calls. That percentage is the number to use in the calculator.", "", ""],
    ["Where do the industry starting numbers come from?", "They are example starting values to save you typing, not industry research or averages. Move every slider to match your own business before you rely on the result.", "", ""],
    ["Is this calculator accurate?", "It is only as accurate as the numbers you enter, and it is an estimate, not a forecast. Some callers do leave a message or call back, which is why the calculator lets you set how many do not. Use the result as a sense of scale.", "", ""],
    ["What does an AI receptionist actually do?", "It answers your calls in a natural voice at any hour, answers common questions from information you approve, takes the caller's details, offers a booking or callback, and sends you a summary straight away. Anything complex goes to a person.", "See our AI receptionist service", "Service-Chatbots.dc.html"],
    ["Do you store the numbers I enter?", "No. The calculation runs in your browser. Nothing is sent to or stored by Nexora Studios. If you use the share buttons, your numbers are included in the link you share, and nowhere else.", "", ""],
]

# example starting values per business type: calls/week, % unanswered, % new customers, % you would win, % who never call back, customer value
MC_IND = [
    ["home", "Home services (plumbing, HVAC, electrical)", 70, 22, 45, 35, 60, 420],
    ["dental", "Dental and medical practices", 110, 15, 30, 55, 50, 260],
    ["legal", "Law firms", 40, 25, 55, 25, 70, 1500],
    ["salon", "Salons and spas", 80, 20, 35, 50, 55, 95],
    ["realestate", "Real estate", 35, 30, 60, 15, 65, 2500],
    ["restaurant", "Restaurants and catering", 120, 25, 30, 55, 60, 70],
    ["other", "Other local business", 50, 20, 40, 35, 60, 300],
]

MC_SLIDE = """<sc-for list="{{sliders}}" as="f" hint-placeholder-count="5"><label class="mc-sl" for="{{f.id}}"><span class="mc-sl-top">{{f.label}}<b>{{f.show}}</b></span><input class="mc-range" id="{{f.id}}" type="range" min="{{f.min}}" max="{{f.max}}" step="{{f.step}}" value="{{f.val}}" style="--p: {{f.pct}}" aria-describedby="{{f.hid}}" aria-valuetext="{{f.show}}" onChange="{{f.set}}"><p class="mc-hint" id="{{f.hid}}">{{f.hint}}</p></label></sc-for>"""

MC_BODY = f'''<!-- 1 · HERO + VIDEO -->
<section aria-labelledby="mc-h1" style="position: relative; padding: 44px 32px 64px; overflow: hidden">
{BG_SVG}
<div style="position: relative; max-width: 1240px; margin: 0 auto">
<nav aria-label="Breadcrumb" class="nx-in" style="{MONO}; font-size: 12px; letter-spacing: 0.08em; color: #7D8B85"><ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 10px"><li><a href="Main.dc.html" class="nx-link" style="color: #98A6A0">Home</a></li><li aria-hidden="true">/</li><li><a href="Demos.dc.html" class="nx-link" style="color: #98A6A0">Free Tools</a></li><li aria-hidden="true">/</li><li aria-current="page" style="color: #E6EDEA">Missed-Call Cost Calculator</li></ol></nav>
<div style="margin-top: 34px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 460px), 1fr)); gap: 40px 56px; align-items: center">
<div style="min-width: 0">
<p class="nx-in" style="margin: 0; display: inline-flex; padding: 8px 16px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.35); background: rgba(142,240,197,0.06); {MONO}; font-size: 12px; letter-spacing: 0.14em; color: #8EF0C5">FREE TOOL · 30 SECONDS · NO SIGN-UP</p>
<h1 id="mc-h1" class="nx-in" style="margin: 24px 0 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(40px, 4.8vw, 68px); line-height: 1; letter-spacing: -0.05em; animation-delay: .1s">How much are <span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 55%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">missed calls</span> costing your business?</h1>
<p class="nx-in" style="margin: 24px 0 0; max-width: 560px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Every unanswered call can be a customer who rings someone else instead. Move the sliders to match your business and see what missed calls could be costing you each year.</p>
</div>
<figure class="mc-vid nx-in" style="margin: 0; animation-delay: .2s"><video controls playsinline preload="metadata" poster="/assets/missed-call-video-poster.jpg" aria-label="27-second video: what missed calls cost a small business, and how to use this calculator"><source src="/assets/missed-call-video.mp4" type="video/mp4"></video><figcaption style="display: flex; justify-content: space-between; gap: 12px; padding: 14px 18px; font-size: 14px"><strong style="font-weight: 600; color: #F4F7F5">Watch in 27 seconds</strong><span style="color: #8E9B95">Then try it yourself below</span></figcaption></figure>
</div>
</div>
</section>

<!-- 2 · CALCULATOR -->
<section aria-label="Missed-call cost calculator" style="padding: 0 32px 40px">
<div class="mc-grid2" style="max-width: 1240px; margin: 0 auto">
<div class="mc-card">
<h2 style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: 26px; font-weight: 700; letter-spacing: -0.025em">Your business</h2>
<p style="margin: 6px 0 0; font-size: 14.5px; color: #98A6A0">Pick the closest business type, then move every slider to match your real numbers.</p>
<label for="mc-ind" style="display: block; margin-top: 22px; font-size: 15.5px; font-weight: 500; color: #E6EDEA">Business type<select class="mc-sel" id="mc-ind" value="{{{{ind}}}}" onChange="{{{{pickInd}}}}" aria-describedby="mc-ind-h"><sc-for list="{{{{inds}}}}" as="o" hint-placeholder-count="7"><option value="{{{{o.v}}}}">{{{{o.label}}}}</option></sc-for></select></label>
<p class="mc-hint" id="mc-ind-h" style="margin-top: 8px">Example starting values only, not industry data.</p>
{MC_SLIDE}
<label for="mc-value" style="display: block; margin-top: 22px; font-size: 15.5px; font-weight: 500; color: #E6EDEA">Average value of a new customer ($)<input class="mc-num" id="mc-value" type="number" inputmode="decimal" min="0" step="10" value="{{{{value}}}}" aria-describedby="mc-value-h" onChange="{{{{setValue}}}}"></label>
<p class="mc-hint" id="mc-value-h" style="margin-top: 8px">Use the first job, or what a customer is worth over a year if they come back.</p>
</div>

<div class="mc-card mc-res mc-sticky" aria-live="polite">
<p style="margin: 0; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">ESTIMATED REVENUE AT RISK</p>
<p style="margin: 14px 0 0; display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 14px"><span class="mc-big">{{{{year}}}}</span><span style="font-family: 'Inter Tight', sans-serif; font-size: 26px; font-weight: 500; color: #A3B1AA">per year</span></p>
<p style="margin: 10px 0 0; font-size: 16px; color: #C3D0CA">About <strong style="color: #FFFFFF">{{{{month}}}}</strong> a month, or <strong style="color: #FFFFFF">{{{{week}}}}</strong> every week.</p>
<div style="margin-top: 22px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">
<div class="mc-tile"><span>Missed calls a year</span><b>{{{{missedYr}}}}</b></div>
<div class="mc-tile"><span>New customers lost</span><b>{{{{lostYr}}}}</b></div>
<div class="mc-tile"><span>Lost per missed call</span><b>{{{{perCall}}}}</b></div>
</div>
<div style="margin-top: 24px">
<p style="margin: 0 0 8px; display: flex; justify-content: space-between; font-size: 14px; color: #C3D0CA"><span>Calls answered today</span><b style="font-weight: 600; color: #F4F7F5">{{{{answered}}}}</b></p>
<div class="mc-bar"><i style="width: {{{{answeredW}}}}; background: linear-gradient(90deg, #FF8A5C, #FFB28F)"></i></div>
<p style="margin: 16px 0 8px; display: flex; justify-content: space-between; font-size: 14px; color: #C3D0CA"><span>With an AI receptionist answering 24/7</span><b style="font-weight: 600; color: #8EF0C5">every call</b></p>
<div class="mc-bar"><i style="width: 100%; background: linear-gradient(90deg, #8EF0C5, #C9F7E2)"></i></div>
</div>
<div style="margin-top: 26px; display: flex; flex-wrap: wrap; gap: 10px">
<a href="Service-Chatbots.dc.html" class="ft-pill">See how an AI receptionist works ›</a>
<a href="Contact.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 22px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 500; font-size: 15px">Book a free discovery call</a>
</div>
<div style="margin-top: 20px; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 13.5px; color: #8E9B95"><span style="margin-right: 4px">Share your result:</span><button type="button" class="mc-share" onClick="{{{{copy}}}}">{{{{copyLabel}}}}</button><a class="mc-share" href="{{{{liHref}}}}" target="_blank" rel="noopener noreferrer" aria-label="Share on LinkedIn (opens in a new tab)">LinkedIn</a><a class="mc-share" href="{{{{fbHref}}}}" target="_blank" rel="noopener noreferrer" aria-label="Share on Facebook (opens in a new tab)">Facebook</a></div>
<p style="margin: 18px 0 0; font-size: 12.5px; line-height: 1.6; color: #7D8B85">This is an estimate based only on the numbers you enter. It is not a forecast or a guarantee of results. Nothing you type is stored or sent anywhere.</p>
</div>
</div>
</section>

<!-- 3 · HOW THE MATH WORKS -->
<section aria-labelledby="mc-math-h" style="padding: 90px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="mc-math-h" style="{H2}">How the math works</h2>
<ol style="list-style: none; margin: 36px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 16px">
<li class="mc-math"><span style="{MONO}; font-size: 13px; color: #8EF0C5">01</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">Missed calls</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Calls per week × 52 weeks × the share of calls that go unanswered.</p></li>
<li class="mc-math"><span style="{MONO}; font-size: 13px; color: #8EF0C5">02</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">Customers lost</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Missed calls × the share who never call back × the share who were new customers × the share you would normally win.</p></li>
<li class="mc-math"><span style="{MONO}; font-size: 13px; color: #FF8A5C">03</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">Revenue at risk</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Customers lost × the average value of a new customer, shown per year, per month and per week.</p></li>
</ol>
</div>
</section>

<!-- 4 · FAQ -->
<section aria-labelledby="mc-faq-h" style="padding: 90px 32px 40px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="mc-faq-h" style="{H2}">Questions small business owners ask</h2>
<div style="margin-top: 32px; border-top: 1px solid rgba(255,255,255,0.1)">
<sc-for list="{{{{faqs}}}}" as="q" hint-placeholder-count="6"><details class="ft-faq"><summary>{{{{q.q}}}}<span class="ft-pm" aria-hidden="true">+</span></summary><p style="margin: 0 0 24px; max-width: 880px; font-size: 16px; color: #A3B1AA">{{{{q.a}}}}</p><sc-if value="{{{{q.has}}}}" hint-placeholder-val="{{{{false}}}}"><a href="{{{{q.href}}}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -12px 0 14px; color: #8EF0C5; font-size: 15px; font-weight: 600">{{{{q.label}}}} ›</a></sc-if></details></sc-for>
</div>
</div>
</section>

<!-- 5 · CTA -->
<section aria-labelledby="mc-cta-h" style="padding: 60px 32px 120px">
<div style="box-sizing: border-box; max-width: 1240px; margin: 0 auto; padding: clamp(30px, 4.5vw, 56px); border-radius: 30px; border: 1px solid rgba(142,240,197,0.28); background: radial-gradient(circle at 92% 20%, rgba(255,106,43,0.14), rgba(6,9,10,0) 50%), radial-gradient(circle at 10% 100%, rgba(20,82,58,0.5), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 460px; min-width: 0"><h2 id="mc-cta-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(30px, 3.4vw, 46px); font-weight: 700; line-height: 1.05; letter-spacing: -0.04em">Stop losing callers after hours.</h2><p style="margin: 14px 0 0; max-width: 560px; font-size: 16.5px; color: #A3B1AA">On a free 30-minute call we will look at your calls and follow-ups, and tell you honestly whether an AI receptionist would pay for itself.</p></div>
<a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 54px; padding: 0 28px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 16px">Book Your AI Discovery Call</a>
</div>
</section>'''

MC_JS = """class Component extends DCLogic {
  _ind() { return """ + json.dumps(MC_IND) + """; }
  _keys() { return ['calls', 'miss', 'newc', 'win', 'gone']; }
  _base() { const st = this.state || {}; const I = this._ind(); const row = I.find((r) => r[0] === st.ind) || I[0]; return row; }
  _val(k) {
    const st = this.state || {}; const row = this._base(); const i = this._keys().indexOf(k);
    const d = k === 'value' ? row[7] : row[2 + i];
    const v = st.v && k in st.v ? st.v[k] : d; const x = parseFloat(v); return isFinite(x) ? x : 0;
  }
  _used() { if (this._u) return; this._u = true; try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'missed_call_calculator' } })); } catch (e) {} }
  _patch(p) { this._used(); this._dirty = true; const st = this.state || {}; this.setState({ v: Object.assign({}, st.v || {}, p) }); }
  componentDidMount() {
    try {
      const q = new URLSearchParams(location.search); const I = this._ind(); const v = {};
      const map = { c: 'calls', m: 'miss', n: 'newc', w: 'win', g: 'gone', v: 'value' };
      Object.keys(map).forEach((k) => { if (q.has(k) && isFinite(parseFloat(q.get(k)))) v[map[k]] = q.get(k); });
      const ind = q.get('i');
      if (Object.keys(v).length || (ind && I.some((r) => r[0] === ind))) this.setState({ ind: I.some((r) => r[0] === ind) ? ind : I[0][0], v });
    } catch (e) {}
  }
  componentDidUpdate() {
    if (!this._dirty) return; this._dirty = false;
    try { history.replaceState(null, '', location.pathname + '?' + this._query()); } catch (e) {}
  }
  _query() {
    const st = this.state || {}; const I = this._ind();
    return 'i=' + (st.ind || I[0][0]) + '&c=' + this._val('calls') + '&m=' + this._val('miss') + '&n=' + this._val('newc') + '&w=' + this._val('win') + '&g=' + this._val('gone') + '&v=' + this._val('value');
  }
  _usd(n) { return '$' + Math.round(n).toLocaleString('en-US'); }
  renderVals() {
    const st = this.state || {}; const I = this._ind();
    const ind = I.some((r) => r[0] === st.ind) ? st.ind : I[0][0];
    const S = [
      ['calls', 'Inbound calls per week', 5, 500, 5, '', 'All calls to your business in a normal week.'],
      ['miss', 'Calls that go unanswered', 0, 60, 1, '%', 'Include evenings, weekends, lunch and calls while you are on a job. Not sure? Check one week of your call log.'],
      ['gone', 'Missed callers who never call back', 0, 100, 5, '%', 'They do not leave a message or try again.'],
      ['newc', 'Missed callers who were new customers', 0, 100, 5, '%', 'Rather than existing customers or other calls.'],
      ['win', 'New callers you would normally win', 0, 100, 5, '%', 'When you do get to speak to them.']
    ];
    const calls = Math.max(0, this._val('calls')), miss = Math.min(100, Math.max(0, this._val('miss'))), gone = Math.min(100, Math.max(0, this._val('gone'))),
      newc = Math.min(100, Math.max(0, this._val('newc'))), win = Math.min(100, Math.max(0, this._val('win'))), value = Math.max(0, this._val('value'));
    const missedYr = calls * 52 * miss / 100;
    const lostYr = missedYr * gone / 100 * newc / 100 * win / 100;
    const year = lostYr * value;
    let url = 'https://ai.nexorastudios.me/tools/missed-call-calculator/';
    const shareUrl = url + '?' + this._query();
    return {
      inds: I.map((r) => ({ v: r[0], label: r[1] })), ind,
      pickInd: (e) => { this._used(); this._dirty = true; this.setState({ ind: e && e.target ? e.target.value : ind, v: {}, copied: false }); },
      sliders: S.map(([k, label, min, max, step, suf, hint]) => {
        const val = this._val(k); const pct = Math.round((Math.min(max, Math.max(min, val)) - min) / (max - min) * 100);
        return { id: 'mc-' + k, hid: 'mc-' + k + '-h', label, min, max, step, val: String(val), pct: pct + '%', show: (suf === '%' ? val + '%' : val.toLocaleString('en-US')), hint,
          set: (e) => this._patch({ [k]: e && e.target ? e.target.value : val }) };
      }),
      value: String(this._val('value')), setValue: (e) => this._patch({ value: e && e.target ? e.target.value : '' }),
      year: this._usd(year), month: this._usd(year / 12), week: this._usd(year / 52),
      missedYr: Math.round(missedYr).toLocaleString('en-US'), lostYr: Math.round(lostYr).toLocaleString('en-US'),
      perCall: missedYr > 0 ? this._usd(year / missedYr) : '$0',
      answered: Math.round(100 - miss) + '%', answeredW: Math.round(100 - miss) + '%',
      copyLabel: st.copied ? 'Link copied' : 'Copy link',
      copy: () => { try { navigator.clipboard.writeText(shareUrl).then(() => this.setState({ copied: true })); } catch (e) {} },
      liHref: 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(shareUrl),
      fbHref: 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(shareUrl),
      faqs: """ + json.dumps(MC_FAQS) + """.map(([q, a, label, href]) => ({ q, a, label, href, has: !!href }))
    };
  }
}"""

# ---------------------------------------------------------------- 2b. ROI page v2 (same layout as the missed-call page)
ROI2_FAQS = [
    ["How does this AI automation ROI calculator work?", "It multiplies the hours a task takes each week by the share of that work automation could take over, then values those hours at your hourly cost. From that yearly value it subtracts the running cost and the one-time setup cost, and shows how many months the setup takes to pay for itself.", "", ""],
    ["What hourly cost should I enter?", "Use the full cost of the person doing the task, not just their pay rate. Include payroll taxes, benefits and other costs of employing them. If you do the task yourself, use what an hour of your time is worth to the business.", "", ""],
    ["Why not assume automation takes over 100% of the work?", "Good automations usually keep a person in the loop to check exceptions, approve messages or handle unusual cases. A cautious share, such as 40% to 70%, gives a more realistic result.", "", ""],
    ["Where do the task starting numbers come from?", "They are example starting values to save you typing, not industry research or averages. Move every slider and change both costs to match your own business before you rely on the result.", "", ""],
    ["What setup and running costs should I use?", "Use a quote if you have one. Setup cost covers designing, building and testing the automation. Running cost covers the software subscriptions and usage fees it needs each month. A discovery call can give you a scoped estimate for your process.", "Book a discovery call", "Contact.dc.html"],
    ["Do you store the numbers I enter?", "No. The calculation runs in your browser. Nothing is sent to or stored by Nexora Studios. If you use the share buttons, your numbers are included in the link you share, and nowhere else.", "", ""],
]
# example starting values per task: hours/week, hourly cost, share automated, setup, monthly
ROI2_TASKS = [
    ["entry", "Data entry and copying between apps", 8, 28, 70, 1500, 40, "AI Business Automation", "Service-Automation.dc.html"],
    ["enquiries", "Answering routine customer questions", 12, 25, 60, 2000, 80, "AI Chatbots & Support", "Service-Chatbots.dc.html"],
    ["leads", "Following up with leads", 6, 35, 60, 1500, 50, "AI Marketing Automation", "Service-Marketing.dc.html"],
    ["reports", "Building weekly reports", 5, 40, 80, 1200, 30, "AI Dashboards & Intelligence", "Service-Dashboards.dc.html"],
    ["social", "Creating and scheduling social posts", 6, 30, 50, 1000, 40, "AI Marketing Automation", "Service-Marketing.dc.html"],
    ["other", "Another repetitive task", 10, 30, 50, 1500, 50, "AI Consulting & Implementation", "Service-Consulting.dc.html"],
]

ROI2_BODY = f'''<!-- 1 · HERO + VIDEO -->
<section aria-labelledby="mc-h1" style="position: relative; padding: 44px 32px 64px; overflow: hidden">
{BG_SVG}
<div style="position: relative; max-width: 1240px; margin: 0 auto">
<nav aria-label="Breadcrumb" class="nx-in" style="{MONO}; font-size: 12px; letter-spacing: 0.08em; color: #7D8B85"><ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 10px"><li><a href="Main.dc.html" class="nx-link" style="color: #98A6A0">Home</a></li><li aria-hidden="true">/</li><li><a href="Demos.dc.html" class="nx-link" style="color: #98A6A0">Free Tools</a></li><li aria-hidden="true">/</li><li aria-current="page" style="color: #E6EDEA">AI Automation ROI Calculator</li></ol></nav>
<div style="margin-top: 34px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 460px), 1fr)); gap: 40px 56px; align-items: center">
<div style="min-width: 0">
<p class="nx-in" style="margin: 0; display: inline-flex; padding: 8px 16px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.35); background: rgba(142,240,197,0.06); {MONO}; font-size: 12px; letter-spacing: 0.14em; color: #8EF0C5">FREE TOOL · 1 MINUTE · NO SIGN-UP</p>
<h1 id="mc-h1" class="nx-in" style="margin: 24px 0 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(40px, 4.8vw, 68px); line-height: 1; letter-spacing: -0.05em; animation-delay: .1s">Is automating a task <span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 55%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">worth the money?</span></h1>
<p class="nx-in" style="margin: 24px 0 0; max-width: 560px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Repetitive admin quietly eats your week. Move the sliders to match one task and see what automating it could save each year, and how quickly the setup pays for itself.</p>
</div>
<figure class="mc-vid nx-in" style="margin: 0; animation-delay: .2s"><video controls playsinline preload="metadata" poster="/assets/roi-video-poster.jpg" aria-label="__ROI_SECS__-second video: what repetitive admin costs a small business, and how to use this calculator"><source src="/assets/roi-video.mp4" type="video/mp4"></video><figcaption style="display: flex; justify-content: space-between; gap: 12px; padding: 14px 18px; font-size: 14px"><strong style="font-weight: 600; color: #F4F7F5">Watch in __ROI_SECS__ seconds</strong><span style="color: #8E9B95">Then try it yourself below</span></figcaption></figure>
</div>
</div>
</section>

<!-- 2 · CALCULATOR -->
<section aria-label="AI automation ROI calculator" style="padding: 0 32px 40px">
<div class="mc-grid2" style="max-width: 1240px; margin: 0 auto">
<div class="mc-card">
<h2 style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: 26px; font-weight: 700; letter-spacing: -0.025em">Your task</h2>
<p style="margin: 6px 0 0; font-size: 14.5px; color: #98A6A0">Pick the closest task, then adjust every number to match your business.</p>
<label for="mc-task" style="display: block; margin-top: 22px; font-size: 15.5px; font-weight: 500; color: #E6EDEA">Task to automate<select class="mc-sel" id="mc-task" value="{{{{task}}}}" onChange="{{{{pickTask}}}}" aria-describedby="mc-task-h"><sc-for list="{{{{tasks}}}}" as="o" hint-placeholder-count="6"><option value="{{{{o.v}}}}">{{{{o.label}}}}</option></sc-for></select></label>
<p class="mc-hint" id="mc-task-h" style="margin-top: 8px">Example starting values only, not industry data.</p>
{MC_SLIDE}
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 180px), 1fr)); gap: 14px">
<label for="mc-setup" style="display: block; margin-top: 22px; font-size: 15.5px; font-weight: 500; color: #E6EDEA">One-time setup cost ($)<input class="mc-num" id="mc-setup" type="number" inputmode="decimal" min="0" step="100" value="{{{{setup}}}}" aria-describedby="mc-setup-h" onChange="{{{{setSetup}}}}"></label>
<label for="mc-run" style="display: block; margin-top: 22px; font-size: 15.5px; font-weight: 500; color: #E6EDEA">Monthly running cost ($)<input class="mc-num" id="mc-run" type="number" inputmode="decimal" min="0" step="5" value="{{{{run}}}}" aria-describedby="mc-setup-h" onChange="{{{{setRun}}}}"></label>
</div>
<p class="mc-hint" id="mc-setup-h" style="margin-top: 8px">Setup covers building and testing the automation. Running cost covers software and usage fees.</p>
</div>

<div class="mc-card mc-res mc-sticky" aria-live="polite">
<p style="margin: 0; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">VALUE OF TIME SAVED</p>
<p style="margin: 14px 0 0; display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 14px"><span class="mc-big">{{{{valueYr}}}}</span><span style="font-family: 'Inter Tight', sans-serif; font-size: 26px; font-weight: 500; color: #A3B1AA">per year</span></p>
<p style="margin: 10px 0 0; font-size: 16px; color: #C3D0CA">About <strong style="color: #FFFFFF">{{{{hoursYr}}}} hours a year</strong> handed to automation, or <strong style="color: #FFFFFF">{{{{hoursWk}}}}</strong> every week.</p>
<div style="margin-top: 22px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px">
<div class="mc-tile"><span>Pays back in</span><b>{{{{payback}}}}</b></div>
<div class="mc-tile"><span>Net result, year one</span><b>{{{{net1}}}}</b></div>
<div class="mc-tile"><span>Net result, each year after</span><b>{{{{netOn}}}}</b></div>
</div>
<div style="margin-top: 24px">
<p style="margin: 0 0 8px; display: flex; justify-content: space-between; font-size: 14px; color: #C3D0CA"><span>Hours on this task today</span><b style="font-weight: 600; color: #F4F7F5">{{{{todayHrs}}}} a week</b></p>
<div class="mc-bar"><i style="width: 100%; background: linear-gradient(90deg, #FF8A5C, #FFB28F)"></i></div>
<p style="margin: 16px 0 8px; display: flex; justify-content: space-between; font-size: 14px; color: #C3D0CA"><span>With automation doing its share</span><b style="font-weight: 600; color: #8EF0C5">{{{{afterHrs}}}} a week</b></p>
<div class="mc-bar"><i style="width: {{{{afterW}}}}; background: linear-gradient(90deg, #8EF0C5, #C9F7E2)"></i></div>
</div>
<sc-if value="{{{{noPay}}}}" hint-placeholder-val="{{{{false}}}}"><p class="tc-warn" style="margin: 16px 0 0">At these numbers, the running cost is higher than the value of the time saved, so this automation would not pay for itself. Try a task that takes more hours, or check the running cost.</p></sc-if>
<div style="margin-top: 26px; display: flex; flex-wrap: wrap; gap: 10px">
<a href="{{{{svcHref}}}}" class="ft-pill">See {{{{svcName}}}} ›</a>
<a href="Contact.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 52px; padding: 0 22px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 500; font-size: 15px">Book a free discovery call</a>
</div>
<div style="margin-top: 20px; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 13.5px; color: #8E9B95"><span style="margin-right: 4px">Share your result:</span><button type="button" class="mc-share" onClick="{{{{copy}}}}">{{{{copyLabel}}}}</button><a class="mc-share" href="{{{{liHref}}}}" target="_blank" rel="noopener noreferrer" aria-label="Share on LinkedIn (opens in a new tab)">LinkedIn</a><a class="mc-share" href="{{{{fbHref}}}}" target="_blank" rel="noopener noreferrer" aria-label="Share on Facebook (opens in a new tab)">Facebook</a></div>
<p style="margin: 18px 0 0; font-size: 12.5px; line-height: 1.6; color: #7D8B85">This is an estimate based only on the numbers you enter. It is not a quote, a forecast or a guarantee of results. Nothing you type is stored or sent anywhere.</p>
</div>
</div>
</section>

<!-- 3 · HOW THE MATH WORKS -->
<section aria-labelledby="mc-math-h" style="padding: 90px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="mc-math-h" style="{H2}">How the math works</h2>
<ol style="list-style: none; margin: 36px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 16px">
<li class="mc-math"><span style="{MONO}; font-size: 13px; color: #8EF0C5">01</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">Hours handed over</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Hours per week × the share automation could take over, then × 52 for a year.</p></li>
<li class="mc-math"><span style="{MONO}; font-size: 13px; color: #8EF0C5">02</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">Value of that time</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Hours handed over each year × the hourly cost of that time.</p></li>
<li class="mc-math"><span style="{MONO}; font-size: 13px; color: #FF8A5C">03</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">Payback and net result</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Value − 12 months of running cost gives the yearly net; minus the setup cost for year one. Setup ÷ monthly net gives the payback period.</p></li>
</ol>
</div>
</section>

<!-- 4 · FAQ -->
<section aria-labelledby="mc-faq-h" style="padding: 90px 32px 40px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="mc-faq-h" style="{H2}">Questions small business owners ask</h2>
<div style="margin-top: 32px; border-top: 1px solid rgba(255,255,255,0.1)">
<sc-for list="{{{{faqs}}}}" as="q" hint-placeholder-count="6"><details class="ft-faq"><summary>{{{{q.q}}}}<span class="ft-pm" aria-hidden="true">+</span></summary><p style="margin: 0 0 24px; max-width: 880px; font-size: 16px; color: #A3B1AA">{{{{q.a}}}}</p><sc-if value="{{{{q.has}}}}" hint-placeholder-val="{{{{false}}}}"><a href="{{{{q.href}}}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -12px 0 14px; color: #8EF0C5; font-size: 15px; font-weight: 600">{{{{q.label}}}} ›</a></sc-if></details></sc-for>
</div>
</div>
</section>

<!-- 5 · CTA -->
<section aria-labelledby="mc-cta-h" style="padding: 60px 32px 120px">
<div style="box-sizing: border-box; max-width: 1240px; margin: 0 auto; padding: clamp(30px, 4.5vw, 56px); border-radius: 30px; border: 1px solid rgba(142,240,197,0.28); background: radial-gradient(circle at 92% 20%, rgba(255,106,43,0.14), rgba(6,9,10,0) 50%), radial-gradient(circle at 10% 100%, rgba(20,82,58,0.5), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 460px; min-width: 0"><h2 id="mc-cta-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(30px, 3.4vw, 46px); font-weight: 700; line-height: 1.05; letter-spacing: -0.04em">Find the task worth automating first.</h2><p style="margin: 14px 0 0; max-width: 560px; font-size: 16.5px; color: #A3B1AA">On a free 30-minute call we will look at where your hours go and tell you honestly which automation would pay back, and which would not.</p></div>
<a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 54px; padding: 0 28px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 16px">Book Your AI Discovery Call</a>
</div>
</section>'''

ROI2_JS = """class Component extends DCLogic {
  _tasks() { return """ + json.dumps(ROI2_TASKS) + """; }
  _row() { const st = this.state || {}; const T = this._tasks(); return T.find((r) => r[0] === st.task) || T[0]; }
  _val(k) {
    const st = this.state || {}; const r = this._row(); const d = { hours: r[2], rate: r[3], share: r[4], setup: r[5], run: r[6] }[k];
    const v = st.v && k in st.v ? st.v[k] : d; const x = parseFloat(v); return isFinite(x) ? x : 0;
  }
  _used() { if (this._u) return; this._u = true; try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_roi_calculator' } })); } catch (e) {} }
  _patch(p) { this._used(); this._dirty = true; const st = this.state || {}; this.setState({ v: Object.assign({}, st.v || {}, p), copied: false }); }
  componentDidMount() {
    try {
      const q = new URLSearchParams(location.search); const T = this._tasks(); const v = {};
      const map = { h: 'hours', r: 'rate', s: 'share', u: 'setup', m: 'run' };
      Object.keys(map).forEach((k) => { if (q.has(k) && isFinite(parseFloat(q.get(k)))) v[map[k]] = q.get(k); });
      const t = q.get('t');
      if (Object.keys(v).length || (t && T.some((r) => r[0] === t))) this.setState({ task: T.some((r) => r[0] === t) ? t : T[0][0], v });
    } catch (e) {}
  }
  componentDidUpdate() { if (!this._dirty) return; this._dirty = false; try { history.replaceState(null, '', location.pathname + '?' + this._query()); } catch (e) {} }
  _query() { const r = this._row(); return 't=' + r[0] + '&h=' + this._val('hours') + '&r=' + this._val('rate') + '&s=' + this._val('share') + '&u=' + this._val('setup') + '&m=' + this._val('run'); }
  _usd(n) { const x = Math.round(n); return (x < 0 ? '-$' : '$') + Math.abs(x).toLocaleString('en-US'); }
  _n(n) { return n < 10 && n % 1 ? (Math.round(n * 10) / 10).toLocaleString('en-US') : Math.round(n).toLocaleString('en-US'); }
  renderVals() {
    const st = this.state || {}; const T = this._tasks(); const r = this._row();
    const S = [
      ['hours', 'Hours spent on this task each week', 1, 60, 1, ' hrs', 'Across everyone who does it.'],
      ['rate', 'Hourly cost of that time', 10, 200, 5, '$', 'Include taxes and benefits, not just pay.'],
      ['share', 'Share automation could take over', 10, 90, 5, '%', 'Be cautious: a person usually still reviews the output.']
    ];
    const hours = Math.max(0, this._val('hours')), rate = Math.max(0, this._val('rate')), share = Math.min(100, Math.max(0, this._val('share'))),
      setup = Math.max(0, this._val('setup')), run = Math.max(0, this._val('run'));
    const hoursWk = hours * share / 100, hoursYr = hoursWk * 52, valueYr = hoursYr * rate;
    const netOn = valueYr - run * 12, net1 = netOn - setup, monthlyNet = netOn / 12, noPay = monthlyNet <= 0;
    let payback;
    if (noPay) payback = 'Never';
    else if (setup === 0) payback = 'Right away';
    else { const m = setup / monthlyNet; payback = m < 1 ? 'Under 1 month' : (m >= 120 ? 'Over 10 years' : (Math.round(m * 10) / 10).toLocaleString('en-US') + ' months'); }
    const shareUrl = 'https://ai.nexorastudios.me/tools/ai-roi-calculator/?' + this._query();
    return {
      tasks: T.map((x) => ({ v: x[0], label: x[1] })), task: r[0],
      pickTask: (e) => { this._used(); this._dirty = true; this.setState({ task: e && e.target ? e.target.value : r[0], v: {}, copied: false }); },
      sliders: S.map(([k, label, min, max, step, unit, hint]) => {
        const val = this._val(k); const pct = Math.round((Math.min(max, Math.max(min, val)) - min) / (max - min) * 100);
        const show = unit === '$' ? '$' + val.toLocaleString('en-US') : (unit === '%' ? val + '%' : val + unit);
        return { id: 'mc-' + k, hid: 'mc-' + k + '-h', label, min, max, step, val: String(val), pct: pct + '%', show, hint, set: (e) => this._patch({ [k]: e && e.target ? e.target.value : val }) };
      }),
      setup: String(this._val('setup')), run: String(this._val('run')),
      setSetup: (e) => this._patch({ setup: e && e.target ? e.target.value : '' }), setRun: (e) => this._patch({ run: e && e.target ? e.target.value : '' }),
      valueYr: this._usd(valueYr), hoursYr: this._n(hoursYr), hoursWk: this._n(hoursWk) + (hoursWk === 1 ? ' hour' : ' hours'),
      payback, net1: this._usd(net1), netOn: this._usd(netOn), noPay,
      todayHrs: this._n(hours) + (this._n(hours) === '1' ? ' hr' : ' hrs'), afterHrs: this._n(hours - hoursWk) + (this._n(hours - hoursWk) === '1' ? ' hr' : ' hrs'), afterW: (hours > 0 ? Math.max(2, Math.round((hours - hoursWk) / hours * 100)) : 0) + '%',
      svcName: r[7], svcHref: r[8],
      copyLabel: st.copied ? 'Link copied' : 'Copy link',
      copy: () => { try { navigator.clipboard.writeText(shareUrl).then(() => this.setState({ copied: true })); } catch (e) {} },
      liHref: 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(shareUrl),
      fbHref: 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(shareUrl),
      faqs: """ + json.dumps(ROI2_FAQS) + """.map(([q, a, label, href]) => ({ q, a, label, href, has: !!href }))
    };
  }
}"""
ROI_SECS = '28'
ROI2_BODY = ROI2_BODY.replace('__ROI_SECS__', ROI_SECS)

# ---------------------------------------------------------------- AI receptionist demo calls page
RC_SCRIPTS = json.load(open('/home/claude/tools-build/receptionist/scripts.json'))
RC_META = json.load(open('/home/claude/tools-build/receptionist/out/meta.json'))
RC_SECS = '35'
RC_CALLS = []
for _c in RC_SCRIPTS:
    _m = RC_META[_c['id']]; _st = _m['starts']; _end = _m['dur']
    _at = lambda i: _st[i + 1] if i + 1 < len(_st) else _end - 1.0
    RC_CALLS.append({
        'id': _c['id'], 'tab': _c['tab'], 'when': _c['when'], 'biz': _c['biz'], 'meta': _c['meta'],
        'src': '/assets/receptionist/call-' + _c['id'] + '.mp3', 'dur': _end, 'ring': 2.2,
        'lines': [{'who': 'AI receptionist' if w == 'AI' else 'Caller', 'ai': w == 'AI', 't': _st[i], 'text': t} for i, (w, t) in enumerate(_c['lines'])],
        'caps': [{'k': k, 'v': v, 't': _at(i)} for k, v, i in _c['captures']],
        'book': {'slot': _c['booking'][0], 'what': _c['booking'][1], 't': _at(_c['booking'][2])},
        'sms': _c['sms'],
    })

RC_CSS = """
.rc-tabs{display:flex;flex-wrap:wrap;gap:10px}
.rc-tab{display:inline-flex;flex-direction:column;align-items:flex-start;gap:2px;min-height:58px;padding:10px 18px;border-radius:16px;border:1px solid rgba(255,255,255,0.12);background:#0A100E;color:#C8D3CE;font:inherit;font-size:15px;font-weight:600;text-align:left;cursor:pointer}
.rc-tab small{font-family:'JetBrains Mono',monospace;font-size:11px;font-weight:500;letter-spacing:0.08em;color:#7D8B85;text-transform:uppercase}
.rc-tab[aria-selected="true"]{border-color:rgba(142,240,197,0.55);background:rgba(142,240,197,0.08);color:#F4F7F5}
.rc-tab[aria-selected="true"] small{color:#8EF0C5}
.rc-tab:focus-visible,.rc-play:focus-visible,.rc-next:focus-visible{outline:2px solid #8EF0C5;outline-offset:2px}
.rc-grid{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,0.85fr);gap:20px;align-items:start;margin-top:22px}
@media (max-width:960px){.rc-grid{grid-template-columns:minmax(0,1fr)}}
.rc-top{display:flex;align-items:center;gap:16px}
.rc-play{flex:0 0 auto;display:inline-flex;align-items:center;justify-content:center;width:64px;height:64px;border-radius:50%;border:0;background:#8EF0C5;color:#06090A;cursor:pointer;box-shadow:0 0 0 8px rgba(142,240,197,0.12)}
.rc-play svg{width:26px;height:26px}
.rc-status{display:inline-flex;align-items:center;gap:8px;font-family:'JetBrains Mono',monospace;font-size:11.5px;letter-spacing:0.12em;color:#8EF0C5}
.rc-status i{width:8px;height:8px;border-radius:50%;background:currentColor}
.rc-status.live i{animation:rc-pulse 1.2s ease-in-out infinite}
@keyframes rc-pulse{0%,100%{opacity:1}50%{opacity:.25}}
.rc-prog{position:relative;height:6px;margin-top:20px;border-radius:6px;background:rgba(255,255,255,0.1);overflow:hidden}
.rc-prog i{position:absolute;left:0;top:0;bottom:0;border-radius:6px;background:linear-gradient(90deg,#8EF0C5,#C9F7E2)}
.rc-tx{margin-top:18px;height:320px;overflow-y:auto;padding:4px 6px 4px 0;scroll-behavior:smooth}
.rc-line{display:flex;flex-direction:column;gap:4px;max-width:86%;margin:0 0 12px;padding:12px 16px;border-radius:18px;font-size:15px;line-height:1.5}
.rc-line b{font-family:'JetBrains Mono',monospace;font-size:10.5px;font-weight:500;letter-spacing:0.12em;text-transform:uppercase}
.rc-ai{background:rgba(142,240,197,0.08);border:1px solid rgba(142,240,197,0.22);color:#E6EDEA;border-top-left-radius:6px}
.rc-ai b{color:#8EF0C5}
.rc-cl{margin-left:auto;background:rgba(255,255,255,0.05);border:1px solid rgba(255,255,255,0.1);color:#D5DED9;border-top-right-radius:6px}
.rc-cl b{color:#FFB28F}
.rc-now{box-shadow:0 0 0 2px rgba(142,240,197,0.35)}
.rc-cl.rc-now{box-shadow:0 0 0 2px rgba(255,138,92,0.4)}
.rc-panel{padding:20px 22px;border-radius:20px;border:1px solid rgba(255,255,255,0.09);background:#0A100E}
.rc-panel + .rc-panel{margin-top:14px}
.rc-ph{display:flex;justify-content:space-between;align-items:center;gap:10px;font-family:'JetBrains Mono',monospace;font-size:11.5px;letter-spacing:0.12em;color:#8E9B95}
.rc-ph span:last-child{letter-spacing:0.04em}
.rc-kv{display:grid;grid-template-columns:96px minmax(0,1fr);gap:4px 12px;margin:12px 0 0;font-size:14px}
.rc-kv dt{color:#7D8B85}
.rc-kv dd{margin:0;color:#F4F7F5;font-weight:500}
.rc-new{animation:rc-in .45s cubic-bezier(.2,.7,.2,1)}
@keyframes rc-in{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
.rc-wait{margin:12px 0 0;font-size:14px;color:#6F7D77}
.rc-slot{margin:12px 0 0;font-family:'Inter Tight',sans-serif;font-size:24px;font-weight:700;letter-spacing:-0.02em}
.rc-sms{margin:12px 0 0;padding:12px 14px;border-radius:14px 14px 14px 4px;background:#13201B;font-size:14px;line-height:1.5;color:#E6EDEA}
.rc-sum{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:20px}
@media (max-width:640px){.rc-sum{grid-template-columns:repeat(2,minmax(0,1fr))}.rc-line{max-width:94%}.rc-tx{height:300px}}
.rc-who{min-width:0;flex:1 1 auto}
.rc-biz{margin:6px 0 0;font-family:'Inter Tight',sans-serif;font-size:clamp(19px,2vw,24px);font-weight:700;letter-spacing:-0.02em;line-height:1.15}
.rc-clock{margin:0 0 0 auto;font-family:'JetBrains Mono',monospace;font-size:14px;color:#C3D0CA;white-space:nowrap}
@media (max-width:640px){.rc-top{flex-wrap:wrap;gap:14px}.rc-play{width:56px;height:56px}.rc-who{flex:1 1 0}.rc-clock{order:3;width:100%;margin:0}.rc-tabs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}.rc-tab{width:100%;padding:10px 14px}.rc-tab small{font-size:10px;letter-spacing:0.04em}}
.rc-next{display:inline-flex;align-items:center;min-height:50px;padding:0 22px;border-radius:999px;border:1px solid rgba(142,240,197,0.45);background:transparent;color:#8EF0C5;font:inherit;font-size:15px;font-weight:600;cursor:pointer}
@media (prefers-reduced-motion:reduce){.rc-status.live i,.rc-new{animation:none}.rc-tx{scroll-behavior:auto}}
"""
CSS = CSS + RC_CSS

RC_FAQS = [
    ["What is an AI receptionist?", "It is a voice assistant that answers your business phone in a natural voice. It follows instructions and information you approve: your hours, services, prices and booking rules. It can answer common questions, take the caller's details, book an appointment and send you a summary straight away.", "", ""],
    ["Will callers know they are talking to AI?", "They should. A good setup says so at the start of the call, as every demo on this page does. In our experience most callers care more about getting a quick, useful answer than about who answers, and anyone who wants a person can be passed to one.", "", ""],
    ["What happens when a caller asks something the AI cannot answer?", "It should not guess. It takes a message with the caller's details and question, tells them when someone will get back to them, and alerts you. You decide which topics it must always hand to a person, such as complaints, pricing exceptions or anything legal or medical.", "", ""],
    ["Can it book straight into my calendar?", "Yes, when your booking system or calendar allows it. It can check open times, offer slots and create the appointment, then send the caller a confirmation. If your system cannot connect, it can collect the request and send it to your team to confirm.", "", ""],
    ["Can it transfer urgent calls to a person?", "Yes. You set the rules, for example emergencies, existing clients or certain keywords, and it transfers the call or texts the on-call person. Outside those rules it handles the call itself and sends you a summary.", "", ""],
    ["How long does it take to set up, and what does it cost?", "It depends on your call types, how many integrations you need and the call volume. A simple setup for one location can take a few weeks, including testing with real scenarios. Running cost depends mainly on call minutes. A discovery call gives you a scoped estimate.", "Book a discovery call", "Contact.dc.html"],
]

RC_PLAY = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>'
RC_PAUSE = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>'

RC_BODY = ('''<!-- 1 · HERO + VIDEO -->
<section aria-labelledby="rc-h1" style="position: relative; padding: 44px 32px 56px; overflow: hidden">
__BG__
<div style="position: relative; max-width: 1240px; margin: 0 auto">
<nav aria-label="Breadcrumb" class="nx-in" style="__MONO__; font-size: 12px; letter-spacing: 0.08em; color: #7D8B85"><ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 10px"><li><a href="Main.dc.html" class="nx-link" style="color: #98A6A0">Home</a></li><li aria-hidden="true">/</li><li><a href="Demos.dc.html" class="nx-link" style="color: #98A6A0">Free Tools</a></li><li aria-hidden="true">/</li><li aria-current="page" style="color: #E6EDEA">AI Receptionist Demo Calls</li></ol></nav>
<div style="margin-top: 34px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 460px), 1fr)); gap: 40px 56px; align-items: center">
<div style="min-width: 0">
<p class="nx-in" style="margin: 0; display: inline-flex; padding: 8px 16px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.35); background: rgba(142,240,197,0.06); __MONO__; font-size: 12px; letter-spacing: 0.14em; color: #8EF0C5">LISTEN · 4 DEMO CALLS · NO SIGN-UP</p>
<h1 id="rc-h1" class="nx-in" style="margin: 24px 0 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(40px, 4.8vw, 68px); line-height: 1; letter-spacing: -0.05em; animation-delay: .1s">Hear an AI receptionist <span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 55%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">book the job.</span></h1>
<p class="nx-in" style="margin: 24px 0 0; max-width: 560px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Pick a business, press play and listen to a full call. Watch the details, the booking and the owner's text appear as the call happens, the way they would in a real setup.</p>
<p class="nx-in" style="margin: 28px 0 0; animation-delay: .22s"><a href="#rc-demo" class="ft-pill">Play a demo call ›</a></p>
</div>
<figure class="mc-vid nx-in" style="margin: 0; animation-delay: .2s"><video controls playsinline preload="metadata" poster="/assets/receptionist-video-poster.jpg" aria-label="__RC_SECS__-second video: a call to a small business after hours, answered by an AI receptionist"><source src="/assets/receptionist-video.mp4" type="video/mp4"></video><figcaption style="display: flex; justify-content: space-between; gap: 12px; padding: 14px 18px; font-size: 14px"><strong style="font-weight: 600; color: #F4F7F5">Watch in __RC_SECS__ seconds</strong><span style="color: #8E9B95">Then listen to the calls below</span></figcaption></figure>
</div>
</div>
</section>

<!-- 2 · DEMO PLAYER -->
<section id="rc-demo" aria-labelledby="rc-demo-h" style="padding: 24px 32px 40px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="rc-demo-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: 26px; font-weight: 700; letter-spacing: -0.025em">Choose a call</h2>
<div class="rc-tabs" role="tablist" aria-label="Demo calls" style="margin-top: 16px"><sc-for list="{{tabs}}" as="b" hint-placeholder-count="4"><button type="button" role="tab" class="rc-tab" id="{{b.id}}" aria-selected="{{b.sel}}" aria-controls="rc-panel" onClick="{{b.pick}}">{{b.label}}<small>{{b.when}} · {{b.len}}</small></button></sc-for></div>
<audio id="rc-audio" preload="none" src="{{src}}"></audio>
<div class="rc-grid" id="rc-panel" role="tabpanel" aria-labelledby="{{tabId}}">
<div class="mc-card mc-res">
<div class="rc-top">
<button type="button" class="rc-play" onClick="{{toggle}}" aria-label="{{playLabel}}"><sc-if value="{{playing}}" hint-placeholder-val="{{false}}">__PAUSE__</sc-if><sc-if value="{{notPlaying}}" hint-placeholder-val="{{true}}">__PLAY__</sc-if></button>
<div class="rc-who">
<p style="margin: 0" class="{{statusCls}}"><i></i>{{status}}</p>
<p class="rc-biz">{{biz}}</p>
<p style="margin: 2px 0 0; font-size: 14px; color: #98A6A0">{{meta}}</p>
</div>
<p class="rc-clock">{{clock}}</p>
</div>
<div class="rc-prog" aria-hidden="true"><i style="width: {{pct}}"></i></div>
<div class="rc-tx" id="rc-tx" aria-label="Live transcript">
<sc-if value="{{idle}}" hint-placeholder-val="{{true}}"><p class="rc-wait" style="margin-top: 110px; text-align: center">Press play to hear the call. The transcript appears here as it plays.</p></sc-if>
<sc-for list="{{shown}}" as="l" hint-placeholder-count="3"><p class="{{l.cls}}"><b>{{l.who}}</b>{{l.text}}</p></sc-for>
</div>
</div>

<div aria-live="polite">
<div class="rc-panel"><p class="rc-ph" style="margin: 0"><span>CAPTURED BY THE AI</span><span>{{capCount}}</span></p>
<sc-if value="{{noCaps}}" hint-placeholder-val="{{false}}"><p class="rc-wait">Details appear here as the caller gives them.</p></sc-if>
<dl class="rc-kv"><sc-for list="{{caps}}" as="c" hint-placeholder-count="3"><dt class="rc-new">{{c.k}}</dt><dd class="rc-new">{{c.v}}</dd></sc-for></dl></div>
<div class="rc-panel"><p class="rc-ph" style="margin: 0"><span>BOOKED</span><span>{{bookTag}}</span></p>
<sc-if value="{{booked}}" hint-placeholder-val="{{false}}"><p class="rc-slot rc-new">{{slot}}</p><p class="rc-new" style="margin: 4px 0 0; font-size: 14px; color: #A3B1AA">{{slotWhat}}</p></sc-if>
<sc-if value="{{notBooked}}" hint-placeholder-val="{{true}}"><p class="rc-wait">Waiting for a time.</p></sc-if></div>
<div class="rc-panel"><p class="rc-ph" style="margin: 0"><span>TEXT TO THE OWNER</span><span>{{smsTag}}</span></p>
<sc-if value="{{smsSent}}" hint-placeholder-val="{{false}}"><p class="rc-sms rc-new">{{sms}}</p></sc-if>
<sc-if value="{{smsWait}}" hint-placeholder-val="{{true}}"><p class="rc-wait">Sent automatically when the call ends.</p></sc-if></div>
</div>
</div>

<sc-if value="{{ended}}" hint-placeholder-val="{{false}}"><div class="mc-card rc-new" style="margin-top: 20px">
<p style="margin: 0; __MONO__; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">CALL COMPLETE</p>
<div class="rc-sum">
<div class="mc-tile"><span>Call length</span><b>{{len}}</b></div>
<div class="mc-tile"><span>Details captured</span><b>{{capTotal}}</b></div>
<div class="mc-tile"><span>Booked</span><b>{{slotShort}}</b></div>
<div class="mc-tile"><span>Staff time on the call</span><b>0 min</b></div>
</div>
<div style="margin-top: 22px; display: flex; flex-wrap: wrap; gap: 10px; align-items: center">
<button type="button" class="rc-next" onClick="{{next}}">Play the next call: {{nextName}} ›</button>
<a href="MissedCalls.dc.html" class="nx-link" style="display: inline-flex; align-items: center; min-height: 50px; padding: 0 8px; color: #C3D0CA; font-size: 15px">How many calls do you miss? ›</a>
</div>
<div style="margin-top: 18px; display: flex; flex-wrap: wrap; align-items: center; gap: 8px; font-size: 13.5px; color: #8E9B95"><span style="margin-right: 4px">Share these demos:</span><button type="button" class="mc-share" onClick="{{copy}}">{{copyLabel}}</button><a class="mc-share" href="{{liHref}}" target="_blank" rel="noopener noreferrer" aria-label="Share on LinkedIn (opens in a new tab)">LinkedIn</a><a class="mc-share" href="{{fbHref}}" target="_blank" rel="noopener noreferrer" aria-label="Share on Facebook (opens in a new tab)">Facebook</a></div>
</div></sc-if>

<details class="ft-faq" style="margin-top: 20px; border-top: 1px solid rgba(255,255,255,0.1)"><summary>Read the full transcript of this call<span class="ft-pm" aria-hidden="true">+</span></summary><ol style="list-style: none; margin: 0 0 24px; padding: 0; max-width: 880px"><sc-for list="{{all}}" as="l" hint-placeholder-count="6"><li style="margin: 0 0 10px; font-size: 15.5px; color: #B7C3BD"><strong style="color: {{l.color}}; font-weight: 600">{{l.who}}:</strong> {{l.text}}</li></sc-for></ol></details>
<p style="margin: 18px 0 0; max-width: 900px; font-size: 13px; line-height: 1.6; color: #7D8B85">These are demo calls. The businesses, callers, names and phone numbers are fictional, and every voice is generated by AI. A real setup uses your own hours, services, prices and calendar, and can pass any call to a person.</p>
</div>
</section>

<!-- 3 · BEHIND THE SCENES -->
<section aria-labelledby="rc-how-h" style="padding: 90px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="rc-how-h" style="__H2__">What happens during each call</h2>
<ol style="list-style: none; margin: 36px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 16px">
<li class="mc-math"><span style="__MONO__; font-size: 13px; color: #8EF0C5">01</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">It picks up, every time</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">Nights, weekends and busy hours included. It says it is a virtual assistant and works from the information you approve.</p></li>
<li class="mc-math"><span style="__MONO__; font-size: 13px; color: #8EF0C5">02</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">It qualifies and books</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">It asks the questions your team would ask, saves the answers to your CRM or a sheet, and offers real open times from your calendar.</p></li>
<li class="mc-math"><span style="__MONO__; font-size: 13px; color: #FF8A5C">03</span><h3 style="margin: 12px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 21px; font-weight: 700">You stay in control</h3><p style="margin: 0; font-size: 15px; color: #A3B1AA">You get a summary by text or email, and you decide which calls go straight to a person, such as emergencies or complaints.</p></li>
</ol>
</div>
</section>

<!-- 4 · FAQ -->
<section aria-labelledby="rc-faq-h" style="padding: 90px 32px 40px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="rc-faq-h" style="__H2__">Questions business owners ask</h2>
<div style="margin-top: 32px; border-top: 1px solid rgba(255,255,255,0.1)">
<sc-for list="{{faqs}}" as="q" hint-placeholder-count="6"><details class="ft-faq"><summary>{{q.q}}<span class="ft-pm" aria-hidden="true">+</span></summary><p style="margin: 0 0 24px; max-width: 880px; font-size: 16px; color: #A3B1AA">{{q.a}}</p><sc-if value="{{q.has}}" hint-placeholder-val="{{false}}"><a href="{{q.href}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -12px 0 14px; color: #8EF0C5; font-size: 15px; font-weight: 600">{{q.label}} ›</a></sc-if></details></sc-for>
</div>
</div>
</section>

<!-- 5 · MORE FREE TOOLS -->
<section aria-labelledby="rc-more-h" style="padding: 60px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="rc-more-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(26px, 2.6vw, 34px); font-weight: 700; letter-spacing: -0.035em">More free tools</h2>
<ul style="list-style: none; margin: 24px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 16px">
<li><a href="MissedCalls.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">CALCULATOR</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">Missed-call cost calculator ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">See what unanswered calls could cost you each year.</span></a></li>
<li><a href="Roi.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">CALCULATOR</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">AI automation ROI calculator ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Check whether automating a task pays back, and how fast.</span></a></li>
<li><a href="Demos.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">ALL TOOLS</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">See every free tool ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Calculators, demos and the AI readiness assessment.</span></a></li>
</ul>
</div>
</section>

<!-- 6 · CTA -->
<section aria-labelledby="rc-cta-h" style="padding: 60px 32px 120px">
<div style="box-sizing: border-box; max-width: 1240px; margin: 0 auto; padding: clamp(30px, 4.5vw, 56px); border-radius: 30px; border: 1px solid rgba(142,240,197,0.28); background: radial-gradient(circle at 92% 20%, rgba(255,106,43,0.14), rgba(6,9,10,0) 50%), radial-gradient(circle at 10% 100%, rgba(20,82,58,0.5), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 460px; min-width: 0"><h2 id="rc-cta-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(30px, 3.4vw, 46px); font-weight: 700; line-height: 1.05; letter-spacing: -0.04em">Want calls like these answered for your business?</h2><p style="margin: 14px 0 0; max-width: 560px; font-size: 16.5px; color: #A3B1AA">On a free 30-minute call we will look at how your calls come in today and tell you honestly whether an AI receptionist is worth it for you.</p></div>
<div style="display: flex; flex-wrap: wrap; gap: 12px"><a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 54px; padding: 0 28px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 16px">Book Your AI Discovery Call</a><a href="Service-Chatbots.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 54px; padding: 0 24px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 500; font-size: 15px">See AI Chatbots &amp; Support</a></div>
</div>
</section>''').replace('__BG__', BG_SVG).replace('__MONO__', MONO).replace('__H2__', H2).replace('__PLAY__', RC_PLAY).replace('__PAUSE__', RC_PAUSE)

RC_JS = """class Component extends DCLogic {
  _calls() { return """ + json.dumps(RC_CALLS) + """; }
  _cur() { const st = this.state || {}; const C = this._calls(); return C[Math.min(C.length - 1, Math.max(0, st.sc || 0))]; }
  _a() { return document.getElementById('rc-audio'); }
  _used() { if (this._u) return; this._u = true; try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_receptionist_demo' } })); } catch (e) {} }
  componentDidMount() {
    try { const q = new URLSearchParams(location.search).get('call'); const i = this._calls().findIndex((c) => c.id === q); if (i > 0) this.setState({ sc: i }); } catch (e) {}
    const bind = () => {
      const a = this._a(); if (!a) { setTimeout(bind, 200); return; }
      a.addEventListener('timeupdate', () => { const st = this.state || {}; if (Math.abs((st.t || 0) - a.currentTime) > 0.2) this.setState({ t: a.currentTime }); });
      a.addEventListener('play', () => this.setState({ playing: true, started: true, ended: false }));
      a.addEventListener('pause', () => this.setState({ playing: false, t: a.currentTime }));
      a.addEventListener('ended', () => this.setState({ playing: false, ended: true, t: a.duration || this._cur().dur }));
    };
    bind();
  }
  componentDidUpdate() {
    const st = this.state || {};
    const n = (st.t || 0) + '|' + (st.sc || 0);
    if (st.playing && this._lastN !== n) { this._lastN = n; const box = document.getElementById('rc-tx'); if (box) box.scrollTop = box.scrollHeight; }
  }
  _pick(i) {
    const a = this._a(); if (a) { try { a.pause(); a.currentTime = 0; } catch (e) {} }
    this.setState({ sc: i, t: 0, playing: false, started: false, ended: false, copied: false });
    setTimeout(() => { const b = this._a(); if (b) { try { b.load(); } catch (e) {} } }, 0);
  }
  _fmt(s) { s = Math.max(0, Math.round(s)); return Math.floor(s / 60) + ':' + String(s % 60).padStart(2, '0'); }
  renderVals() {
    const st = this.state || {}; const C = this._calls(); const sc = Math.min(C.length - 1, Math.max(0, st.sc || 0)); const c = C[sc];
    const t = st.t || 0, ended = !!st.ended, started = !!st.started || ended, playing = !!st.playing;
    const vis = (x) => ended || (started && t >= x);
    const lines = c.lines.filter((l) => vis(l.t));
    const caps = c.caps.filter((x) => vis(x.t));
    const booked = vis(c.book.t);
    const ringing = started && !ended && t < c.ring;
    const status = ended ? 'CALL ENDED' : (ringing ? 'INCOMING CALL' : (playing ? 'ON THE CALL' : (started ? 'PAUSED' : 'READY')));
    const shareUrl = 'https://ai.nexorastudios.me/tools/ai-receptionist-demo/?call=' + c.id;
    const nx = C[(sc + 1) % C.length];
    return {
      tabs: C.map((x, i) => ({ id: 'rc-tab-' + x.id, sel: i === sc ? 'true' : 'false', label: x.tab, when: x.when, len: this._fmt(x.dur), pick: () => this._pick(i) })),
      tabId: 'rc-tab-' + c.id, src: c.src, biz: c.biz, meta: c.meta,
      playing, notPlaying: !playing, playLabel: playing ? 'Pause the call' : (started && !ended ? 'Resume the call' : 'Play the call'),
      toggle: () => { const a = this._a(); if (!a) return; this._used(); if (a.paused) { if (ended) { try { a.currentTime = 0; } catch (e) {} this.setState({ ended: false, t: 0 }); } const p = a.play(); if (p && p.catch) p.catch(() => {}); } else a.pause(); },
      status, statusCls: 'rc-status' + (playing ? ' live' : ''),
      clock: this._fmt(t) + ' / ' + this._fmt(c.dur), pct: Math.min(100, t / c.dur * 100).toFixed(1) + '%',
      idle: !started,
      shown: lines.map((l, i) => ({ who: l.who, text: l.text, cls: 'rc-line rc-new ' + (l.ai ? 'rc-ai' : 'rc-cl') + (!ended && i === lines.length - 1 ? ' rc-now' : '') })),
      caps, noCaps: caps.length === 0, capCount: caps.length + ' of ' + c.caps.length,
      booked, notBooked: !booked, slot: c.book.slot, slotWhat: c.book.what, bookTag: booked ? 'CONFIRMED' : 'PENDING',
      smsSent: ended, smsWait: !ended, sms: c.sms, smsTag: ended ? 'SENT' : 'NOT YET',
      ended, len: this._fmt(c.dur), capTotal: String(c.caps.length), slotShort: c.book.slot.split(' · ')[0],
      next: () => { this._pick((sc + 1) % C.length); setTimeout(() => { const a = this._a(); if (a) { this._used(); const p = a.play(); if (p && p.catch) p.catch(() => {}); } }, 60); },
      nextName: nx.tab,
      all: c.lines.map((l) => ({ who: l.who, text: l.text, color: l.ai ? '#8EF0C5' : '#FFB28F' })),
      copyLabel: st.copied ? 'Link copied' : 'Copy link',
      copy: () => { try { navigator.clipboard.writeText(shareUrl).then(() => this.setState({ copied: true })); } catch (e) {} },
      liHref: 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent(shareUrl),
      fbHref: 'https://www.facebook.com/sharer/sharer.php?u=' + encodeURIComponent(shareUrl),
      faqs: """ + json.dumps(RC_FAQS) + """.map(([q, a, label, href]) => ({ q, a, label, href, has: !!href }))
    };
  }
}"""
RC_BODY = RC_BODY.replace('__RC_SECS__', RC_SECS)


PAGES = [
    dict(design='MissedCalls.dc.html', path='/tools/missed-call-calculator/', crumb='Missed-Call Cost Calculator',
         title='Missed Call Cost Calculator for Small Businesses | Nexora',
         desc='Free missed call cost calculator: move the sliders to see how much revenue unanswered calls could be costing your small business each year. No sign-up.',
         body=MC_BODY, code=MC_JS, height=3400, app='Missed-Call Cost Calculator'),
    dict(design='Roi.dc.html', path='/tools/ai-roi-calculator/', crumb='AI Automation ROI Calculator',
         title='AI Automation ROI Calculator for Small Businesses | Nexora',
         desc='Free AI automation ROI calculator: see the yearly savings and payback period of automating a task, including setup and running costs. No sign-up.',
         body=ROI2_BODY, code=ROI2_JS, height=3400, app='AI Automation ROI Calculator'),
    dict(design='Receptionist.dc.html', path='/tools/ai-receptionist-demo/', crumb='AI Receptionist Demo Calls',
         title='AI Receptionist Demo Calls: Hear It Book the Job | Nexora',
         desc='Listen to four AI receptionist demo calls for a plumber, a dentist, a law firm and a salon, and watch the details, booking and owner text appear live.',
         body=RC_BODY, code=RC_JS, height=3600, app='AI Receptionist Demo Calls'),
    dict(design='Demos.dc.html', path='/free-tools/', crumb='Free Tools',
         title='Free AI Tools for Small Businesses | Nexora Studios',
         desc='Free AI tools for small businesses: a missed-call cost calculator, an AI automation ROI calculator, a readiness assessment and demos of real AI systems.',
         body=DG_BODY, code=DG_JS, height=3000, app=None),
]


def head_for(p):
    url = SITE + p['path']
    t, d = html.escape(p['title']), html.escape(p['desc'])
    graph = [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p['title'], "description": p['desc'], "isPartOf": {"@id": SITE + "/#website"}, "publisher": {"@id": SITE + "/#org"}, "inLanguage": "en-US", "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": p['crumb'], "item": url}]},
    ]
    if p['design'] == 'Roi.dc.html':
        graph.append({"@type": "VideoObject", "@id": url + "#video", "name": "What repetitive admin costs a small business", "description": "A 28-second video: an owner spends another evening on the same admin tasks; then the AI automation ROI calculator shows what automating a task could save each year and when it pays back.", "thumbnailUrl": SITE + "/assets/roi-video-poster.jpg", "contentUrl": SITE + "/assets/roi-video.mp4", "uploadDate": "2026-12-26", "duration": "PT28S", "publisher": {"@id": SITE + "/#org"}})
    if p['design'] == 'Receptionist.dc.html':
        graph.append({"@type": "VideoObject", "@id": url + "#video", "name": "An after-hours call answered by an AI receptionist", "description": "A " + RC_SECS + "-second video: a small business gets a call after hours, an AI receptionist answers, takes the details and books the job; then the demo calls page.", "thumbnailUrl": SITE + "/assets/receptionist-video-poster.jpg", "contentUrl": SITE + "/assets/receptionist-video.mp4", "uploadDate": "2026-12-26", "duration": "PT" + RC_SECS + "S", "publisher": {"@id": SITE + "/#org"}})
        for c in RC_CALLS:
            graph.append({"@type": "AudioObject", "@id": url + "#call-" + c['id'], "name": "AI receptionist demo call: " + c['biz'] + " (fictional)", "description": "Demo call with a fictional business and caller; every voice is generated by AI.", "contentUrl": SITE + c['src'], "encodingFormat": "audio/mpeg", "duration": "PT%dS" % round(c['dur']), "uploadDate": "2026-12-26", "publisher": {"@id": SITE + "/#org"}})
    if p['design'] == 'MissedCalls.dc.html':
        graph.append({"@type": "VideoObject", "@id": url + "#video", "name": "What missed calls cost a small business", "description": "A 27-second video: a shop closes for the night, a new customer calls, nobody answers and she calls someone else; then the missed-call cost calculator shows what that could cost a year.", "thumbnailUrl": SITE + "/assets/missed-call-video-poster.jpg", "contentUrl": SITE + "/assets/missed-call-video.mp4", "uploadDate": "2026-12-26", "duration": "PT27S", "publisher": {"@id": SITE + "/#org"}})
    if p['app']:
        graph.append({"@type": "WebApplication", "@id": url + "#app", "name": p['app'], "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any (runs in the browser)", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": SITE + "/#org"}})
    else:
        for dm in [x for x in DEMOS if x['ready']]:
            graph.append({"@type": "VideoObject", "@id": url + "#" + dm['id'], "name": dm['title'], "description": dm['desc'] or dm['vlabel'], "thumbnailUrl": SITE + dm['poster'].split('?')[0], "contentUrl": SITE + dm['video'], "uploadDate": dm['date'], "duration": "PT%dS" % dm['seconds'], "publisher": {"@id": SITE + "/#org"}})
    img = SITE + '/og/nexora-ai-default.jpg'
    return f'''<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Nexora Studios">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{t}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{t}">
<meta name="twitter:description" content="{d}">
<meta name="twitter:image" content="{img}">
<meta name="twitter:image:alt" content="{t}">
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=2, ensure_ascii=False)}
</script>
<!-- FAQPage schema: generated at build time from the FAQ questions shown on this page, so the two always match. -->
'''


pj_path = os.path.join(SRC, 'seo/seo/pages.json')
pj = json.load(open(pj_path))
pj['pages'] = [x for x in pj['pages'] if x['path'] not in [p['path'] for p in PAGES]]
for p in PAGES:
    open(os.path.join(SRC, 'design', p['design']), 'w').write(page(p['title'], p['desc'], p['body'], p['code'], p['height'], 'tools' if p['design'] == 'Demos.dc.html' else 'none'))
    hf = p['path'].strip('/').replace('/', '__') + '.html'
    open(os.path.join(SRC, 'seo/seo/head', hf), 'w').write(head_for(p))
    pj['pages'].append({"url": SITE + p['path'], "path": p['path'], "output_file": p['path'].strip('/') + '/index.html', "design_file": p['design'],
                        "title": p['title'], "description": p['desc'], "breadcrumb": p['crumb'], "type": "page", "in_sitemap": True,
                        "title_length": len(p['title']), "description_length": len(p['desc'])})
    print(p['path'], len(p['title']), len(p['desc']))
json.dump(pj, open(pj_path, 'w'), indent=1, ensure_ascii=False)

# ---------------------------------------------------------------- wiring: footer links + tool-use analytics
fp = os.path.join(SRC, 'design/Footer.dc.html')
f = open(fp).read()
A = '<a href="Assessment.dc.html" class="nx-foot" style="color: #B7C3BD">AI Readiness Assessment</a></li>'
assert f.count(A) == 1, 'footer anchor not found'
li = f[f.rfind('<li', 0, f.index(A)):f.index(A)]
extra = ''.join(f'{li}<a href="{h}" class="nx-foot" style="color: #B7C3BD">{t}</a></li>' for h, t in [('MissedCalls.dc.html', 'Missed-Call Cost Calculator'), ('Roi.dc.html', 'AI ROI Calculator'), ('Receptionist.dc.html', 'AI Receptionist Demo Calls'), ('Demos.dc.html', 'Free Tools')])
if 'MissedCalls.dc.html' not in f:
    open(fp, 'w').write(f.replace(A, A + extra))
elif 'Receptionist.dc.html' not in f:
    R = '<a href="Roi.dc.html" class="nx-foot" style="color: #B7C3BD">AI ROI Calculator</a></li>'
    assert f.count(R) == 1, 'roi footer link not found'
    open(fp, 'w').write(f.replace(R, R + li + '<a href="Receptionist.dc.html" class="nx-foot" style="color: #B7C3BD">AI Receptionist Demo Calls</a></li>'))
cp = os.path.join(SRC, 'static/assets/consent.js')
c = open(cp).read()
M = "  // Contact form sent successfully"
assert M in c
if 'nx:tool' not in c:
    c = c.replace(M, "  // A free tool (calculator) was used: counted once per page view, only when analytics is on\n  document.addEventListener('nx:tool', function (e) {\n    var t = (e && e.detail && e.detail.tool) || 'tool';\n    if (!once('nx-tool-' + t + '-' + location.pathname + '-' + Math.floor(Date.now() / 60000))) return;\n    track('tool_used', { tool_name: t });\n  });\n" + M)
    open(cp, 'w').write(c)
hp = os.path.join(SRC, 'design/Header.dc.html')
h = open(hp).read()
if "key: 'tools'" not in h:
    A1 = "      { key: 'about', label: 'About', href: 'About.dc.html' },\n      { key: 'blog', label: 'Blog', href: 'Blog.dc.html' }"
    assert h.count(A1) == 1, 'header items not found'
    h = h.replace(A1, "      { key: 'about', label: 'About', href: 'About.dc.html' },\n      { key: 'tools', label: 'Free Tools', href: 'Demos.dc.html', badge: true },\n      { key: 'blog', label: 'Blog', href: 'Blog.dc.html' }")
    A2 = "      { key: 'assessment', label: 'AI Readiness Assessment', href: 'Assessment.dc.html' },"
    assert h.count(A2) == 1, 'mobile items not found'
    h = h.replace(A2, "      { key: 'tools', label: 'Free Tools', href: 'Demos.dc.html' },\n" + A2)
    A3 = '<li><a href="{{item.href}}" class="nx-link" aria-current="{{item.current}}" style="color: {{item.color}}">{{item.label}}</a></li>'
    assert h.count(A3) == 1, 'nav link template not found'
    h = h.replace(A3, '<li><a href="{{item.href}}" class="nx-link" aria-current="{{item.current}}" style="color: {{item.color}}; display: inline-flex; align-items: center; gap: 7px">{{item.label}}<sc-if value="{{item.badge}}" hint-placeholder-val="{{false}}"><span style="padding: 2px 7px; border-radius: 999px; background: #8EF0C5; color: #06090A; font-family: \'JetBrains Mono\', monospace; font-size: 9.5px; font-weight: 500; letter-spacing: 0.08em; line-height: 1.5">FREE</span></sc-if></a></li>')
    h = h.replace('"options":["home","services","solutions","process","about","blog","faq","contact","assessment","casestudies","none"]', '"options":["home","services","solutions","process","about","blog","faq","contact","assessment","casestudies","tools","none"]')
    open(hp, 'w').write(h)
import glob
for old in ['missed-call-walkthrough.mp4', 'missed-call-walkthrough-poster.jpg', 'roi-walkthrough.mp4', 'roi-walkthrough-poster.jpg']:
    try: os.remove(os.path.join(SRC, 'static/assets', old))
    except FileNotFoundError: pass
os.makedirs(os.path.join(SRC, 'static/assets/receptionist'), exist_ok=True)
for f in glob.glob('/home/claude/tools-build/receptionist/out/call-*.mp3'):
    shutil.copy(f, os.path.join(SRC, 'static/assets/receptionist', os.path.basename(f)))
for f in glob.glob('/home/claude/tools-build/media/*'):
    shutil.copy(f, os.path.join(SRC, 'static/assets', os.path.basename(f)))
print('wired')
