# AI Receptionist service page: patches an unpacked source.zip (argv[1]) and the repo's generator sources (argv[2] = repo tools dir).
# Idempotent: every change checks whether it is already there.
import json, os, sys

SRC, TOOLS = sys.argv[1], sys.argv[2]
D = lambda *p: os.path.join(SRC, *p)
rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def once(s, old, new, what):
    assert s.count(old) == 1, f'{what}: expected 1 match, found {s.count(old)}'
    return s.replace(old, new, 1)

PAGE = 'Service-Receptionist.dc.html'
URL = 'https://ai.nexorastudios.me/services/ai-receptionist/'
TITLE = 'AI Phone Answering Service & AI Receptionist | Nexora'
DESC = ('AI phone answering service for small businesses: an AI receptionist that answers calls day and night, '
        'books appointments and transfers urgent calls.')

# ------------------------------------------------------------------ 1. service data
PHONE = 'M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z'
REC = {
  "crumb": "AI Receptionist",
  "eyebrow": "FEATURED · SERVICE 04 · AI RECEPTIONIST",
  "h1Pre": "AI ", "h1Shine": "Receptionist", "h1Post": " Service.",
  "sub1": "Answers Day and Night.", "sub2": "People When It Matters.",
  "intro": "Nexora Studios provides an AI phone answering service for small businesses: a voice receptionist trained on your hours, services and booking rules that answers calls day and night, books appointments, takes detailed messages and transfers urgent calls to your team.",
  "ticks": ["Trained on your own information", "Transfers urgent calls to a person", "Works with your existing number"],
  "visTitle": "INCOMING CALL · AFTER HOURS",
  "chips": [
    {"t": "Booked · Thursday 8:00 AM", "bg": "rgba(142,240,197,0.08)", "fg": "#8EF0C5"},
    {"t": "Urgent calls go to a person", "bg": "rgba(255,106,43,0.1)", "fg": "#FFB28F"},
    {"t": "Example only · not a client system", "bg": "rgba(255,255,255,0.05)", "fg": "#98A6A0"}],
  "chA": "Every missed call", "chB": "is a customer left waiting.",
  "chIntro": "Small teams can't always pick up. When the phone rings during a job, with a patient or after closing, the caller has to wait, leave a message or call someone else.",
  "challenges": [
    ["After-Hours Calls", "Calls in the evening, at weekends and on holidays go to voicemail, and not every caller leaves a message."],
    ["Calls During Jobs", "When you're on a job, with a patient or with a client, the phone rings out or interrupts the work in front of you."],
    ["Callbacks That Pile Up", "Every missed call becomes a callback, and by the time you call back the caller may have found someone else."],
    ["The Same Questions", "Hours, prices, service areas and \u201care you open Saturday?\u201d take up phone time every day."]],
  "capA": "What our AI receptionist", "capB": "service includes.",
  "capIntro": "A phone assistant set up around your business, your rules and the tools you already use.",
  "caps": [
    ["Call Answering, Day and Night", "Answers calls at any hour, including evenings, weekends and holidays, in a natural voice that uses your business name.", [PHONE]],
    ["Appointment Booking", "Offers open times and books into supported calendars or booking tools, then confirms the booking by text.", ["M5 4h14a2 2 0 0 1 2 2v14a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2z", "M16 2v4M8 2v4M3 10h18"]],
    ["Answers From Your Information", "Trained on your hours, services, service area and policies. When it doesn't know, it says so and takes a message instead of guessing.", ["M4 19.5A2.5 2.5 0 0 1 6.5 17H20", "M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"]],
    ["Messages and Lead Capture", "Takes the caller's name, number, address and reason for calling, and sends you a clear summary right after the call.", ["M22 12h-6l-2 3h-4l-2-3H2", "M5.45 5.11L2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"]],
    ["Urgent Call Transfer", "Spots urgent calls using rules you set and transfers them to your phone. If nobody picks up, it takes a message and flags it as urgent.", ["M15 3h6v6", "M10 14L21 3", "M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"]],
    ["Text Follow-Up and Call Logs", "Sends booking confirmations and follow-up texts, and logs every call in your CRM or a simple sheet. Jobber or Housecall Pro can be connected during setup; availability depends on your software plan.", ["M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"]]],
  "prA": "How we set up your AI receptionist,", "prB": "step by step.",
  "steps": [
    ["Map Your Calls", "We look at who calls you, when and why, and agree what the receptionist should handle and what should always reach a person."],
    ["Script and Train", "We write the greeting, questions and answers from your own information, plus the rules for bookings, messages and urgent calls."],
    ["Connect and Test", "We connect your number, calendar and tools, then test with realistic calls, including difficult and off-script ones."],
    ["Launch and Tune", "We go live, review call summaries with you and adjust answers and rules as real calls come in."]],
  "prNote": "Every Nexora project follows the same four phases.",
  "outA": "What changes when more calls", "outB": "get answered.",
  "outs": [
    ["Fewer Calls to Voicemail", "Calls outside hours and during busy moments get a response instead of a voicemail greeting."],
    ["Callbacks With Context", "When you do call back, you already know who called, what they need and how urgent it is."],
    ["Bookings Without Phone Tag", "Callers who are ready to book can choose a time during the call."],
    ["Time Back for Your Team", "Routine questions get answered without anyone stopping what they're doing."]],
  "whatQ": "What is an AI phone answering service?",
  "lead": "An AI phone answering service, also called an AI receptionist, is a voice assistant that answers your business phone in a natural voice using information you approve. It answers common questions, books appointments, takes detailed messages and transfers urgent calls to a person, at any hour.",
  "p2": "Unlike voicemail or a press-1 menu, callers simply say what they need and get an answer, a booking or a clear next step during the call. It works best with firm limits: it answers only from your information, says when it doesn't know, never gives medical, legal or financial advice, tells callers in a life-threatening emergency to hang up and call the local emergency number, and passes anything it can't handle to your team.",
  "p3": [["An AI receptionist works best as part of a wider system: "], ["AI chatbots", "Service-Chatbots.dc.html"], [" answer the same questions on your website, "], ["business process automation", "Service-Automation.dc.html"], [" sends each call summary to the right place, and the free "], ["AI Receptionist Blueprint Builder", "Builder.dc.html"], [" lets you plan your own setup in a few minutes."]],
  "faqH": "AI receptionist questions,",
  "faqs": [
    ["How much does an AI receptionist cost?", "Pricing has three parts: a one-time fee for implementation and setup; usage-based monthly running costs for the phone number, call minutes and AI usage, which depend on how many calls you get; and ongoing support and maintenance, based on the package we agree with you. We don't publish fixed prices because call volume, hours covered and the tools we connect differ for every business. You get a personalized quote after a free discovery call.", "Book a free discovery call", "Contact.dc.html"],
    ["Will callers know they're talking to AI?", "They can, and we recommend it. The greeting can say it's a virtual assistant, as it does in our demo calls, and callers can ask for a person at any time. Rules about call recording and AI disclosure vary by state, so check what applies to your business."],
    ["Can it transfer calls to a real person?", "Yes. You decide which calls are transferred, such as urgent jobs, existing customers or anyone who asks for a person, and which numbers they go to. If nobody answers the transfer, the receptionist takes a message, marks it urgent and sends it to you right away. In a life-threatening emergency, it tells callers to hang up and call the local emergency number, such as 911 in the US or 999 in the UK."],
    ["Can I keep my existing business number?", "Usually, yes. Most setups forward calls from your current number to the AI receptionist, either all the time or only when you're closed or don't pick up. How forwarding works depends on your phone carrier, and we check it with you during setup."],
    ["Which tools can it connect to?", "Common choices are Google Calendar or Outlook for bookings, text messages for confirmations, and a CRM or spreadsheet for call logs. Jobber or Housecall Pro can be connected during setup; availability depends on your software plan. We confirm what's possible with your tools before you commit to anything."],
    ["Which businesses is an AI receptionist best for?", "Businesses that miss calls because they're busy with customers or closed, such as plumbers, HVAC and electrical contractors, dental offices, salons, law firms and other local services. If you rarely miss a call, it may not be worth it, and we'll tell you so."],
    ["Can I hear it before I decide?", "Yes. Listen to the four demo calls on this page, or call the number at the top of this site: it's answered by the AI receptionist we set up for Nexora Studios itself.", "Hear the demo calls with transcripts", "Receptionist.dc.html"]],
  "related": [
    {"key": "chatbots", "cat": "CUSTOMER SUPPORT", "name": "AI Chatbots & Support", "href": "Service-Chatbots.dc.html", "d": "Answer, qualify and book on your website and messaging channels, around the clock.", "aria": "Explore AI chatbots for business"},
    {"key": "automation", "cat": "OPERATIONS", "name": "AI Business Automation", "href": "Service-Automation.dc.html", "d": "Automate repetitive tasks, connect your tools and build workflows that cut manual work.", "aria": "Explore business process automation"},
    {"key": "custom", "cat": "CUSTOM DEVELOPMENT", "name": "Custom AI Integrations", "href": "Service-Custom.dc.html", "d": "Connect AI to your own systems, data and processes through APIs and webhooks.", "aria": "Explore AI integration services"}],
  "howHref": "#rc-hear",
  "cta2": "Build Your Free AI Receptionist Blueprint", "cta2Href": "Builder.dc.html",
  "ctaEyebrow": "ANSWER MORE CALLS",
  "ctaA": "Ready to stop losing calls ", "ctaShine": "to voicemail?",
  "ctaText": "Tell us how calls come in today and what happens when you can't pick up. We'll tell you honestly whether an AI receptionist is worth it for your business, and what it would take to set one up."
}
REL_CARD = {"key": "receptionist", "cat": "VOICE", "name": "AI Receptionist", "href": PAGE,
            "d": "Answer business calls day and night, book appointments and pass urgent calls to a person.",
            "aria": "Explore the AI receptionist service"}

