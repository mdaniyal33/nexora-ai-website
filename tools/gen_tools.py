# Generates the three new pages (design files, SEO heads, pages.json entries) for the Nexora AI website.
# Usage: python3 gen_tools.py <src dir unpacked from source.zip>
import json, sys, os, html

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


def page(title, desc, body, code, height):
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
<dc-import name="Header" active="none" hint-size="100%,73px"></dc-import>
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

# ---------------------------------------------------------------- 3. demo video gallery
# Each demo is a real system Nexora Studios built and runs in-house. Add the AI receptionist recording here once it is made
# (set "ready": True and fill in the video, poster and transcript).
DEMOS = [
    {"ready": False, "id": "receptionist", "eyebrow": "VOICE AGENT", "title": "AI receptionist: a real recorded call", "desc": "", "video": "", "poster": "", "seconds": 0, "date": "", "items": [], "svc": ["AI Chatbots & Support", "Service-Chatbots.dc.html"], "transcript": []},
    {"ready": True, "id": "marketing", "eyebrow": "MARKETING AUTOMATION", "title": "Our social media automation, end to end", "desc": "The system Nexora Studios runs for its own social media: content is created, captions are written for each platform, and posts are scheduled and published automatically through Buffer.", "video": "/assets/marketing-automation-demo.mp4", "poster": "/assets/marketing-automation-demo-poster.jpg", "seconds": 25, "date": "2026-12-22", "meta": "25 seconds · works without sound", "items": ["Content creation", "Captions for each platform", "Scheduling with Buffer", "Publishing to Facebook and LinkedIn"], "svc": ["AI Marketing Automation", "Service-Marketing.dc.html"],
     "links": [["See the live Facebook post", "https://www.facebook.com/reel/1211319868120652/"], ["See the live LinkedIn post", "https://www.linkedin.com/feed/update/urn:li:ugcPost:7540779615729025025"]],
     "transcript": ["Content is created: a reel is built from a simple spec with 3 video clips, 5 captions, an end card and an original music bed.", "Captions for each platform: the same idea is written one way for the Facebook page and another way for the LinkedIn page.", "Scheduled and published via Buffer: the December 21 posts went out automatically to the Facebook page, the LinkedIn page and the founder's LinkedIn profile at 9:05, 9:06 and 9:32 AM ET.", "Live on the platforms: the published Facebook and LinkedIn posts, with Facebook showing \u201cPublished by Buffer\u201d.", "One content calendar: every post is planned and tracked in one place. Planned posts are hidden in this demo; only published posts are shown."]},
    {"ready": True, "id": "creative", "eyebrow": "AI CREATIVE STUDIO", "title": "Content made in our AI Creative Studio", "desc": "A short reel of the content our AI Creative Studio produces in-house, from UGC-style video ads and cinematic reels to carousels and social graphics, with human creative direction throughout.", "video": "/assets/creative-portfolio.mp4", "poster": "/assets/creative-portfolio-poster.jpg?v=2", "seconds": 20, "date": "2026-12-22", "meta": "20 seconds · captions on screen", "items": ["UGC-style video ads", "Cinematic reels", "Short-form video", "Carousels and graphics"], "svc": ["AI Creative Studio", "Service-Creative.dc.html"], "links": [], "transcript": []},
]

DG_CARD = '''<sc-for list="{{demos}}" as="d" hint-placeholder-count="2"><article class="dg-card" id="{{d.id}}" aria-labelledby="{{d.hid}}">
<video class="dg-video" controls playsinline preload="none" poster="{{d.poster}}" width="720" height="1280" aria-label="{{d.aria}}"><source src="{{d.video}}" type="video/mp4"></video>
<div style="padding: 24px 24px 26px; display: flex; flex-direction: column; gap: 12px; flex: 1">
<p style="margin: 0; ''' + MONO + '''; font-size: 11px; letter-spacing: 0.16em; color: #8EF0C5">{{d.eyebrow}} · <span style="color: #7D8B85">{{d.meta}}</span></p>
<h2 id="{{d.hid}}" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: 24px; font-weight: 700; line-height: 1.15; letter-spacing: -0.025em">{{d.title}}</h2>
<p style="margin: 0; font-size: 15px; color: #A3B1AA">{{d.desc}}</p>
<ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 6px"><sc-for list="{{d.items}}" as="it" hint-placeholder-count="4"><li style="padding: 5px 11px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.25); font-size: 12.5px; color: #C3D0CA">{{it.t}}</li></sc-for></ul>
<sc-if value="{{d.hasLinks}}" hint-placeholder-val="{{false}}"><p style="margin: 0; display: flex; flex-wrap: wrap; gap: 4px 16px; font-size: 14px"><sc-for list="{{d.links}}" as="l" hint-placeholder-count="2"><a href="{{l.href}}" target="_blank" rel="noopener noreferrer" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; color: #8EF0C5" aria-label="{{l.aria}}">{{l.t}} ↗</a></sc-for></p></sc-if>
<sc-if value="{{d.hasTr}}" hint-placeholder-val="{{false}}"><details class="dg-tr" style="border-top: 1px solid rgba(255,255,255,0.08); padding-top: 4px"><summary>Read the transcript</summary><ol style="margin: 4px 0 8px; padding-left: 20px; display: flex; flex-direction: column; gap: 6px; font-size: 14px; color: #A3B1AA"><sc-for list="{{d.tr}}" as="t" hint-placeholder-count="3"><li>{{t.t}}</li></sc-for></ol></details></sc-if>
<a href="{{d.svcHref}}" class="nx-more" style="margin-top: auto; padding-top: 8px; display: inline-flex; align-items: center; gap: 8px; min-height: 44px; font-weight: 600; font-size: 15px; color: #F4F7F5">{{d.svcName}} <span class="nx-arrow" aria-hidden="true" style="color: #8EF0C5">›</span></a>
</div>
</article></sc-for>'''

