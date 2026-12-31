# Homepage conversion improvements (idempotent). argv[1] = unpacked source dir.
import os, sys, json
SRC = sys.argv[1]
p = os.path.join(SRC, 'design/Main.dc.html')
s = open(p, encoding='utf-8').read()
def once(a, b, what):
    global s
    assert s.count(a) == 1, f'{what}: {s.count(a)} matches'
    s = s.replace(a, b, 1)
if 'id="free-tools"' in s:
    print('already applied'); sys.exit(0)

MONO = "font-family: 'JetBrains Mono', monospace"
TIGHT = "font-family: 'Inter Tight', sans-serif"
PHONE = 'M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z'

# 1. announcement bar -> featured AI receptionist demos
once('AI assistants that answer and qualify enquiries while you sleep. <a href="Service-Chatbots.dc.html" class="nx-more" style="display: inline-flex; align-items: center; gap: 6px; font-weight: 600">See how it works <span class="nx-arrow" aria-hidden="true">›</span></a>',
     'Experience our AI Receptionist with 4 recorded demo calls. <a href="Receptionist.dc.html" class="nx-more" style="display: inline-flex; align-items: center; gap: 6px; font-weight: 600">Listen free <span class="nx-arrow" aria-hidden="true">›</span></a>',
     'announcement')

# 2. hero: one subtle text link under the two buttons
A = 'min-height: 54px; box-sizing: border-box; backdrop-filter: blur(6px)">Explore Our Solutions</a>\n</div>\n'
once(A, A + '<p class="nx-in" style="margin: 18px 0 0; font-size: 14.5px; color: #98A6A0; animation-delay: 1.1s">Not ready to talk yet? <a href="#free-tools" class="nx-link" style="color: #8EF0C5; font-weight: 500">Try our free AI tools and hear a recorded receptionist demo</a> <span aria-hidden="true" style="color: #8EF0C5">›</span></p>\n', 'hero link')

# 3. capability strip names all eight services
once('Capabilities: business automation, AI chatbots, marketing automation,', 'Capabilities: business automation, AI chatbots, AI receptionist, marketing automation,', 'strip sr')
old = '<span>AI Chatbots</span><span style="color: #FF8A5C">✦</span>'
assert s.count(old) == 2
s = s.replace(old, '<span>AI Chatbots</span><span style="color: #FF8A5C">✦</span><span>AI Receptionist</span><span style="color: #8EF0C5">✦</span>')

# 4. free tools section after the hero strip
bars = ''.join('<span style="flex: 1; max-width: 5px; height: %d%%; border-radius: 3px; background: %s"></span>' % (h, '#FF8A5C' if i % 5 == 2 else '#8EF0C5')
               for i, h in enumerate([28, 46, 70, 38, 88, 56, 32, 64, 94, 48, 30, 72, 54, 84, 40, 60, 26, 50, 78, 44, 66, 34, 58, 90, 42, 62, 30, 52]))