sp = D('design/ServiceDetail.dc.html')
sd = rd(sp)
if '"receptionist": {' not in sd:
    sd = once(sd, '"chatbots","marketing"', '"chatbots","receptionist","marketing"', 'props enum')
    block = '\n "receptionist": ' + json.dumps(REC, indent=1, ensure_ascii=False).replace('\n', '\n ') + ','
    sd = once(sd, '\n "marketing": {', block + '\n "marketing": {', 'service data')
    # AI Chatbots page: the related card for AI Marketing becomes AI Receptionist; one closing link in "In short"
    i = sd.index(' "chatbots": {'); j = sd.index('"related": [', i); k = sd.index('\n  ],', j)
    rel = sd[j:k]
    a = rel.index('    "key": "marketing"'); a = rel.rfind('{', 0, a); b = rel.index('}', a) + 1
    card = json.dumps(REL_CARD, indent=1, ensure_ascii=False).replace('\n', '\n   ')
    sd = sd[:j] + rel[:a] + card + rel[b:] + sd[k:]
    j = sd.index('"p3": [', sd.index(' "chatbots": {')); k = sd.index('\n  ],\n  "faqH"', j)
    sd = sd[:k] + ',\n   [\n    " Prefer customers to call? See our "\n   ],\n   [\n    "AI receptionist service",\n    "%s"\n   ],\n   [\n    "."\n   ]' % PAGE + sd[k:]

