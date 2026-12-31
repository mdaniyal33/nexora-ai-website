# Extra AI Receptionist page sections and site-wide follow-ups; exec'd by apply_rec.py with its globals (SRC, D, rd, wr, once, MONO, PAGE, sp)
import json, os, re, shutil

LINK = 'class="nx-link" style="display: inline-flex; align-items: center; min-height: 32px; color: #8EF0C5; font-size: 14.5px; font-weight: 600"'
WHO = [
  dict(wide=True, cat='HOME SERVICES · PLUMBING, HVAC, ELECTRICAL', t='Home services',
       d="Your phone rings while you're on a job or after hours. The receptionist answers, asks the job type, address and how urgent it is, books an estimate or service visit, and puts urgent calls through to whoever is on call.",
       pts=['After-hours and on-the-job calls', 'Estimates and service visits booked', 'Urgent calls to the on-call tech', 'Job details sent to the office'],
       links=[('#rc-hear', 'Hear the plumber call'), ('DaySim.dc.html', "Play a plumber's day, with and without AI")]),
  dict(cat='DENTAL CLINICS', t='Dental clinics',
       d="Handles new-patient and appointment calls when the front desk is busy or closed, takes messages for the team and passes clinical questions to your staff instead of answering them.",
       links=[('#rc-hear', 'Hear the dental call')]),
  dict(cat='LAW FIRMS & PROFESSIONAL SERVICES', t='Law firms and professional services',
       d="Takes new enquiry details, asks your intake questions and books consultations. Anything that needs advice goes to your team: it doesn't give legal or financial advice.",
       links=[('#rc-hear', 'Hear the law firm call')]),
  dict(cat='REAL ESTATE AGENCIES', t='Real estate agencies',
       d="Answers listing and viewing enquiries, captures buyer and seller details, and books viewings or callbacks with the right agent.",
       links=[('Builder.dc.html', 'Plan yours in the Blueprint Builder')]),
  dict(cat='SALONS & APPOINTMENT-BASED BUSINESSES', t='Salons and appointment-based businesses',
       d="Books appointments and takes change requests while your team is with clients, and answers questions about services and opening hours.",
       links=[('#rc-hear', 'Hear the salon call')]),
]

def who_card(w):
    wide = w.get('wide')
    pts = ''
    if w.get('pts'):
        pts = ('<ul style="list-style: none; margin: 18px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 260px), 1fr)); gap: 8px 20px; font-size: 14.5px; color: #E6EEEA">'
               + ''.join('<li style="display: flex; align-items: center; gap: 10px"><span aria-hidden="true" style="width: 6px; height: 6px; border-radius: 50%%; background: #8EF0C5; flex-shrink: 0"></span>%s</li>' % x for x in w['pts'])
               + '</ul>')
    links = ''.join('<a href="%s" %s>%s ›</a>' % (h, LINK, t) for h, t in w['links'])
    bg = 'linear-gradient(135deg, rgba(20,82,58,0.32), #0A100E 65%)' if wide else '#0A100E'
    bd = 'rgba(142,240,197,0.25)' if wide else 'rgba(255,255,255,0.07)'
    return ('<li class="rc-who-item%s"><article class="nx-c2" style="height: 100%%; box-sizing: border-box; display: flex; flex-direction: column; padding: 26px 24px 24px; border-radius: 18px; border: 1px solid %s; background: %s">' % (' rc-who-wide' if wide else '', bd, bg)
            + '<p style="margin: 0; %s; font-size: 10.5px; letter-spacing: 0.14em; color: #8EF0C5">%s</p>' % (MONO, w['cat'])
            + '<h3 style="margin: 14px 0 8px; font-family: \'Inter Tight\', sans-serif; font-size: %dpx; font-weight: 700; letter-spacing: -0.015em">%s</h3>' % (24 if wide else 20, w['t'])
            + '<p style="margin: 0; max-width: 640px; font-size: 14.5px; line-height: 1.6; color: #A3B1AA">%s</p>%s' % (w['d'], pts)
            + '<div style="margin-top: auto; padding-top: 14px; display: flex; flex-wrap: wrap; gap: 0 22px">%s</div></article></li>' % links)