TOOLS = [
    ('Receptionist.dc.html', 'LISTEN', '#8EF0C5', 'AI Receptionist Demo Calls', 'Four recorded calls for a plumber, a dentist, a law firm and a salon, with the transcript, booking and owner text appearing live.', [PHONE]),
    ('Builder.dc.html', 'DESIGN', '#8EF0C5', 'AI Receptionist Blueprint Builder', 'Make four choices and get a plain-English blueprint: greeting, call flow, questions and handoff rules.', ['M12 20h9', 'M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z']),
    ('DaySim.dc.html', 'SIMULATE', '#FFB28F', 'A Day With vs Without AI', 'Watch the same small business day twice, by hand and with AI, side by side. Set your own calls and enquiries.', ['M12 3v18', 'M3 12h4l3-7 4 14 3-7h4']),
    ('MissedCalls.dc.html', 'CALCULATE', '#8EF0C5', 'Missed-Call Cost Calculator', 'Move the sliders to estimate what unanswered calls could be costing your business each year.', ['M5 4h14a1 1 0 0 1 1 1v14a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V5a1 1 0 0 1 1-1z', 'M8 8h8M8 12h2M14 12h2M8 16h2M14 16h2']),
    ('Roi.dc.html', 'ESTIMATE', '#8EF0C5', 'AI ROI Calculator', 'See the yearly savings and payback period of automating a task, including setup and running costs.', ['M3 3v18h18', 'M7 15l4-4 3 3 5-6']),
]
tiles = ''.join(f'''<li><a href="{h}" class="nx-c2 nx-ft-tile" style="display: flex; gap: 16px; align-items: flex-start; padding: 18px 20px; border-radius: 16px; border: 1px solid rgba(255,255,255,0.07); background-color: #0A100E; color: inherit; text-decoration: none">
<span aria-hidden="true" style="flex-shrink: 0; width: 40px; height: 40px; border-radius: 12px; border: 1px solid rgba(142,240,197,0.25); background: rgba(142,240,197,0.06); display: grid; place-items: center; color: {c}"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{''.join('<path d="%s"/>' % d for d in ic)}</svg></span>
<span style="flex: 1; min-width: 0"><span style="display: block; {MONO}; font-size: 10.5px; letter-spacing: 0.16em; color: {c}">{n:02d} · {lab}</span><span style="display: block; margin-top: 6px; {TIGHT}; font-size: 18px; font-weight: 700; letter-spacing: -0.015em; color: #F4F7F5">{t}</span><span style="display: block; margin-top: 4px; font-size: 14px; line-height: 1.55; color: #A3B1AA">{d}</span></span>
<span class="nx-arrow" aria-hidden="true" style="flex-shrink: 0; align-self: center; color: #8EF0C5; font-size: 20px">›</span></a></li>''' for n, (h, lab, c, t, d, ic) in enumerate(TOOLS, 1))
FREE = f'''<!-- FREE TOOLS -->
<section id="free-tools" aria-labelledby="ft-h" style="position: relative; scroll-margin-top: 80px; padding: 112px 32px; background: radial-gradient(ellipse 55% 60% at 20% 30%, rgba(20,82,58,0.28), rgba(6,9,10,0) 70%)">
<div style="max-width: 1320px; margin: 0 auto; display: flex; flex-wrap: wrap; gap: 48px 64px; align-items: flex-start">
<div style="flex: 1 1 480px; min-width: 0">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #FF9A6B">FREE AI TOOLS · NO SIGN-UP</p>
<h2 id="ft-h" style="margin: 0; {TIGHT}; font-weight: 700; font-size: clamp(40px, 5vw, 68px); line-height: 1; letter-spacing: -0.045em">Experience AI <span style="color: #8EF0C5">before you invest.</span></h2>
<p style="margin: 22px 0 0; max-width: 520px; font-size: 16.5px; line-height: 1.65; color: #A3B1AA">Listen, plan and run the numbers yourself. Five free tools that show how an AI receptionist and everyday automations work, so you can judge what AI would do for your business before you talk to us.</p>
<div class="nx-bd nx-bd-on" style="position: relative; margin-top: 36px; border-radius: 22px; border: 1px solid rgba(142,240,197,0.22); background: linear-gradient(180deg, #0C1513, #080E0C); box-shadow: 0 40px 100px rgba(0,0,0,0.5); overflow: hidden">
<div style="display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 8px 12px; padding: 13px 18px; border-bottom: 1px solid rgba(255,255,255,0.07); {MONO}; font-size: 10.5px; letter-spacing: 0.12em">
<span style="display: inline-flex; align-items: center; gap: 8px; color: #8EF0C5"><span class="nx-pulse" style="width: 7px; height: 7px; border-radius: 50%; background: #8EF0C5"></span>RECORDED DEMO CALL</span>
<span style="padding: 3px 8px; border-radius: 999px; border: 1px solid rgba(255,138,92,0.35); color: #FFB28F">FICTIONAL BUSINESS · AI VOICES</span>
</div>
<div style="padding: 20px 20px 22px">
<div style="display: flex; align-items: center; gap: 12px">
<span aria-hidden="true" style="flex-shrink: 0; width: 40px; height: 40px; border-radius: 50%; display: grid; place-items: center; background: rgba(142,240,197,0.1); color: #8EF0C5"><svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{PHONE}"/></svg></span>
<span style="flex: 1; min-width: 0"><span id="ft-call-t" style="display: block; {TIGHT}; font-size: 18px; font-weight: 700; color: #F4F7F5">A burst pipe at 9:47 PM</span><span style="display: block; {MONO}; font-size: 11px; color: #98A6A0">Plumbing company · after hours · 0:54</span></span>
</div>
<div aria-hidden="true" style="margin-top: 16px; height: 40px; display: flex; align-items: center; gap: 3px">{bars}</div>
<ol aria-label="Opening of the demo call transcript" style="list-style: none; margin: 14px 0 0; padding: 0; display: flex; flex-direction: column; gap: 8px; font-size: 13.5px; line-height: 1.5">
<li style="padding: 9px 12px; border-radius: 12px 12px 12px 4px; border: 1px solid rgba(142,240,197,0.2); background: #0A1411; color: #D7E2DD"><span style="display: block; {MONO}; font-size: 10px; letter-spacing: 0.12em; color: #8EF0C5">AI RECEPTIONIST</span>Thanks for calling Ridgeline Plumbing and Heating. I'm the virtual assistant. How can I help tonight?</li>
<li style="align-self: flex-end; max-width: 88%; padding: 9px 12px; border-radius: 12px 12px 4px 12px; background: #1B2A25; color: #F4F7F5"><span style="display: block; {MONO}; font-size: 10px; letter-spacing: 0.12em; color: #98A6A0; text-align: right">CALLER</span>Hi, the pipe under my kitchen sink just burst. There's water all over the floor.</li>
</ol>
<audio controls preload="none" aria-labelledby="ft-call-t" style="margin-top: 16px; width: 100%; height: 40px; color-scheme: dark"><source src="/assets/receptionist/call-plumber.mp3" type="audio/mpeg"></audio>
<p style="margin: 12px 0 0; font-size: 13px; line-height: 1.55; color: #8E9B95">A demo call with a fictional business and AI-generated voices. <a href="Receptionist.dc.html" class="nx-link" style="color: #8EF0C5">Hear all four calls with live transcripts</a>.</p>
</div>
</div>
</div>
<div style="flex: 1 1 460px; min-width: 0">
<ul aria-label="Free AI tools" class="nx-ft-list" style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 10px">
{tiles}
</ul>
<div style="margin-top: 22px; display: flex; flex-wrap: wrap; align-items: center; gap: 12px 20px">
<a href="Demos.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; gap: 8px; min-height: 50px; padding: 0 24px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 600; font-size: 15px">View all free tools <span class="nx-arrow" aria-hidden="true">›</span></a>
<span style="font-size: 13.5px; color: #8E9B95">Free to use. No sign-up required. Email delivery of your blueprint is optional.</span>
</div>
</div>
</div>
</section>

'''
once('<!-- INTRODUCTION: BEFORE / AFTER -->', FREE + '<!-- INTRODUCTION: BEFORE / AFTER -->', 'free tools section')