# ------------------------------------------------------------------ 2. hero visual (inside the framed card)
MONO = "font-family: 'JetBrains Mono', monospace"
def line(who, text, ai, delay):
    if ai:
        return (f'<li class="nx-step" style="align-self: flex-start; max-width: 86%; padding: 10px 13px; border-radius: 14px 14px 14px 4px; border: 1px solid rgba(142,240,197,0.2); background: #0A1411; font-size: 13px; line-height: 1.5; color: #D7E2DD; animation-delay: {delay}s">'
                f'<span style="display: block; {MONO}; font-size: 10px; letter-spacing: 0.12em; color: #8EF0C5; margin-bottom: 3px">{who}</span>{text}</li>')
    return (f'<li class="nx-step" style="align-self: flex-end; max-width: 80%; padding: 10px 13px; border-radius: 14px 14px 4px 14px; background: #1B2A25; font-size: 13px; line-height: 1.5; color: #F4F7F5; animation-delay: {delay}s">'
            f'<span style="display: block; {MONO}; font-size: 10px; letter-spacing: 0.12em; color: #98A6A0; margin-bottom: 3px; text-align: right">{who}</span>{text}</li>')
bars = ''.join(f'<span style="width: 3px; height: {h}%; border-radius: 2px; background: {"#8EF0C5" if n % 3 else "#FF8A5C"}; opacity: .8"></span>'
               for n, h in enumerate([30, 55, 80, 45, 95, 60, 35, 70, 50, 85, 40, 65, 30, 75, 55, 90, 45, 60, 35, 50]))
