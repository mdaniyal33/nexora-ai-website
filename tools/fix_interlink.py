# Interlink the free tools + schema touch-ups. Idempotent.
import sys, os, re, json
SRC = sys.argv[1]; D = os.path.join(SRC, 'design')
def rd(f): return open(os.path.join(D, f), encoding='utf-8').read()
def wr(f, s): open(os.path.join(D, f), 'w', encoding='utf-8').write(s)
T = {
 'demo':   ('Receptionist.dc.html', 'LISTEN · 4 DEMO CALLS', 'AI receptionist demo calls', 'Hear four calls answered and booked.'),
 'builder':('Builder.dc.html', 'BUILDER · 2 MINUTES', 'AI receptionist builder', 'Plan the greeting, call flow and handoff rules.'),
 'day':    ('DaySim.dc.html', 'SIMULATION · 1 MINUTE', 'A day with vs without AI', 'Watch one business day run twice, side by side.'),
 'missed': ('MissedCalls.dc.html', 'CALCULATOR', 'Missed-call cost calculator', 'Put a number on unanswered calls.'),
 'roi':    ('Roi.dc.html', 'CALCULATOR', 'AI ROI calculator', 'See the payback of automating one task.'),
 'assess': ('Assessment.dc.html', 'ASSESSMENT · 2 MINUTES', 'AI readiness assessment', 'Six questions, one clear place to start.'),
}
PICKS = {
 'Receptionist.dc.html': ('rc', ['builder', 'missed', 'day', 'roi']),
 'Builder.dc.html':      ('bd', ['demo', 'missed', 'day', 'assess']),
 'DaySim.dc.html':       ('ds', ['builder', 'missed', 'demo', 'roi']),
 'MissedCalls.dc.html':  ('mc', ['demo', 'builder', 'roi', 'day']),
 'Roi.dc.html':          ('roi', ['assess', 'day', 'missed', 'demo']),
 'Assessment.dc.html':   ('ar', ['roi', 'day', 'demo', 'missed']),
}
CARD = 'display: block; height: 100%; box-sizing: border-box; padding: 22px 22px 24px; border-radius: 20px; border: 1px solid rgba(255,255,255,0.08); background: #0A100E; color: inherit'
def section(pre, keys, bottom='20px'):
    lis = ''.join(f'<li><a href="{T[k][0]}" class="nx-link" style="{CARD}"><span style="font-family: \'JetBrains Mono\', monospace; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">{T[k][1]}</span><strong style="display: block; margin-top: 10px; font-family: \'Inter Tight\', sans-serif; font-size: 19px">{T[k][2]}&nbsp;›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; line-height: 1.55; color: #A3B1AA">{T[k][3]}</span></a></li>' for k in keys)
    return (f'<!-- NX-TOOLS -->\n<section aria-labelledby="{pre}-more-h" style="padding: 60px 32px {bottom}">\n<div style="max-width: 1240px; margin: 0 auto">\n'
            f'<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 12px"><h2 id="{pre}-more-h" style="margin: 0; font-family: \'Inter Tight\', sans-serif; font-size: clamp(26px, 2.6vw, 34px); font-weight: 700; letter-spacing: -0.035em">Try another free tool</h2>'
            f'<a href="Demos.dc.html" class="nx-link" style="color: #8EF0C5; font-weight: 600; font-size: 15px">See all free tools ›</a></div>\n'
            f'<ul class="nx-tgrid" style="list-style: none; margin: 24px 0 0; padding: 0; display: grid; gap: 16px">{lis}</ul>\n</div>\n</section>\n<!-- /NX-TOOLS -->\n')