# 5. industry section after "solutions by need"
IND_HTML = f'''<!-- INDUSTRIES -->
<section id="industries" aria-labelledby="ind-h" style="padding: 112px 32px; background: #080D0C; border-top: 1px solid rgba(255,255,255,0.05)">
<div style="max-width: 1320px; margin: 0 auto">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">INDUSTRY SOLUTIONS</p>
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 24px 64px">
<h2 id="ind-h" style="flex: 1 1 520px; margin: 0; {TIGHT}; font-weight: 700; font-size: clamp(40px, 5vw, 68px); line-height: 1; letter-spacing: -0.045em">Your industry. <span style="color: #8EF0C5">Your workflow.</span></h2>
<p style="flex: 1 1 380px; max-width: 460px; margin: 0; font-size: 16px; color: #A3B1AA">Choose your industry to see where AI usually helps first, across our eight services. Every project still starts with how your business runs today.</p>
</div>
<div style="margin-top: 44px; display: flex; flex-wrap: wrap; gap: 20px 32px; align-items: flex-start">
<div role="tablist" aria-label="Industries" aria-orientation="vertical" onKeyDown="{{{{indKey}}}}" class="nx-ind-tabs" style="flex: 0 1 290px; min-width: 0; display: flex; gap: 8px">
<sc-for list="{{{{inds}}}}" as="t" hint-placeholder-count="6">
<button type="button" role="tab" id="{{{{t.tabId}}}}" aria-controls="ind-panel" aria-selected="{{{{t.selected}}}}" tabindex="{{{{t.ti}}}}" onClick="{{{{t.pick}}}}" class="nx-tab nx-ind-tab" style="min-height: 48px; padding: 0 18px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.12); background-color: transparent; color: #C8D3CE; font-family: Inter, sans-serif; font-size: 14.5px; font-weight: 500; text-align: left">{{{{t.label}}}}</button>
</sc-for>
</div>
<div id="ind-panel" role="tabpanel" aria-labelledby="{{{{ind.tabId}}}}" class="nx-bd nx-bd-on" style="position: relative; flex: 1 1 560px; min-width: 0; padding: clamp(24px, 3.2vw, 36px); border-radius: 24px; border: 1px solid rgba(142,240,197,0.22); background: linear-gradient(180deg, #0B1513, #08100E)">
<p style="margin: 0; {MONO}; font-size: 11px; letter-spacing: 0.16em; color: #FF9A6B">{{{{ind.eyebrow}}}}</p>
<h3 style="margin: 14px 0 0; {TIGHT}; font-size: clamp(24px, 2.4vw, 32px); font-weight: 700; letter-spacing: -0.03em">{{{{ind.title}}}}</h3>
<p style="margin: 12px 0 0; max-width: 640px; font-size: 15.5px; line-height: 1.6; color: #B7C3BD">{{{{ind.lead}}}}</p>
<ol style="list-style: none; margin: 24px 0 0; padding: 0; display: flex; flex-direction: column; gap: 8px">
<sc-for list="{{{{ind.cases}}}}" as="c" hint-placeholder-count="3">
<li style="display: flex; flex-wrap: wrap; align-items: center; gap: 8px 16px; padding: 14px 16px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.07); background: #0A100E">
<span style="{MONO}; font-size: 11px; color: #8EF0C5">{{{{c.n}}}}</span>
<span style="flex: 1 1 260px; min-width: 0; font-size: 15px; color: #E6EDEA">{{{{c.t}}}}</span>
<a href="{{{{c.href}}}}" class="nx-pill" style="display: inline-flex; align-items: center; min-height: 36px; padding: 0 14px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.28); color: #8EF0C5; font-size: 13px; font-weight: 500">{{{{c.svc}}}} ›</a>
</li>
</sc-for>
</ol>
<p style="margin: 22px 0 0; {MONO}; font-size: 10.5px; letter-spacing: 0.16em; color: #7D8B85">SEE IT AND TRY IT</p>
<ul style="list-style: none; margin: 8px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 0 22px">
<sc-for list="{{{{ind.links}}}}" as="l" hint-placeholder-count="3">
<li><a href="{{{{l.href}}}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 40px; color: #8EF0C5; font-size: 14.5px; font-weight: 600">{{{{l.t}}}} ›</a></li>
</sc-for>
</ul>
<p style="margin: 14px 0 0; font-size: 13px; color: #8E9B95">Examples of where AI tends to help. What we build depends on your tools, your rules and your customers.</p>
</div>
</div>
</div>
</section>

'''
once('<!-- AI OPPORTUNITY CHECK -->', IND_HTML + '<!-- AI OPPORTUNITY CHECK -->', 'industries section')