TOOLS_CARDS = f"""<a href="MissedCalls.dc.html" class="dg-tool"><span style="{MONO}; font-size: 11px; letter-spacing: 0.16em; color: #FF8A5C">CALCULATOR · 1 MIN</span><strong style="margin-top: 14px; font-family: 'Inter Tight', sans-serif; font-size: 21px; letter-spacing: -0.02em">Missed-Call Cost Calculator</strong><span style="margin-top: 8px; font-size: 15px; color: #A3B1AA">See what unanswered calls could be costing you each month.</span><span style="margin-top: 18px; color: #8EF0C5; font-weight: 600">Open the calculator ›</span></a>
<a href="Roi.dc.html" class="dg-tool"><span style="{MONO}; font-size: 11px; letter-spacing: 0.16em; color: #FF8A5C">CALCULATOR · 1 MIN</span><strong style="margin-top: 14px; font-family: 'Inter Tight', sans-serif; font-size: 21px; letter-spacing: -0.02em">AI Automation ROI Calculator</strong><span style="margin-top: 8px; font-size: 15px; color: #A3B1AA">Check the yearly savings and payback period of automating a task.</span><span style="margin-top: 18px; color: #8EF0C5; font-weight: 600">Open the calculator ›</span></a>
<a href="Assessment.dc.html" class="dg-tool"><span style="{MONO}; font-size: 11px; letter-spacing: 0.16em; color: #FF8A5C">ASSESSMENT · 2 MIN</span><strong style="margin-top: 14px; font-family: 'Inter Tight', sans-serif; font-size: 21px; letter-spacing: -0.02em">AI Readiness Assessment</strong><span style="margin-top: 8px; font-size: 15px; color: #A3B1AA">Six questions that point to the best place to start with AI.</span><span style="margin-top: 18px; color: #8EF0C5; font-weight: 600">Take the assessment ›</span></a>"""

DG_BODY = f'''<!-- 1 · HERO + TOOLS -->
<section aria-labelledby="dg-h1" style="position: relative; padding: 48px 32px 110px; overflow: hidden; border-bottom: 1px solid rgba(255,255,255,0.05)">
{BG_SVG}
<div style="position: relative; max-width: 1320px; margin: 0 auto">
{crumbs('Free Tools')}
<p class="nx-in" style="margin: 40px 0 24px; display: flex; align-items: center; gap: 10px; {MONO}; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5"><span class="nx-pulse" aria-hidden="true" style="width: 7px; height: 7px; border-radius: 50%; background: #8EF0C5"></span>FREE TOOLS · NO SIGN-UP</p>
<h1 id="dg-h1" class="nx-in" style="margin: 0; max-width: 980px; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(44px, 5.4vw, 78px); line-height: 0.98; letter-spacing: -0.05em; animation-delay: .1s"><span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 55%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">Free AI tools</span> for small businesses.</h1>
<p class="nx-in" style="margin: 28px 0 0; max-width: 660px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Work out what AI and automation could be worth to your business, then watch real systems we built doing the job. Every tool runs in your browser, free, with nothing to sign up for.</p>
<div class="nx-in" style="margin-top: 44px; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 16px; animation-delay: .22s">
{TOOLS_CARDS}
</div>
</div>
</section>

<!-- 2 · DEMO VIDEOS -->
<section id="demos" aria-labelledby="dg-demos-h" style="padding: 120px 32px">
<div style="max-width: 1320px; margin: 0 auto">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">DEMOS · REAL SYSTEMS, RECORDED</p>
<h2 id="dg-demos-h" style="{H2}">See our AI systems <span style="font-weight: 300; color: #8E9B95">at work.</span></h2>
<p style="margin: 20px 0 0; max-width: 660px; font-size: 16.5px; color: #A3B1AA">Short recordings of AI and automation systems we built and run for Nexora Studios itself. No mockups: each video shows the real system doing its job.</p>
<aside aria-label="About these demos" style="margin-top: 24px; max-width: 660px; padding: 16px 18px; border-radius: 14px; border: 1px solid rgba(142,240,197,0.25); background: rgba(142,240,197,0.05); font-size: 13.5px; line-height: 1.6; color: #B7C3BD"><strong style="color: #8EF0C5; font-weight: 600">Transparency note:</strong> These are in-house Nexora Studios systems, not client projects. Where a demo uses made-up data, the video says so.</aside>
<div style="margin-top: 44px; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 340px), 1fr)); gap: 20px; align-items: start">
{DG_CARD.replace('<h2 id="{{d.hid}}"', '<h3 id="{{d.hid}}"').replace('{{d.title}}</h2>', '{{d.title}}</h3>')}
</div>
<div style="margin-top: 56px; padding: clamp(28px, 4vw, 48px); border-radius: 28px; border: 1px solid rgba(255,138,92,0.3); background: radial-gradient(circle at 90% 10%, rgba(255,106,43,0.12), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 24px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 420px; min-width: 0"><h2 style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(26px, 2.6vw, 36px); font-weight: 700; letter-spacing: -0.03em">Want a system like these for your business?</h2><p style="margin: 10px 0 0; font-size: 16px; color: #A3B1AA">Tell us about your process on a free 30-minute call, and we will show you what we would build first.</p></div>
<a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 52px; padding: 0 24px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 15.5px">Book Your AI Discovery Call</a>
</div>
</div>
</section>'''