H2 = "font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(38px, 4.6vw, 64px); line-height: 1.02; letter-spacing: -0.045em"
WHO_HTML = ('<sc-if value="{{is.receptionist}}" hint-placeholder-val="{{false}}">\n'
 '<section aria-labelledby="rc-who-h" style="padding: 120px 32px; border-top: 1px solid rgba(255,255,255,0.05); background: #080D0C">\n<div style="max-width: 1320px; margin: 0 auto">\n'
 '<p style="margin: 0 0 22px; %s; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">USE CASES</p>\n' % MONO +
 '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 20px 64px">\n'
 '<h2 id="rc-who-h" style="flex: 1 1 600px; margin: 0; %s">Who is our AI receptionist <span style="color: #8EF0C5">for?</span></h2>\n' % H2 +
 '<p style="flex: 1 1 360px; max-width: 460px; margin: 0; font-size: 16px; color: #A3B1AA">Businesses that miss calls because they\'re busy with customers or closed. If you rarely miss a call, it may not be worth it, and we\'ll tell you so.</p>\n</div>\n'
 '<ul class="rc-who" style="list-style: none; margin: 52px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 300px), 1fr)); gap: 14px">\n'
 + ''.join(who_card(w) for w in WHO) + '\n</ul>\n</div>\n</section>\n</sc-if>\n\n')

TRUST = [("It can't answer a question", "It says it doesn't know instead of guessing, takes the caller's details and question, and sends them to your team for a callback."),
         ("A transfer goes unanswered", "If nobody picks up, it tells the caller, takes a message, marks it urgent and alerts you right away by text or email."),
         ("A caller needs a specialist", "It shares only guidance you've approved, such as how to turn off a water valve, and never gives medical, legal or financial advice. Anything that needs an expert goes to the right person or becomes a booked callback."),
         ("A callback or urgent alert is needed", "Every call ends with a summary sent to you. Calls you've marked urgent go to your on-call number or trigger an alert, following the rules you set.")]
tcards = ''.join(
    '<li><article class="nx-c2" style="height: 100%%; box-sizing: border-box; padding: 24px; border-radius: 18px; border: 1px solid rgba(255,255,255,0.07); background-color: #0A100E">\n'
    '<p style="margin: 0; %s; font-size: 10.5px; letter-spacing: 0.14em; color: %s">IF · %02d</p>\n' % (MONO, '#FFB28F' if n % 2 else '#8EF0C5', n + 1) +
    '<h3 style="margin: 14px 0 8px; font-family: \'Inter Tight\', sans-serif; font-size: 20px; font-weight: 700; letter-spacing: -0.015em">%s</h3>\n' % t +
    '<p style="margin: 0; font-size: 14.5px; line-height: 1.6; color: #A3B1AA">%s</p>\n</article></li>' % d for n, (t, d) in enumerate(TRUST))
TRUST_HTML = ('<sc-if value="{{is.receptionist}}" hint-placeholder-val="{{false}}">\n'
 '<section aria-labelledby="rc-trust-h" style="padding: 120px 32px; border-top: 1px solid rgba(255,255,255,0.05)">\n<div style="max-width: 1320px; margin: 0 auto">\n'
 '<p style="margin: 0 0 22px; %s; font-size: 12px; letter-spacing: 0.18em; color: #FF9A6B">WHAT HAPPENS WHEN</p>\n' % MONO +
 '<h2 id="rc-trust-h" style="max-width: 900px; margin: 0; %s">When the AI can\'t help, <span style="font-weight: 300; color: #8E9B95">a person can.</span></h2>\n' % H2 +
 '<ul style="list-style: none; margin: 52px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 260px), 1fr)); gap: 14px">\n' + tcards + '\n</ul>\n'
 '<p style="margin: 22px 0 0; max-width: 900px; padding: 16px 20px; border-radius: 14px; border: 1px solid rgba(255,138,92,0.3); background: rgba(255,106,43,0.06); font-size: 14.5px; line-height: 1.6; color: #E6EEEA"><strong style="color: #FFB28F">Emergencies:</strong> an AI receptionist isn\'t an emergency service. In a life-threatening emergency, it tells callers to hang up and call the local emergency number, such as 911 in the US or 999 in the UK.</p>\n'
 '</div>\n</section>\n</sc-if>\n\n')