R = ('AI Receptionist', 'Service-Receptionist.dc.html'); AU = ('AI Business Automation', 'Service-Automation.dc.html'); DB = ('AI Dashboards', 'Service-Dashboards.dc.html')
CB = ('AI Chatbots', 'Service-Chatbots.dc.html'); MK = ('AI Marketing Automation', 'Service-Marketing.dc.html'); CR = ('AI Creative Studio', 'Service-Creative.dc.html')
CU = ('Custom AI Integrations', 'Service-Custom.dc.html'); CO = ('AI Consulting', 'Service-Consulting.dc.html')
IND = [
  dict(label='Home services', eyebrow='PLUMBING · HVAC · ELECTRICAL', title='Home services and trades',
       lead="Calls come in while you're on a job or after hours, quotes go cold and the numbers live in three places. Start where the money leaks.",
       cases=[("Answer after-hours and on-the-job calls, and put urgent ones through to whoever is on call", R),
              ("Follow up open estimates automatically, so quotes don't go quiet", AU),
              ("See new leads, booked jobs and open quotes in one view", DB)],
       links=[("Hear the plumber demo call", 'Receptionist.dc.html'), ("Play a plumber's day, with and without AI", 'DaySim.dc.html'), ("AI for contractors", 'Solutions.dc.html#home-services')]),
  dict(label='Dental and healthcare', eyebrow='DENTAL · CLINICS · PRACTICES', title='Dental and healthcare practices',
       lead="The front desk can't answer every call while patients are in the chair. AI can handle the routine requests and leave clinical questions to your team.",
       cases=[("Handle new-patient and appointment calls when the front desk is busy or closed", R),
              ("Answer common questions on your website and pass clinical ones to staff", CB),
              ("Send appointment reminders and recall messages", AU)],
       links=[("Hear the dental demo call", 'Receptionist.dc.html'), ("Dental AI receptionist: what to check first", '/blog/dental-ai-receptionist/'), ("AI for dental and professional practices", 'Solutions.dc.html#dental-practices')]),
  dict(label='Law and professional services', eyebrow='LAW FIRMS · ACCOUNTANTS · CONSULTANTS', title='Law firms and professional services',
       lead="New enquiries need fast, careful intake, and advice must stay with qualified people. AI takes the details; your team makes the calls.",
       cases=[("Take new enquiry details, ask your intake questions and book consultations", R),
              ("Summarize intake notes and documents for your team to review", CU),
              ("Decide where AI is safe and useful in your practice before you build anything", CO)],
       links=[("Hear the law firm demo call", 'Receptionist.dc.html'), ("AI receptionist for law firms", '/blog/ai-receptionist-for-law-firms/'), ("AI for professional practices", 'Solutions.dc.html#dental-practices')]),
  dict(label='Real estate', eyebrow='AGENCIES · BROKERS · PROPERTY TEAMS', title='Real estate agencies',
       lead="Listing and viewing enquiries arrive at all hours, and every new listing needs photos, posts and follow-ups.",
       cases=[("Reply to listing and viewing enquiries and book viewings or callbacks", CB),
              ("Turn listing photos into on-brand posts and ads", CR),
              ("Keep buyer and seller leads warm with timely follow-ups", MK)],
       links=[("AI for real estate", 'Solutions.dc.html#real-estate'), ("Plan a receptionist in the Blueprint Builder", 'Builder.dc.html')]),
  dict(label='E-commerce', eyebrow='ONLINE STORES · DTC BRANDS', title='E-commerce businesses',
       lead="Order questions, product content and reports pile up as you grow. AI keeps the routine moving so you can focus on products and customers.",
       cases=[("Answer order, shipping and product questions around the clock", CB),
              ("Produce product visuals and ad creatives in your brand style", CR),
              ("Track sales, ads and stock in one dashboard with plain-English summaries", DB)],
       links=[("AI for e-commerce brands", 'Solutions.dc.html#ecommerce'), ("Estimate savings with the AI ROI calculator", 'Roi.dc.html')]),
  dict(label='Salons and appointments', eyebrow='SALONS · STUDIOS · APPOINTMENT-BASED', title='Salons and appointment-based businesses',
       lead="Your team is with clients when the phone rings. Bookings, reminders and social posts can run in the background.",
       cases=[("Book appointments while your team is with clients", R),
              ("Send reminders and rebooking messages", MK),
              ("Turn photos of your work into on-brand social posts", CR)],
       links=[("Hear the salon demo call", 'Receptionist.dc.html'), ("Estimate your missed-call cost", 'MissedCalls.dc.html'), ("AI for local service businesses", 'Solutions.dc.html#local-businesses')]),
]
once('    const st = this.state || {};\n', '    const st = this.state || {};\n    const IND = ' + json.dumps(IND, ensure_ascii=False) + ';\n    const ii = Math.min(st.ind || 0, IND.length - 1);\n', 'IND data')
once('      faqs: faqs.map(',
     "      inds: IND.map((x, i) => ({ label: x.label, tabId: 'ind-tab-' + i, selected: i === ii ? 'true' : 'false', ti: i === ii ? '0' : '-1', pick: () => this.setState({ ind: i }) })),\n      indKey: (ev) => {\n        const k = ev.key; const n = IND.length;\n        if (!['ArrowDown', 'ArrowRight', 'ArrowUp', 'ArrowLeft', 'Home', 'End'].includes(k)) return;\n        ev.preventDefault();\n        const next = k === 'Home' ? 0 : k === 'End' ? n - 1 : (k === 'ArrowDown' || k === 'ArrowRight') ? (ii + 1) % n : (ii - 1 + n) % n;\n        this.setState({ ind: next });\n        setTimeout(() => { const el = document.getElementById('ind-tab-' + next); if (el) el.focus(); }, 0);\n      },\n"
     "      ind: { tabId: 'ind-tab-' + ii, eyebrow: IND[ii].eyebrow, title: IND[ii].title, lead: IND[ii].lead, cases: IND[ii].cases.map(([t, sv], i) => ({ t, n: two(i + 1), svc: sv[0], href: sv[1] })), links: IND[ii].links.map(([t, href]) => ({ t, href })) },\n"
     "      faqs: faqs.map(", 'IND vals')