HERO = f'''<sc-if value="{{{{is.receptionist}}}}" hint-placeholder-val="{{{{false}}}}">
<div style="padding: 16px">
<div style="margin: 0 0 12px; display: flex; align-items: center; gap: 12px; padding: 10px 12px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.06); background: #070C0B">
<span aria-hidden="true" style="flex-shrink: 0; width: 34px; height: 34px; border-radius: 50%; display: grid; place-items: center; background: rgba(142,240,197,0.1); color: #8EF0C5"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="{PHONE}"/></svg></span>
<span style="flex: 1; min-width: 0"><span style="display: block; font-size: 13px; font-weight: 600; color: #E6EDEA">Home services company</span><span style="display: block; {MONO}; font-size: 10.5px; color: #7D8B85">9:47 PM · office closed · 0:58</span></span>
<span aria-hidden="true" style="display: flex; align-items: center; gap: 2px; height: 22px">{bars}</span>
</div>
<ol aria-label="Example after-hours call: the AI receptionist answers, books a visit and offers to transfer urgent calls" style="list-style: none; margin: 0; padding: 14px; display: flex; flex-direction: column; gap: 8px; border-radius: 14px; border: 1px solid rgba(255,255,255,0.06); background: #070C0B">
{line("AI RECEPTIONIST", "Thanks for calling. I'm the virtual assistant. How can I help tonight?", True, 0)}
{line("CALLER", "My water heater's leaking. Can someone come out?", False, 0.6)}
{line("AI RECEPTIONIST", "I can book the first visit tomorrow at 8:00 AM. If water is spreading fast, I can put you through to the on-call technician now.", True, 1.2)}
{line("CALLER", "Tomorrow at 8 works.", False, 1.8)}
</ol>
<ul aria-label="What happened after the call" style="list-style: none; margin: 10px 0 0; padding: 0; display: flex; flex-wrap: wrap; gap: 6px; font-size: 11.5px">
<li style="padding: 5px 10px; border-radius: 8px; border: 1px solid rgba(142,240,197,0.2); color: #8EF0C5">✓ Visit booked</li>
<li style="padding: 5px 10px; border-radius: 8px; border: 1px solid rgba(142,240,197,0.2); color: #8EF0C5">✓ Text confirmation sent</li>
<li style="padding: 5px 10px; border-radius: 8px; border: 1px solid rgba(255,138,92,0.3); color: #FFB28F">↗ Summary sent to owner</li>
</ul>
</div>
</sc-if>
'''
if '{{is.receptionist}}' not in sd:
    sd = once(sd, '<sc-if value="{{is.marketing}}" hint-placeholder-val="{{false}}">\n<div style="padding: 16px">', HERO + '<sc-if value="{{is.marketing}}" hint-placeholder-val="{{false}}">\n<div style="padding: 16px">', 'hero visual')

# ------------------------------------------------------------------ 3. "Hear it" section + "How pricing works" section
CALLS = [("plumber", "Plumber", "After hours, 9:47 PM", "A burst pipe: it shares the plumber's approved shut-off-valve tip, offers the emergency technician and books the first visit.", 54),
         ("dental", "Dental office", "Saturday, office closed", "A sore tooth: it asks the clinic's screening questions, gives no clinical advice and books a new-patient visit.", 53),
         ("law", "Law firm", "Lunch hour, new enquiry", "A car accident enquiry: it says it can't give legal advice, asks the intake questions and books a consultation.", 49),
         ("salon", "Salon", "Busy afternoon", "A booking request while the stylists are with clients: it finds a time and confirms it.", 44)]