DG_JS = '''class Component extends DCLogic {
  renderVals() {
    const D = ''' + json.dumps(DEMOS) + ''';
    return {
      demos: D.filter((d) => d.ready).map((d) => ({
        id: d.id, hid: 'dg-' + d.id, eyebrow: d.eyebrow, meta: d.meta, title: d.title, desc: d.desc, video: d.video, poster: d.poster,
        aria: d.title + ' (video, ' + d.seconds + ' seconds)',
        items: d.items.map((t) => ({ t })), links: (d.links || []).map(([t, href]) => ({ t, href, aria: t + ' (opens in a new tab)' })), hasLinks: !!(d.links && d.links.length),
        tr: (d.transcript || []).map((t) => ({ t })), hasTr: !!(d.transcript && d.transcript.length),
        svcName: d.svc[0], svcHref: d.svc[1]
      }))
    };
  }
}'''

PAGES = [
    dict(design='MissedCalls.dc.html', path='/tools/missed-call-calculator/', crumb='Missed-Call Cost Calculator',
         title='Missed-Call Cost Calculator for Small Businesses | Nexora',
         desc='Free missed-call cost calculator: enter five numbers to see what unanswered calls could cost your small business each month and year. No sign-up.',
         body=MC_BODY, code=MC_JS, height=3400, app='Missed-Call Cost Calculator'),
    dict(design='Roi.dc.html', path='/tools/ai-roi-calculator/', crumb='AI Automation ROI Calculator',
         title='AI Automation ROI Calculator for Small Businesses | Nexora',
         desc='Free AI automation ROI calculator: see the yearly savings and payback period of automating a task, including setup and running costs. No sign-up.',
         body=ROI_BODY, code=ROI_JS, height=3200, app='AI Automation ROI Calculator'),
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
    if p['app']:
        graph.append({"@type": "WebApplication", "@id": url + "#app", "name": p['app'], "url": url, "applicationCategory": "BusinessApplication", "operatingSystem": "Any (runs in the browser)", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": SITE + "/#org"}})
    else:
        for dm in [x for x in DEMOS if x['ready']]:
            graph.append({"@type": "VideoObject", "@id": url + "#" + dm['id'], "name": dm['title'], "description": dm['desc'], "thumbnailUrl": SITE + dm['poster'].split('?')[0], "contentUrl": SITE + dm['video'], "uploadDate": dm['date'], "duration": "PT%dS" % dm['seconds'], "publisher": {"@id": SITE + "/#org"}})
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
    open(os.path.join(SRC, 'design', p['design']), 'w').write(page(p['title'], p['desc'], p['body'], p['code'], p['height']))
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
extra = ''.join(f'{li}<a href="{h}" class="nx-foot" style="color: #B7C3BD">{t}</a></li>' for h, t in [('MissedCalls.dc.html', 'Missed-Call Cost Calculator'), ('Roi.dc.html', 'AI ROI Calculator'), ('Demos.dc.html', 'Free Tools')])
if 'MissedCalls.dc.html' not in f:
    open(fp, 'w').write(f.replace(A, A + extra))
cp = os.path.join(SRC, 'static/assets/consent.js')
c = open(cp).read()
M = "  // Contact form sent successfully"
assert M in c
if 'nx:tool' not in c:
    c = c.replace(M, "  // A free tool (calculator) was used: counted once per page view, only when analytics is on\n  document.addEventListener('nx:tool', function (e) {\n    var t = (e && e.detail && e.detail.tool) || 'tool';\n    if (!once('nx-tool-' + t + '-' + location.pathname + '-' + Math.floor(Date.now() / 60000))) return;\n    track('tool_used', { tool_name: t });\n  });\n" + M)
    open(cp, 'w').write(c)
print('wired')