# 6. Why Nexora: replace the illustrative example build with real in-house implementations
a0 = s.index('EXAMPLE BUILD · ILLUSTRATIVE'); st0 = s.rfind('<article', 0, a0); en0 = s.index('</article>', a0) + len('</article>')
INHOUSE = f'''<div style="margin-top: 44px">
<p style="margin: 0 0 14px; {MONO}; font-size: 11px; letter-spacing: 0.16em; color: #7D8B85">SEE OUR AI SYSTEMS IN ACTION</p>
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 420px), 1fr)); gap: 14px">
<article class="nx-c2" style="display: flex; flex-direction: column; padding: 28px; border-radius: 22px; border: 1px solid rgba(142,240,197,0.2); background: linear-gradient(135deg, rgba(20,82,58,0.3), #0A100E 60%)">
<p style="margin: 0; display: inline-flex; align-items: center; gap: 8px; {MONO}; font-size: 10.5px; letter-spacing: 0.14em; color: #8EF0C5"><span class="nx-pulse" style="width: 7px; height: 7px; border-radius: 50%; background: #8EF0C5"></span>IN-HOUSE · OUR OWN AI RECEPTIONIST</p>
<h3 style="margin: 16px 0 0; {TIGHT}; font-size: 24px; font-weight: 700; letter-spacing: -0.02em">Our phone line is answered by AI</h3>
<p style="margin: 10px 0 0; font-size: 15px; line-height: 1.65; color: #B7C3BD">The number at the top of this site is answered by the AI receptionist we set up for Nexora Studios itself, the same kind of system we build for small businesses. It is our own setup, not a client system.</p>
<div aria-hidden="true" style="margin-top: 20px; display: flex; align-items: center; gap: 12px; padding: 12px 14px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.07); background: #070C0B">
<span style="flex-shrink: 0; width: 34px; height: 34px; border-radius: 50%; display: grid; place-items: center; background: rgba(142,240,197,0.1); color: #8EF0C5"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{PHONE}"/></svg></span>
<span style="flex: 1; min-width: 0; {MONO}; font-size: 11.5px; color: #C8D3CE">Nexora Studios · main line</span>
<span style="{MONO}; font-size: 10.5px; letter-spacing: 0.12em; color: #8EF0C5">AI · LIVE</span>
</div>
<div style="margin-top: auto; padding-top: 18px; display: flex; flex-wrap: wrap; gap: 0 22px">
<a href="Service-Receptionist.dc.html" class="nx-more" style="display: inline-flex; align-items: center; gap: 8px; min-height: 44px; font-weight: 600; font-size: 14.5px">See the AI receptionist service <span class="nx-arrow" aria-hidden="true">›</span></a>
<a href="Receptionist.dc.html" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; color: #8EF0C5; font-size: 14.5px">Hear the demo calls ›</a>
</div>
</article>
<article class="nx-c2" style="display: flex; flex-wrap: wrap; gap: 22px; padding: 28px; border-radius: 22px; border: 1px solid rgba(255,255,255,0.08); background-color: #0A100E">
<div style="flex: 0 0 150px; max-width: 150px">
<video controls playsinline preload="none" poster="/assets/marketing-automation-demo-poster-sm.jpg" width="300" height="533" aria-label="25-second recording of the in-house social media automation Nexora Studios runs for itself: content creation, captions for each platform, scheduling with Buffer and the published posts" style="display: block; width: 100%; height: auto; aspect-ratio: 9 / 16; border-radius: 16px; background: #000; border: 1px solid rgba(142,240,197,0.18)"><source src="/assets/marketing-automation-demo.mp4" type="video/mp4"></video>
</div>
<div style="flex: 1 1 220px; min-width: 0; display: flex; flex-direction: column">
<p style="margin: 0; {MONO}; font-size: 10.5px; letter-spacing: 0.14em; color: #FFB28F">IN-HOUSE · OUR MARKETING AUTOMATION</p>
<h3 style="margin: 16px 0 0; {TIGHT}; font-size: 24px; font-weight: 700; letter-spacing: -0.02em">Our own posts, planned and scheduled by our workflow</h3>
<p style="margin: 10px 0 0; font-size: 15px; line-height: 1.65; color: #B7C3BD">A 25-second recording of the system that creates, captions and schedules Nexora Studios' social posts through Buffer. Only posts that were already published are shown.</p>
<a href="Service-Marketing.dc.html" class="nx-more" style="margin-top: auto; padding-top: 18px; display: inline-flex; align-items: center; gap: 8px; min-height: 44px; font-weight: 600; font-size: 14.5px">See AI marketing automation <span class="nx-arrow" aria-hidden="true">›</span></a>
</div>
</article>
</div>
</div>'''
s = s[:st0] + INHOUSE + s[en0:]