cards = ''.join(f'''<li><article class="nx-c2" style="height: 100%; box-sizing: border-box; display: flex; flex-direction: column; gap: 10px; padding: 22px; border-radius: 18px; border: 1px solid rgba(255,255,255,0.07); background-color: #0A100E">
<p style="margin: 0; display: flex; justify-content: space-between; gap: 10px; {MONO}; font-size: 10.5px; letter-spacing: 0.12em; color: #8EF0C5"><span>{w.upper()}</span><span style="color: #7D8B85">0:{s}</span></p>
<h3 id="rc-call-{k}" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: 20px; font-weight: 700; letter-spacing: -0.015em">{t}</h3>
<p style="margin: 0; font-size: 14px; line-height: 1.6; color: #A3B1AA">{d}</p>
<audio controls preload="none" aria-labelledby="rc-call-{k}" style="margin-top: auto; width: 100%; height: 40px; color-scheme: dark"><source src="/assets/receptionist/call-{k}.mp3" type="audio/mpeg"></audio>
</article></li>''' for k, t, w, d, s in CALLS)
HEAR = f'''<sc-if value="{{{{is.receptionist}}}}" hint-placeholder-val="{{{{false}}}}">
<section id="rc-hear" aria-labelledby="rc-hear-h" style="scroll-margin-top: 80px; padding: 120px 32px; border-top: 1px solid rgba(255,255,255,0.05); background: radial-gradient(ellipse 60% 70% at 78% 40%, rgba(142,240,197,0.06), rgba(142,240,197,0) 70%)">
<div style="max-width: 1320px; margin: 0 auto">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #FF9A6B">HEAR IT FIRST</p>
<div style="display: flex; flex-wrap: wrap; justify-content: space-between; align-items: flex-end; gap: 20px 64px">
<h2 id="rc-hear-h" style="flex: 1 1 600px; margin: 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(38px, 4.6vw, 64px); line-height: 1.02; letter-spacing: -0.045em">Listen before you decide. <span style="font-weight: 300; color: #8E9B95">Four demo calls.</span></h2>
<p style="flex: 1 1 360px; max-width: 460px; margin: 0; font-size: 16px; color: #A3B1AA">Listen to an AI receptionist handle four different kinds of call, from an after-hours emergency to a busy salon.</p>
</div>
<ul style="list-style: none; margin: 52px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 14px">
{cards}
</ul>
<p style="margin: 18px 0 0; max-width: 900px; font-size: 13px; line-height: 1.6; color: #8E9B95">These are demo calls. The businesses, callers and names are fictional, and every voice is generated by AI. A real setup uses your own hours, services, prices and calendar. <a href="Receptionist.dc.html" class="nx-link" style="color: #8EF0C5">Read the transcripts and see what happens behind each call</a>.</p>
<div style="margin-top: 40px; display: flex; flex-wrap: wrap; gap: 24px 48px; align-items: center; padding: 28px 30px; border-radius: 22px; border: 1px solid rgba(142,240,197,0.2); background: linear-gradient(90deg, rgba(20,82,58,0.22), #0A100E 70%)">
<div style="flex: 1 1 420px; min-width: 0">
<p style="margin: 0 0 8px; {MONO}; font-size: 11px; letter-spacing: 0.16em; color: #8EF0C5">OUR OWN LINE</p>
<p style="margin: 0; font-size: 16.5px; line-height: 1.6; color: #D7E2DD">The phone number at the top of this site is answered by the AI receptionist we set up for Nexora Studios itself. It's our in-house setup, not a client system, so you'll hear how it handles a real call to us.</p>
</div>
<div style="flex: 1 1 300px; min-width: 0">
<p style="margin: 0 0 10px; {MONO}; font-size: 11px; letter-spacing: 0.16em; color: #7D8B85">PLAN YOURS WITH OUR FREE TOOLS</p>
<ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 4px; font-size: 15px">
<li><a href="Builder.dc.html" class="nx-link" style="display: inline-flex; align-items: center; min-height: 32px; color: #8EF0C5">AI Receptionist Blueprint Builder ›</a></li>
<li><a href="DaySim.dc.html" class="nx-link" style="display: inline-flex; align-items: center; min-height: 32px; color: #8EF0C5">A Day With vs Without AI ›</a></li>
<li><a href="MissedCalls.dc.html" class="nx-link" style="display: inline-flex; align-items: center; min-height: 32px; color: #8EF0C5">Missed-Call Cost Calculator ›</a></li>
<li><a href="Roi.dc.html" class="nx-link" style="display: inline-flex; align-items: center; min-height: 32px; color: #8EF0C5">AI ROI Calculator ›</a></li>
</ul>
</div>
</div>
</div>
</section>
</sc-if>

'''
PRICE_ITEMS = [("ONE-TIME", "Implementation and setup", "Mapping your calls, writing and training the receptionist, connecting your number, calendar and tools, and testing it with realistic calls."),
               ("MONTHLY", "Usage-based running costs", "The phone number, call minutes and AI usage. These depend on how many calls you get, and we explain them in your quote."),
               ("ONGOING", "Support and maintenance", "Monitoring, updates to answers and rules, and help when your business changes, based on the support package we agree with you.")]
pcards = ''.join(f'''<li><article class="nx-c2" style="height: 100%; box-sizing: border-box; padding: 26px 24px 28px; border-radius: 18px; border: 1px solid rgba(255,255,255,0.07); background-color: #0A100E">
<p style="margin: 0; {MONO}; font-size: 10.5px; letter-spacing: 0.14em; color: {"#FFB28F" if n == 2 else "#8EF0C5"}">{n + 1:02d} · {e}</p>
<h3 style="margin: 16px 0 8px; font-family: 'Inter Tight', sans-serif; font-size: 20px; font-weight: 700; letter-spacing: -0.015em">{t}</h3>
<p style="margin: 0; font-size: 14.5px; line-height: 1.6; color: #A3B1AA">{d}</p>
</article></li>''' for n, (e, t, d) in enumerate(PRICE_ITEMS))
PRICE = f'''<sc-if value="{{{{is.receptionist}}}}" hint-placeholder-val="{{{{false}}}}">
<section aria-labelledby="rc-price-h" style="padding: 0 32px 120px">
<div style="max-width: 1320px; margin: 0 auto">
<p style="margin: 0 0 22px; {MONO}; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">HOW PRICING WORKS</p>
<h2 id="rc-price-h" style="max-width: 900px; margin: 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(34px, 3.8vw, 54px); line-height: 1.04; letter-spacing: -0.045em">Three parts. <span style="font-weight: 300; color: #8E9B95">Quoted for your business.</span></h2>
<ul style="list-style: none; margin: 44px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 14px">
{pcards}
</ul>
<div style="margin-top: 22px; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 16px 32px">
<p style="flex: 1 1 520px; margin: 0; font-size: 15px; line-height: 1.6; color: #B7C3BD">You get a personalized quote after a free discovery call. We don't publish fixed prices because call volume, hours covered and the tools we connect differ for every business. For a rough picture first, try the <a href="MissedCalls.dc.html" class="nx-link" style="color: #8EF0C5">missed-call cost calculator</a> or the <a href="Roi.dc.html" class="nx-link" style="color: #8EF0C5">AI ROI calculator</a>.</p>
<a href="Contact.dc.html" class="nx-btn" style="flex: 0 0 auto; display: inline-flex; align-items: center; min-height: 50px; padding: 0 24px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 15px">Book a call for your quote</a>
</div>
</div>
</section>
</sc-if>

'''
if 'rc-hear-h' not in sd:
    sd = once(sd, '<!-- 3b · PORTFOLIO (right after the pain points', HEAR + '<!-- 3b · PORTFOLIO (right after the pain points', 'hear section')
    sd = once(sd, '<!-- 6 · IN SHORT -->', PRICE + '<!-- 6 · IN SHORT -->', 'pricing section')