sd = rd(sp)
if 'rc-who-h' not in sd:
    sd = once(sd, '<!-- 4 · PROCESS -->', WHO_HTML + '<!-- 4 · PROCESS -->', 'who section')
    sd = once(sd, '<!-- 5 · OUTCOMES -->', TRUST_HTML + '<!-- 5 · OUTCOMES -->', 'trust section')
# hero secondary CTA and final-CTA secondary button become per-service (every other service keeps its current link and label)
if '{{howHref}}' not in sd:
    sd = once(sd, '<a href="Process.dc.html" class="nx-ghost" style="color: #F4F7F5; font-weight: 500; font-size: 16px; padding: 16px 28px;',
              '<a href="{{howHref}}" class="nx-ghost" style="color: #F4F7F5; font-weight: 500; font-size: 16px; padding: 16px 28px;', 'hero how link')
    i = sd.index('<a href="Solutions.dc.html" class="nx-ghost" style="color: #F4F7F5; font-weight: 500; font-size: 16px; padding: 16px 28px;')
    j = sd.index('</a>', i) + 4
    old = sd[i:j]; assert 'Explore Industry Solutions' in old
    sd = sd[:i] + old.replace('href="Solutions.dc.html"', 'href="{{cta2Href}}"').replace('Explore Industry Solutions', '{{cta2}}') + sd[j:]
    sd = once(sd, '      s, is, pf,', "      s, is, pf, howHref: s.howHref || 'Process.dc.html', cta2: s.cta2 || 'Explore Industry Solutions', cta2Href: s.cta2Href || 'Solutions.dc.html',", 'render vals')
# consistent numbering 01-08: AI Receptionist is service 04, the four after it move up by one
NUM = [('SERVICE 07 · CUSTOM AI INTEGRATIONS', 'SERVICE 08 · CUSTOM AI INTEGRATIONS'), ('SERVICE 06 · AI DASHBOARDS & INTELLIGENCE', 'SERVICE 07 · AI DASHBOARDS & INTELLIGENCE'),
       ('SERVICE 05 · AI CREATIVE STUDIO', 'SERVICE 06 · AI CREATIVE STUDIO'), ('SERVICE 04 · AI MARKETING AUTOMATION', 'SERVICE 05 · AI MARKETING AUTOMATION')]
if 'SERVICE 08 · CUSTOM' not in sd:
    for a, b in NUM:
        sd = once(sd, '"eyebrow": "%s"' % a, '"eyebrow": "%s"' % b, 'eyebrow ' + a)
wr(sp, sd)

# page-only styles on the AI Receptionist page: balanced 3 x 2 capabilities grid, use-case grid, tighter section spacing
wp = D('design', PAGE); w = rd(wp)
CSS = ('section[aria-labelledby=cap-h] ul{grid-template-columns:repeat(3,minmax(0,1fr))!important}'
       '.rc-who{grid-template-columns:repeat(3,minmax(0,1fr))!important}.rc-who-wide{grid-column:span 2}'
       'main section[style*="padding: 120px 32px"],main section[style*="padding: 110px 32px"]{padding-top:96px!important;padding-bottom:96px!important}'
       'main section[style*="padding: 0 32px 120px"]{padding-bottom:96px!important}'
       '@media (max-width: 1020px){section[aria-labelledby=cap-h] ul,.rc-who{grid-template-columns:repeat(2,minmax(0,1fr))!important}}'
       '@media (max-width: 640px){section[aria-labelledby=cap-h] ul,.rc-who{grid-template-columns:minmax(0,1fr)!important}.rc-who-wide{grid-column:auto}'
       'main section[style*="padding: 120px 32px"],main section[style*="padding: 110px 32px"]{padding-top:72px!important;padding-bottom:72px!important}main section[style*="padding: 0 32px 120px"]{padding-bottom:72px!important}}')
if '.rc-who-wide' not in w:
    w = once(w, '<style>body{margin:0;background:#06090A}', '<style>body{margin:0;background:#06090A} ' + CSS, 'page css')
    wr(wp, w)