# 7. In Short: name the AI receptionist and link its service page
once('business process automation, AI chatbots, marketing automation, creative production and business dashboards',
     'business process automation, AI chatbots, AI receptionists, marketing automation, creative production and business dashboards', 'in short text')
L = '<li><a href="Service-Chatbots.dc.html" class="nx-pill"'
i = s.index(L, s.index('id="short-h"')); j = s.index('</li>', i) + 5
li = s[i:j]
new = li.replace('Service-Chatbots.dc.html', 'Service-Receptionist.dc.html').replace('AI chatbot development ›', 'AI receptionist service ›')
assert 'AI receptionist service' in new
s = s[:j] + '\n' + new + s[j:]

# 8. styles + demo-play tracking (existing nx:tool -> tool_used event)
once('<style>body{margin:0;background:#06090A}', '<style>body{margin:0;background:#06090A} .nx-ind-tabs{flex-direction:column} .nx-ind-tab{width:100%} @media (max-width: 900px){.nx-ind-tabs{flex-direction:row;flex-wrap:wrap;flex-basis:100%!important}.nx-ind-tab{width:auto}} .nx-ind-tab[aria-selected="true"]{background-color:rgba(142,240,197,0.1)!important;border-color:rgba(142,240,197,0.5)!important;color:#FFFFFF!important} .nx-ft-tile:hover .nx-arrow{transform:translateX(3px)} @media (max-width: 600px){.nx-ft-list{gap:8px!important}.nx-ft-tile{padding:14px 16px!important;gap:12px!important}} .nx-ft-tile .nx-arrow{transition:transform .2s}', 'home css')
once('componentDidMount() { try {', "componentDidMount() { try { const fs = document.getElementById('free-tools'); if (fs && 'IntersectionObserver' in window) { const io = new IntersectionObserver((es) => { if (es[0].isIntersecting) { io.disconnect(); const fa = document.querySelector('#free-tools audio'); if (fa && fa.readyState === 0) { fa.preload = 'metadata'; fa.load(); } } }); io.observe(fs); } } catch (e) {} try { if (!window.__nxFtPlay) { window.__nxFtPlay = true; document.addEventListener('play', (e) => { const t = e.target; if (t && t.closest && t.closest('#free-tools')) document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_receptionist_demo' } })); }, true); } } catch (e) {} try {", 'play tracking')
open(p, 'w', encoding='utf-8').write(s)
import shutil
shutil.copy('/home/claude/tools-build/marketing-automation-demo-poster-sm.jpg', os.path.join(SRC, 'static/assets/marketing-automation-demo-poster-sm.jpg'))
print('home ok')

# launcher: also hidden while the Free Tools and Industry sections are on screen (same rule as the services grid)
p = os.path.join(SRC, 'design/Main.dc.html'); s = open(p, encoding='utf-8').read()
OLDO = "const el = document.getElementById('services'); if (el && 'IntersectionObserver' in window) { new IntersectionObserver((es) => { document.documentElement.classList.toggle('nx-svc-in', es[0].isIntersecting); }).observe(el); }"
NEWO = "const vis = new Set(); const els = ['free-tools', 'services', 'industries'].map((id) => document.getElementById(id)).filter(Boolean); if (els.length && 'IntersectionObserver' in window) { const io2 = new IntersectionObserver((es) => { es.forEach((x) => { if (x.isIntersecting) vis.add(x.target.id); else vis.delete(x.target.id); }); document.documentElement.classList.toggle('nx-svc-in', vis.size > 0); }); els.forEach((x) => io2.observe(x)); }"
if OLDO in s:
    s = s.replace(OLDO, NEWO, 1); open(p, 'w', encoding='utf-8').write(s); print('launcher ok')
else:
    assert NEWO in s