wr(sp, sd)

# ------------------------------------------------------------------ 4. page file, SEO head, pages.json
wp = D('design', PAGE)
if not os.path.exists(wp):
    w = rd(D('design/Service-Chatbots.dc.html'))
    w = once(w, '<title>AI Chatbots for Business: Support &amp; Lead Capture | Nexora</title>', '<title>' + TITLE.replace('&', '&amp;') + '</title>', 'wrapper title')
    w = once(w, 'content="Custom AI chatbots that answer customers 24/7, qualify leads and book appointments, trained on your business and handed to a human when needed."', 'content="' + DESC + '"', 'wrapper desc')
    w = once(w, 'services/ai-chatbots/', 'services/ai-receptionist/', 'wrapper canonical')
    w = once(w, 'service="chatbots" hint-size="100%,8200px"', 'service="receptionist" hint-size="100%,9400px"', 'wrapper import')
    w = w.replace('"height":8200', '"height":9400')
    wr(wp, w)

hp = D('seo/seo/head/services__ai-receptionist.html')
if not os.path.exists(hp):
    h = rd(D('seo/seo/head/services__ai-chatbots.html'))
    ot, od = 'AI Chatbots for Business: Support & Lead Capture | Nexora', 'Custom AI chatbots that answer customers 24/7, qualify leads and book appointments, trained on your business and handed to a human when needed.'
    h = h.replace(ot.replace('&', '&amp;'), TITLE.replace('&', '&amp;')).replace(ot, TITLE).replace(od, DESC)
    h = h.replace('services/ai-chatbots/', 'services/ai-receptionist/').replace('og/service-ai-chatbots.jpg', 'og/service-ai-receptionist.jpg')
    i = h.index('<script type="application/ld+json">') + len('<script type="application/ld+json">'); j = h.index('</script>', i)
    g = json.loads(h[i:j])
    for x in g['@graph']:
        if x['@type'] == 'Service':
            x['name'] = 'AI Receptionist'; x['serviceType'] = 'AI phone answering service'
            x['alternateName'] = ['AI phone answering service', 'AI receptionist service']
        if x['@type'] == 'BreadcrumbList':
            x['itemListElement'][-1]['name'] = 'AI Receptionist'
    assert 'chatbot' not in json.dumps(g).lower(), 'leftover chatbot text in schema: ' + json.dumps(g)
    h = h[:i] + '\n' + json.dumps(g, indent=2, ensure_ascii=False) + '\n' + h[j:]
    assert 'chatbots' not in h.lower().replace('<!--', ''), 'leftover chatbots text in head'
    wr(hp, h)

pj = D('seo/seo/pages.json')
P = json.loads(rd(pj))
if not any(p['path'] == '/services/ai-receptionist/' for p in P['pages']):
    base = next(p for p in P['pages'] if p['path'] == '/services/ai-chatbots/')
    e = dict(base, url=URL, path='/services/ai-receptionist/', output_file='services/ai-receptionist/index.html', design_file=PAGE,
             title=TITLE, description=DESC, breadcrumb='AI Receptionist', title_length=len(TITLE), description_length=len(DESC))
    if 'head_file' in base: e['head_file'] = 'services__ai-receptionist.html'
    i = P['pages'].index(base); P['pages'].insert(i + 1, e)
    wr(pj, json.dumps(P, indent=1, ensure_ascii=False) + '\n')