# Services page: numbering 01-08 with AI Receptionist as featured 04; ecosystem diagram gets the eighth service
sv = D('design/Services.dc.html'); s = rd(sv)
if 'Eight Nexora Studios services' not in s:
    def row_num(name, old, new):
        global s
        a = s.index('letter-spacing: -0.03em">%s' % name)
        st = s.rfind('<li><article class="nx-c2 nx-svcrow"', 0, a)
        seg = s[st:a]; assert seg.count('>%s</p>' % old) == 1, name
        s = s[:st] + seg.replace('>%s</p>' % old, '>%s</p>' % new) + s[a:]
    for name, old, new in [('Custom AI Integrations', '07', '08'), ('AI Dashboards &amp; Intelligence', '06', '07'), ('AI Creative Studio', '05', '06'), ('AI Marketing Automation', '04', '05'), ('AI Receptionist', '✦', '04')]:
        row_num(name, old, new)
    s = once(s, '>VOICE</span></h3>', '>FEATURED</span></h3>', 'featured badge')
    s = once(s, 'aria-label="Seven Nexora Studios services connected as one AI ecosystem"', 'aria-label="Eight Nexora Studios services connected as one AI ecosystem"', 'diagram aria')
    s = once(s, '>7 SERVICES</p>', '>8 SERVICES</p>', 'diagram count')
    import math
    P = [(round(50 + 35 * math.cos(math.radians(-90 + 45 * k)), 2), round(50 + 39 * math.sin(math.radians(-90 + 45 * k)), 2)) for k in range(8)]
    f2 = lambda v: '%.2f' % v
    old7 = [('50.00', '11.00'), ('80.49', '25.68'), ('88.02', '58.68'), ('66.92', '85.14'), ('33.08', '85.14'), ('11.98', '58.68'), ('19.51', '25.68')]
    target = [0, 1, 2, 4, 5, 6, 7]  # consulting, automation, chatbots, marketing, creative, dashboards, custom; receptionist takes slot 3
    g0 = s.index('<svg aria-hidden="true" viewBox="0 0 100 100" style="position: absolute; inset: 0;'); g1 = s.index('</svg>', g0)
    svg = s[g0:g1]
    pl = re.search(r'<polyline points="[^"]+"', svg).group(0)
    svg = svg.replace(pl, '<polyline points="%s"' % ' '.join('%s,%s' % (f2(x), f2(y)) for x, y in P + P[:1]))
    lines = re.findall(r'<line x1="50" y1="50"[^>]*/>\n', svg); circles = re.findall(r'<circle r="0.7"[^\n]*</circle>\n', svg)
    assert len(lines) == 7 and len(circles) == 7
    tl = lines[1]; tc = circles[1]
    svg = svg.replace(''.join(lines), ''.join(re.sub(r'x2="[^"]+" y2="[^"]+"', 'x2="%s" y2="%s"' % (f2(x), f2(y)), tl) for x, y in P))
    cs = []
    for k, (x, y) in enumerate(P):
        c = circles[0] if k == 0 else tc
        c = re.sub(r'path="M50 50 L[^"]+"', 'path="M50 50 L%s %s"' % (f2(x), f2(y)), c)
        c = re.sub(r'begin="[^"]+"', 'begin="%.2fs"' % (k * 0.4), c)
        c = re.sub(r'dur="[^"]+"', 'dur="%.1fs"' % (3.2 + 0.7 * (k % 3)), c)
        cs.append(c)
    svg = svg.replace(''.join(circles), ''.join(cs))
    s = s[:g0] + svg + s[g1:]
    u0 = s.index('<ul aria-label="Our services" style="list-style: none; margin: 0; padding: 0; position: absolute; inset: 0">'); u1 = s.index('</ul>', u0)
    ul = s[u0:u1]
    for (ox, oy), k in zip(old7, target):
        ul = ul.replace('left: %s%%; top: %s%%;' % (ox, oy), 'left: @%s%%; top: @%s%%;' % (f2(P[k][0]), f2(P[k][1])), 1)
    ul = ul.replace('@', '')
    lis = re.findall(r'<li style="position: absolute;[^\n]*</li>', ul)
    chat = next(l for l in lis if 'Service-Chatbots.dc.html' in l)
    rec = re.sub(r'left: [0-9.]+%; top: [0-9.]+%;', 'left: %s%%; top: %s%%;' % (f2(P[3][0]), f2(P[3][1])), chat)
    rec = rec.replace('Service-Chatbots.dc.html', PAGE).replace('</span>AI Chatbots</a>', '</span>AI Receptionist</a>')
    assert 'AI Receptionist</a>' in rec
    ul = ul.replace(chat, chat + '\n' + rec, 1)
    s = s[:u0] + ul + s[u1:]
    wr(sv, s)