NEXT = lambda href, lead, link: f'<p class="nx-next" style="margin: 18px 0 0; font-size: 14.5px; color: #A3B1AA">{lead} <a href="{href}" class="nx-link" style="color: #8EF0C5; font-weight: 600">{link}&nbsp;›</a></p>'
for f, (pre, keys) in PICKS.items():
    s = rd(f)
    if '<!-- NX-TOOLS -->' in s: continue
    sec = section(pre, keys, '120px' if f == 'Assessment.dc.html' else '20px')
    css = '.nx-tgrid{grid-template-columns:repeat(4,minmax(0,1fr))}@media (max-width:1100px){.nx-tgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}@media (max-width:560px){.nx-tgrid{grid-template-columns:minmax(0,1fr)}}'
    i = s.index('</style>'); s = s[:i] + css + s[i:]
    if '<!-- 5 · MORE FREE TOOLS -->' in s:
        a = s.index('<!-- 5 · MORE FREE TOOLS -->'); b = s.index('<!-- 6 · CTA -->')
        s = s[:a] + sec + '\n' + s[b:]
    elif f in ('MissedCalls.dc.html', 'Roi.dc.html'):
        a = s.index('<!-- 5 · CTA -->'); s = s[:a] + sec + '\n' + s[a:]
    else:  # Assessment: after the FAQ section
        a = s.index('<!-- 3 · FAQ -->'); b = s.index('</section>', a) + len('</section>')
        s = s[:b] + '\n\n' + sec + s[b:]
    # result-stage suggestion
    if f == 'MissedCalls.dc.html':
        old = '<a href="Service-Chatbots.dc.html" class="ft-pill">See how an AI receptionist works ›</a>'
        assert s.count(old) == 1; s = s.replace(old, old.replace('Service-Chatbots', 'Service-Receptionist'))
    if f == 'Roi.dc.html':
        m = re.search(r'(<a href="\{\{svcHref\}\}" class="ft-pill">See \{\{svcName\}\} ›</a>\n<a href="Contact\.dc\.html"[^\n]*</a>\n</div>)', s); assert m
        s = s.replace(m.group(1), m.group(1) + '\n' + NEXT('Assessment.dc.html', 'Not sure which task to start with?', 'Take the AI readiness assessment'), 1)
    if f == 'Builder.dc.html':
        old = '<a href="Contact.dc.html" class="ft-pill" style="margin-top: 22px">Get this built for my business <span aria-hidden="true">›</span></a>'
        assert s.count(old) == 1; s = s.replace(old, old + '\n' + NEXT('Receptionist.dc.html', 'Next free tool:', 'Hear an AI receptionist handle four demo calls'))
    if f == 'Assessment.dc.html':
        old = '<button type="button" class="ar-btn ar-back" onClick="{{restart}}" style="min-height: 48px">↺ Retake Assessment</button>\n</div>'
        assert s.count(old) == 1; s = s.replace(old, old + '\n' + NEXT('Roi.dc.html', 'Next free tool:', 'Check the payback of automating a task'))
    wr(f, s)
# ---- schema / meta
H = os.path.join(SRC, 'seo', 'seo', 'head')
def ld_edit(fname, fn):
    p = os.path.join(H, fname); h = open(p, encoding='utf-8').read()
    def sub(m):
        d = json.loads(m.group(1)); fn(d); return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False) + '</script>'
    h2 = re.sub(r'<script type="application/ld\+json">(.*?)</script>', sub, h, count=1, flags=re.S)
    open(p, 'w', encoding='utf-8').write(h2)
BASE = 'https://ai.nexorastudios.me'
def add_app(d):
    g = d['@graph']
    if any(x.get('@type') == 'WebApplication' for x in g): return
    g.append({"@type": "WebApplication", "@id": BASE + "/ai-readiness-assessment/#app", "name": "AI Readiness Assessment", "url": BASE + "/ai-readiness-assessment/", "applicationCategory": "BusinessApplication", "operatingSystem": "Any (runs in the browser)", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"}, "publisher": {"@id": BASE + "/#org"}})
ld_edit('ai-readiness-assessment.html', add_app)
LIST = [("AI Receptionist Demo Calls", "/tools/ai-receptionist-demo/"), ("AI Receptionist Builder", "/tools/ai-receptionist-builder/"), ("A Day With vs Without AI", "/tools/a-day-with-ai/"), ("Missed Call Cost Calculator", "/tools/missed-call-calculator/"), ("AI Automation ROI Calculator", "/tools/ai-roi-calculator/"), ("AI Readiness Assessment", "/ai-readiness-assessment/")]
NEWDESC = "Free AI tools for small businesses: AI receptionist demo calls and builder, a day-with-AI simulator, missed-call and ROI calculators, and a readiness check."
def add_list(d):
    g = d['@graph']
    for x in g:
        if x.get('@type') == 'WebPage': x['description'] = NEWDESC; x['mainEntity'] = {"@id": BASE + "/free-tools/#tools"}
    if not any(x.get('@type') == 'ItemList' for x in g):
        g.append({"@type": "ItemList", "@id": BASE + "/free-tools/#tools", "name": "Free AI tools for small businesses", "numberOfItems": len(LIST), "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": BASE + u} for i, (n, u) in enumerate(LIST)]})
ld_edit('free-tools.html', add_list)
p = os.path.join(H, 'free-tools.html'); h = open(p, encoding='utf-8').read()
OLD = "Free AI tools for small businesses: a missed-call cost calculator, an AI automation ROI calculator, a readiness assessment and demos of real AI systems."
h = h.replace(OLD, NEWDESC); open(p, 'w', encoding='utf-8').write(h)
print('interlink ok', len(NEWDESC))