# ------------------------------------------------------------------ 5. navigation: header dropdown, mobile menu, footer, Services page, homepage
hp = D('design/Header.dc.html'); h = rd(hp)
if PAGE not in h:
    a = "      ['AI Chatbots & Support', 'Answer, qualify and book around the clock.', 'Service-Chatbots.dc.html', ['M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z', 'M9 12h.01M12 12h.01M15 12h.01']],\n"
    h = once(h, a, a + f"      ['AI Receptionist', 'Answer business calls, day and night.', '{PAGE}', ['{PHONE}']],\n", 'header svc')
    b = "      ['AI Chatbots & Support', 'Intelligent customer support assistants', 'Service-Chatbots.dc.html'],\n"
    h = once(h, b, b + f"      ['AI Receptionist', 'AI phone answering for your business', '{PAGE}'],\n", 'header mobile svc')
    h = once(h, "span: i === 0 ? 'span 2' : 'auto'", "span: i === 0 || (i === svc.length - 1 && (svc.length - 1) % 2 === 1) ? 'span 2' : 'auto'", 'header last item span')
    wr(hp, h)

fp = D('design/Footer.dc.html'); f = rd(fp)
if PAGE not in f:
    a = '<li><a href="Service-Chatbots.dc.html" class="nx-foot" style="color: #B7C3BD">AI Chatbots &amp; Support</a></li>'
    f = once(f, a, a + f'<li><a href="{PAGE}" class="nx-foot" style="color: #B7C3BD">AI Receptionist</a></li>', 'footer')
    wr(fp, f)

sv = D('design/Services.dc.html'); s = rd(sv)
if PAGE not in s:
    a = s.index('<h3 style="margin: 0; font-family: \'Inter Tight\', sans-serif; font-size: clamp(24px, 2.4vw, 32px); font-weight: 700; line-height: 1.1; letter-spacing: -0.03em">AI Chatbots &amp; Support</h3>')
    st = s.rfind('<li><article class="nx-c2 nx-svcrow"', 0, a); en = s.index('</article></li>', a) + len('</article></li>')
    row = s[st:en]
    pill = '<li style="padding: 6px 12px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.1); background: rgba(255,255,255,0.02); font-size: 12.5px; color: #C8D3CE; white-space: nowrap">%s</li>'
    u0 = row.index('<ul aria-label="Capabilities"'); u1 = row.index('>', u0) + 1; u2 = row.index('</ul>', u1)
    new = row[:u1] + ''.join(pill % t for t in ['24/7 Call Answering', 'Appointment Booking', 'Urgent Call Transfer', 'Messages &amp; Call Summaries', 'Text Follow-Up']) + row[u2:]
    new = once(new, '>03</p>', '>✦</p>', 'svc number')
    new = once(new, 'AI Chatbots &amp; Support</h3>', 'AI Receptionist <span style="margin-left: 8px; vertical-align: middle; padding: 3px 9px; border-radius: 999px; background: #8EF0C5; color: #06090A; font-family: \'JetBrains Mono\', monospace; font-size: 11px; font-weight: 500; letter-spacing: 0.1em">VOICE</span></h3>', 'svc h3')
    p0 = new.index('<p style="margin: 12px 0 0; max-width: 520px'); p1 = new.index('>', p0) + 1; p2 = new.index('</p>', p1)
    new = new[:p1] + 'A voice assistant that answers your business phone day and night, books appointments, takes detailed messages and transfers urgent calls to your team.' + new[p2:]
    new = once(new, 'href="Service-Chatbots.dc.html" class="nx-more" aria-label="Explore AI chatbots for business"', f'href="{PAGE}" class="nx-more" aria-label="Explore the AI receptionist service"', 'svc link')
    s = s[:en] + '\n' + new + s[en:]
    wr(sv, s)