# Services hub metadata: seven -> eight services
SV_OLD = 'Seven AI consulting and automation services for small businesses: consulting, process automation, chatbots, marketing, creative, dashboards and integrations.'
SV_NEW = 'Eight AI consulting and automation services for small businesses: consulting, automation, chatbots, an AI receptionist, marketing, creative, dashboards and integrations.'
for f in [D('design/Services.dc.html'), D('seo/seo/head/services.html')]:
    t = rd(f)
    if SV_OLD in t: wr(f, t.replace(SV_OLD, SV_NEW))
P_ = json.loads(rd(D('seo/seo/pages.json')))
for pg in P_['pages']:
    if pg['path'] == '/services/' and pg['description'] == SV_OLD:
        pg['description'] = SV_NEW; pg['description_length'] = len(SV_NEW)
wr(D('seo/seo/pages.json'), json.dumps(P_, indent=1, ensure_ascii=False) + '\n')
shutil.copy('/home/claude/tools-build/og-services.jpg', D('static/og/services.jpg'))

# Homepage: numbering matches the Services page (02 automation ... 08 custom); AI Receptionist is featured 04; launcher compacts over the services grid
mp = D('design/Main.dc.html'); m = rd(mp)
if 'nx-svc-in' not in m:
    a0 = m.index('<section id="services"'); a1 = m.index('</section>', a0)
    sec = m[a0:a1]
    sec = once(sec, '>FLAGSHIP</span><span', '>FLAGSHIP</span><span', 'flagship')
    fl = sec.index('>FLAGSHIP</span>'); fn = sec.index('>05</span>', fl)
    sec = sec[:fn] + '>07</span>' + sec[fn + len('>05</span>'):]
    def card_num(h3, old, new, color=None):
        global sec
        a = sec.index('letter-spacing: -0.02em">%s</h3>' % h3)
        st = sec.rfind('<article class="nx-c2"', 0, a); seg = sec[st:a]
        assert seg.count('>%s</span>' % old) == 1, h3
        seg2 = seg.replace('>%s</span>' % old, '>%s</span>' % new)
        if color: seg2 = seg2.replace('color: #7D8B85">%s</span>' % new, 'color: %s">%s</span>' % (color, new))
        sec = sec[:st] + seg2 + sec[a:]
    for h3, old, new in [('Custom AI Integrations', '06', '08'), ('AI Creative Studio', '04', '06'), ('AI Marketing Automation', '03', '05'),
                         ('AI Chatbots &amp; Customer Support', '02', '03'), ('AI Business Automation', '01', '02')]:
        card_num(h3, old, new)
    card_num('AI Receptionist', 'NEW', 'FEATURED · 04', '#8EF0C5')
    m = m[:a0] + sec + m[a1:]
    m = once(m, '<style>body{margin:0;background:#06090A}</style>',
             '<style>body{margin:0;background:#06090A} html.nx-svc-in .nxa-launch{opacity:0;visibility:hidden;pointer-events:none} .nxa-launch{transition:opacity .25s,visibility .25s,transform .25s,box-shadow .25s,border-color .25s}</style>', 'home css')
    m = once(m, 'componentDidMount() {',
             "componentDidMount() { try { const el = document.getElementById('services'); if (el && 'IntersectionObserver' in window) { new IntersectionObserver((es) => { document.documentElement.classList.toggle('nx-svc-in', es[0].isIntersecting); }).observe(el); } } catch (e) {}", 'home observer')
    wr(mp, m)

# later wording fixes, applied even when the sections already exist
sd = rd(sp)
for a, b in [('font-size: 15px">Get a personalized quote</a>', 'font-size: 15px">Book a call for your quote</a>')]:
    if a in sd: sd = sd.replace(a, b)
wr(sp, sd)