mp = D('design/Main.dc.html'); m = rd(mp)
if PAGE not in m:
    a = m.index('<h3 style="margin: 22px 0 0; font-family: \'Inter Tight\', sans-serif; font-size: 22px; font-weight: 700; letter-spacing: -0.02em">AI Chatbots &amp; Customer Support</h3>')
    st = m.rfind('<article class="nx-c2"', 0, a); en = m.index('</article>', a) + len('</article>')
    card = m[st:en]
    card = once(card, '<path d="M21 12a8 8 0 0 1-11.6 7.1L4 20l1-4.6A8 8 0 1 1 21 12z"/>', f'<path d="{PHONE}"/>', 'home icon')
    card = once(card, '>02</span>', '>NEW</span>', 'home number')
    card = once(card, 'AI Chatbots &amp; Customer Support</h3>', 'AI Receptionist</h3>', 'home h3')
    card = once(card, 'Assistants trained on your services that answer questions, qualify leads and book appointments — day and night.', 'Answers your business phone day and night, books appointments, takes messages and puts urgent calls through to you.', 'home text')
    card = once(card, '<span style="align-self: flex-end; padding: 6px 10px; border-radius: 10px 10px 2px 10px; background: rgba(255,255,255,0.07); color: #D7E2DD">Any slots this Friday?</span><span style="align-self: flex-start; padding: 6px 10px; border-radius: 10px 10px 10px 2px; background: rgba(142,240,197,0.12); color: #D9FFEE">Yes — 10:00 or 2:30. Shall I book one?</span>',
                '<span style="align-self: flex-start; padding: 6px 10px; border-radius: 10px 10px 10px 2px; background: rgba(142,240,197,0.12); color: #D9FFEE">☎ 9:47 PM · Thanks for calling, how can I help?</span><span style="align-self: flex-end; padding: 6px 10px; border-radius: 10px 10px 2px 10px; background: rgba(255,255,255,0.07); color: #D7E2DD">✓ Visit booked · summary sent</span>', 'home bubbles')
    card = once(card, '<a href="Service-Chatbots.dc.html" style="margin-top: auto', f'<a href="{PAGE}" style="margin-top: auto', 'home link')
    card = once(card, 'Build my AI assistant <span', 'Answer more calls <span', 'home cta')
    m = m[:en] + '\n\n' + card + m[en:]
    # seven cards now: the dashed "Not sure where to start?" card becomes a full-width banner row
    m = once(m, '<article class="nx-c2" style="display: flex; flex-direction: column; justify-content: space-between; padding: 28px; border-radius: 20px; border: 1px dashed rgba(142,240,197,0.3)',
             '<article class="nx-c2" style="grid-column: 1 / -1; display: flex; flex-wrap: wrap; align-items: center; gap: 16px 40px; justify-content: space-between; padding: 28px; border-radius: 20px; border: 1px dashed rgba(142,240,197,0.3)', 'home banner card')
    wr(mp, m)

# ------------------------------------------------------------------ 6. links that already promise "our AI receptionist service" now go to it
REPOINT = [
    ('how an AI receptionist works for a small business</a> or see our <a href="Service-Chatbots.dc.html" class="nx-link" style="color: #8EF0C5">AI chatbots and receptionist service<',
     f'how an AI receptionist works for a small business</a> or see our <a href="{PAGE}" class="nx-link" style="color: #8EF0C5">AI receptionist service<'),
    ('"See our AI receptionist service", "Service-Chatbots.dc.html"', f'"See our AI receptionist service", "{PAGE}"'),
    ('font-size: 16px">Book Your AI Discovery Call</a><a href="Service-Chatbots.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 54px; padding: 0 24px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 500; font-size: 15px">See AI Chatbots &amp; Support</a>',
     f'font-size: 16px">Book Your AI Discovery Call</a><a href="{PAGE}" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 54px; padding: 0 24px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 500; font-size: 15px">See the AI Receptionist Service</a>'),
    ('passes urgent calls to a person.</span><a href="Service-Chatbots.dc.html" class="nx-link">AI chatbots and customer support ›<',
     f'passes urgent calls to a person.</span><a href="{PAGE}" class="nx-link">AI receptionist service ›<'),
    ('Bring your blueprint to a free 30-minute call. We will tell you honestly whether an AI receptionist is worth it for your business, and what it would take.</p>',
     f'Bring your blueprint to a free 30-minute call. We will tell you honestly whether an AI receptionist is worth it for your business, and what it would take. <a href="{PAGE}" class="nx-link" style="color: #8EF0C5">See how our AI receptionist service works</a>.</p>'),
]
targets = [D('design', f) for f in os.listdir(D('design')) if f.endswith('.html')] + \
          [os.path.join(TOOLS, f) for f in ('gen_tools.py', 'day_part.py', 'builder_part.py')]
hits = {}
for p in targets:
    if not os.path.exists(p): continue
    t = rd(p); t0 = t
    for n, (old, new) in enumerate(REPOINT):
        if old in t:
            hits[n] = hits.get(n, 0) + t.count(old); t = t.replace(old, new)
    if t != t0: wr(p, t)
print('repointed:', hits)

import shutil
og = D('static/og/service-ai-receptionist.jpg')
if not os.path.exists(og): shutil.copy('/home/claude/tools-build/service-ai-receptionist.jpg', og)
exec(open('/home/claude/tools-build/rec_extra.py').read(), globals())
# ------------------------------------------------------------------ 7. llms.txt
lp = D('static/llms.txt'); l = rd(lp)
if 'ai-receptionist/' not in l.replace('ai-receptionist-demo/', '').replace('ai-receptionist-builder/', ''):
    i = l.index('services/ai-chatbots/'); j = l.index('\n', i) + 1
    l = l[:j] + f'- [AI receptionist / AI phone answering service]({URL}): An AI receptionist for small businesses that answers calls day and night, books appointments, takes messages and transfers urgent calls to a person. Pricing: one-time implementation and setup, usage-based monthly running costs, and ongoing support based on an agreed package, quoted after a free discovery call.\n' + l[j:]
    wr(lp, l)
print('ok')
