# ---------------------------------------------------------------- AI receptionist builder page
# Inserted into gen_tools.py before PAGES. Rules-based: no AI calls, nothing leaves the browser.
BD_IND = [
    {"k": "home", "label": "Home services", "short": "Home services", "noun": "service visit",
     "faq": "hours, service area, rough price ranges and what you do and don't fix",
     "qs": ["What's going on, and how long has it been happening?", "Is there water, a gas smell, sparking or no heat right now?", "What's the address where the work is needed?", "When would you like a technician to come out?"],
     "urgent": "water leaking, a gas smell, sparking or burning smells, or no heat or cooling in extreme weather",
     "connects": "Google Calendar, text and email alerts, and Google Sheets. Scheduling software such as Jobber or Housecall Pro can be connected during setup; availability depends on your software plan."},
    {"k": "dental", "label": "Dental or medical practice", "short": "Dental or medical", "noun": "appointment",
     "faq": "hours, location, parking, new-patient steps and which insurance you accept",
     "qs": ["Have you visited us before?", "Is this for a checkup, a problem, or something else?", "Do you have insurance you'd like us to check?", "Which days and times suit you?"],
     "urgent": "severe pain, swelling, bleeding that won't stop or a knocked-out tooth",
     "connects": "Google Calendar, text and email alerts, and Google Sheets. Practice-management systems differ in what they allow, so we check yours before promising a direct connection."},
    {"k": "law", "label": "Law firm", "short": "Law firm", "noun": "consultation",
     "faq": "office hours, practice areas, consultation fees and what to bring",
     "qs": ["What kind of legal matter is this about?", "Is there a court date or deadline coming up?", "Have you already spoken with another attorney about it?", "What's the best number and time to reach you?"],
     "urgent": "a court date or filing deadline in the next 48 hours, an arrest, or an existing client asking for their attorney",
     "connects": "Google Calendar, text and email alerts, and Google Sheets. Intake and case-management software can be connected if it allows outside connections; we check yours during setup."},
    {"k": "salon", "label": "Salon, spa or wellness", "short": "Salon or spa", "noun": "appointment",
     "faq": "opening hours, services, prices, parking and your cancellation policy",
     "qs": ["Which service would you like to book?", "Do you have a stylist or therapist you prefer?", "Is this your first visit with us?", "Which day and time work for you?"],
     "urgent": "a complaint, a reaction after a treatment, or a regular client cancelling today",
     "connects": "Google Calendar, text and email alerts, and Google Sheets. Booking software can be connected if it allows outside connections; we check yours during setup."},
    {"k": "property", "label": "Property management", "short": "Property management", "noun": "maintenance visit",
     "faq": "office hours, how to pay rent, vacancies and how maintenance requests work",
     "qs": ["Which property and unit are you calling about?", "Are you a tenant, an owner, or looking to rent?", "What's the problem, and is anyone at risk right now?", "When can someone get into the unit?"],
     "urgent": "flooding, no heat in winter, a gas smell, a lockout, or anything that puts a tenant at risk",
     "connects": "Google Calendar, text and email alerts, and Google Sheets. Property-management software can be connected if it allows outside connections; we check yours during setup."},
    {"k": "other", "label": "Other local business", "short": "Local business", "noun": "appointment",
     "faq": "hours, location, services and prices",
     "qs": ["What can we help you with today?", "Have you used us before?", "What's the best number to reach you?", "When would be a good time for us to follow up?"],
     "urgent": "a caller who says it's urgent or asks for the owner by name",
     "connects": "Google Calendar, text and email alerts, and Google Sheets. Other software can be connected if it allows outside connections; we check yours during setup."},
]
BD_WHEN = [
    {"k": "after", "label": "After hours", "desc": "Evenings, weekends, holidays", "short": "After hours",
     "flow": "whenever you're closed: evenings, weekends and holidays."},
    {"k": "busy", "label": "When we're busy", "desc": "Calls your team can't get to", "short": "Overflow",
     "flow": "when nobody answers within a few rings, so busy moments don't cost you callers."},
    {"k": "every", "label": "Every call", "desc": "AI answers first, then routes", "short": "Every call",
     "flow": "on every call first, then handles it or sends it to the right person."},
]
BD_TASKS = [
    {"k": "faq", "label": "Answers common questions"},
    {"k": "book", "label": "Books appointments"},
    {"k": "qualify", "label": "Qualifies new leads"},
    {"k": "msg", "label": "Takes detailed messages"},
    {"k": "urgent", "label": "Transfers urgent calls"},
    {"k": "text", "label": "Texts back missed callers"},
]
BD_VOICES = [
    {"k": "fola", "name": "Fola", "desc": "Clear and friendly"},
    {"k": "cleo", "name": "Cleo", "desc": "Warm and engaging"},
    {"k": "leda", "name": "Leda", "desc": "Youthful and bright"},
    {"k": "arlo", "name": "Arlo", "desc": "Confident and deep"},
    {"k": "finn", "name": "Finn", "desc": "Warm and approachable"},
    {"k": "orus", "name": "Orus", "desc": "Firm and steady"},
]
BD_TONES = [
    {"k": "warm", "label": "Warm", "hi": "Hi, thanks for calling {n}. You've reached our virtual assistant.", "ask": "What can I do for you?"},
    {"k": "pro", "label": "Professional", "hi": "Thank you for calling {n}. This is the virtual assistant.", "ask": "How may I help you?"},
    {"k": "upbeat", "label": "Upbeat", "hi": "Hey there, thanks for calling {n}! I'm the virtual assistant.", "ask": "What can I help you with today?"},
]

BD_FAQS = [
    ["Is this the setup I would actually get?", "It is a starting blueprint. A real setup is written with you: your services, prices, hours and the rules for what it may and may not say. Nothing goes live until you have heard it handle test calls and approved the wording.", "", ""],
    ["Do I need a new phone number?", "Usually not. Most setups forward calls from your existing number, either all the time or only when your team doesn't answer. How that works depends on your phone provider, which we check first.", "", ""],
    ["Will it give callers wrong answers?", "It answers only from information you approve. Anything outside that becomes a message for your team, and you choose the topics it must always hand to a person, such as complaints or anything legal or medical.", "", ""],
    ["Which software can it connect to?", "Google Calendar, email and text alerts, and Google Sheets work for almost every business. Scheduling, practice and case-management software can often be connected too, but it depends on the software and the plan you are on, so we check yours before promising a connection.", "", ""],
    ["Will callers know it's AI?", "Yes. It introduces itself as a virtual assistant. Callers who want a person can leave a message or be transferred, following the rules you set.", "", ""],
    ["What does it cost?", "It depends on your call volume and what it needs to connect to. On a free call we look at how your calls come in today and give you a scoped price before you decide anything.", "Book a free call", "Contact.dc.html"],
]

BD_CSS = """
.bd-step{border:0;margin:0;padding:0;min-width:0}
.bd-step + .bd-step{margin-top:30px;padding-top:26px;border-top:1px solid rgba(255,255,255,0.07)}
.bd-leg{float:left;width:100%;margin-bottom:2px;display:flex;align-items:center;gap:12px;padding:0;font-family:'Inter Tight',sans-serif;font-size:19px;font-weight:700;letter-spacing:-0.01em;color:#F4F7F5}
.bd-leg i{font-style:normal;flex-shrink:0;width:28px;height:28px;border-radius:50%;background:#8EF0C5;color:#06090A;display:grid;place-items:center;font-size:14px}
.bd-leg + *{clear:both}
.bd-chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:16px}
.bd-step > .bd-muted:first-of-type{clear:both}
.bd-chip{display:inline-flex;align-items:center;gap:8px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid rgba(255,255,255,0.14);background:transparent;color:#C8D3CE;font:inherit;font-size:14.5px;font-weight:500;cursor:pointer;text-align:left}
.bd-chip[aria-pressed="true"]{border-color:rgba(142,240,197,0.6);background:rgba(142,240,197,0.1);color:#F4F7F5}
.bd-opts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:16px}
.bd-opt{display:flex;flex-direction:column;align-items:flex-start;gap:4px;min-height:76px;padding:14px 16px;border-radius:16px;border:1px solid rgba(255,255,255,0.12);background:#06090A;color:#F4F7F5;font:inherit;font-size:15px;font-weight:600;text-align:left;cursor:pointer}
.bd-opt small{font-size:12.5px;font-weight:400;line-height:1.4;color:#8E9B95}
.bd-opt[aria-pressed="true"]{border-color:rgba(142,240,197,0.6);background:rgba(142,240,197,0.08)}
.bd-chip:focus-visible,.bd-opt:focus-visible{outline:2px solid #8EF0C5;outline-offset:2px}
.bd-name{display:block;margin-top:18px;font-size:14.5px;font-weight:600;color:#E6EDEA}
.bd-name small{float:right;font-weight:400;color:#7D8B85}
.bd-k{margin:22px 0 0;font-family:'JetBrains Mono',monospace;font-size:11.5px;letter-spacing:0.14em;color:#8EF0C5}
.bd-quote{margin:10px 0 0;padding:16px 18px;border-radius:16px;border:1px solid rgba(142,240,197,0.25);background:rgba(142,240,197,0.06);font-family:'Inter Tight',sans-serif;font-size:18px;font-weight:500;line-height:1.45;color:#F4F7F5}
.bd-flow{list-style:none;margin:12px 0 0;padding:0;counter-reset:bd}
.bd-flow li{position:relative;padding:0 0 12px 40px;font-size:14.5px;line-height:1.55;color:#B7C3BD;counter-increment:bd}
.bd-flow li::before{content:counter(bd);position:absolute;left:0;top:0;width:26px;height:26px;border-radius:50%;border:1px solid rgba(142,240,197,0.4);display:grid;place-items:center;font-family:'JetBrains Mono',monospace;font-size:12px;color:#8EF0C5}
.bd-flow b{color:#F4F7F5;font-weight:600}
.bd-qs{margin:10px 0 0;padding:0 0 0 20px;font-size:14.5px;line-height:1.55;color:#E6EDEA}
.bd-qs li{margin-bottom:6px}
.bd-p{margin:10px 0 0;font-size:14.5px;line-height:1.6;color:#B7C3BD}
.bd-muted{margin:10px 0 0;font-size:13.5px;color:#7D8B85}
.bd-voices{clear:both;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin-top:16px}
.bd-voice{display:flex;align-items:center;gap:6px;padding:6px 6px 6px 4px;border-radius:16px;border:1px solid rgba(255,255,255,0.12);background:#06090A}
.bd-voice[data-sel="true"]{border-color:rgba(142,240,197,0.6);background:rgba(142,240,197,0.08)}
.bd-vpick{flex:1 1 auto;min-width:0;display:flex;flex-direction:column;align-items:flex-start;gap:2px;min-height:52px;justify-content:center;padding:4px 10px;border:0;border-radius:12px;background:transparent;color:#F4F7F5;font:inherit;font-size:15px;font-weight:600;text-align:left;cursor:pointer}
.bd-vpick small{font-size:12px;font-weight:400;line-height:1.3;color:#8E9B95}
.bd-vplay{flex:0 0 auto;width:44px;height:44px;border-radius:50%;border:1px solid rgba(142,240,197,0.45);background:transparent;color:#8EF0C5;display:grid;place-items:center;cursor:pointer}
.bd-vplay[data-on="true"]{background:#8EF0C5;color:#06090A}
.bd-vplay svg{width:16px;height:16px}
.bd-vpick:focus-visible,.bd-vplay:focus-visible{outline:2px solid #8EF0C5;outline-offset:2px}
@media (max-width:900px){.bd-voices{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.bd-voice{gap:2px;padding:6px 4px}.bd-vplay{width:38px;height:38px}.bd-vpick{padding:4px 6px;font-size:14.5px}.bd-vpick small{font-size:11.5px}}
.bd-mail{margin-top:26px;padding-top:22px;border-top:1px solid rgba(255,255,255,0.08)}
.bd-mrow{display:grid;grid-template-columns:minmax(0,0.8fr) minmax(0,1.2fr);gap:10px;margin-top:12px}
.bd-mrow input{min-height:48px;font-size:16px}
.sr-only{position:absolute!important;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
.bd-hp{position:absolute!important;left:-9999px!important;width:1px;height:1px;overflow:hidden}
.bd-send{margin-top:12px;min-height:48px;padding:0 22px;border-radius:999px;border:0;background:#8EF0C5;color:#06090A;font:600 15px 'Inter Tight',sans-serif;cursor:pointer}
.bd-send[disabled]{opacity:.6;cursor:default}
.bd-send:focus-visible{outline:2px solid #F4F7F5;outline-offset:2px}
.bd-mmsg{margin:10px 0 0;font-size:14px;min-height:1.3em}
.bd-mmsg[data-k="ok"]{color:#8EF0C5}.bd-mmsg[data-k="err"]{color:#FFB08F}
#bd-ts{position:fixed;left:50%;bottom:20px;transform:translateX(-50%);z-index:60}
@media (max-width:640px){.bd-mrow{grid-template-columns:minmax(0,1fr)}}
@media (max-width:640px){.bd-opts{grid-template-columns:minmax(0,1fr)}.bd-opt{min-height:60px}.bd-quote{font-size:16.5px}}
"""
CSS = CSS + BD_CSS

BD_SECS = '29'
# Filled in once the Cloudflare Worker and Turnstile widget exist; empty = the email form stays hidden.
BD_WORKER = 'https://nexora-blueprint-mailer.mdaniyal-skd.workers.dev'
BD_TS_KEY = '0x4AAAAAAHGUN7EHkar-zGYT'
BD_BODY = ('''<!-- 1 · HERO -->
<section aria-labelledby="bd-h1" style="position: relative; padding: 44px 32px 36px; overflow: hidden">
__BG__
<div style="position: relative; max-width: 1240px; margin: 0 auto">
<nav aria-label="Breadcrumb" class="nx-in" style="__MONO__; font-size: 12px; letter-spacing: 0.08em; color: #7D8B85"><ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 10px"><li><a href="Main.dc.html" class="nx-link" style="color: #98A6A0">Home</a></li><li aria-hidden="true">/</li><li><a href="Demos.dc.html" class="nx-link" style="color: #98A6A0">Free Tools</a></li><li aria-hidden="true">/</li><li aria-current="page" style="color: #E6EDEA">AI Receptionist Builder</li></ol></nav>
<div style="margin-top: 34px; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 460px), 1fr)); gap: 40px 56px; align-items: center">
<div style="min-width: 0">
<p class="nx-in" style="margin: 0; display: inline-flex; padding: 8px 16px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.35); background: rgba(142,240,197,0.06); __MONO__; font-size: 12px; letter-spacing: 0.14em; color: #8EF0C5">FREE TOOL · 2 MINUTES · NO SIGN-UP</p>
<h1 id="bd-h1" class="nx-in" style="margin: 24px 0 0; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(40px, 4.8vw, 68px); line-height: 1; letter-spacing: -0.05em; animation-delay: .1s">Plan your <span style="background: linear-gradient(90deg, #8EF0C5 0%, #C9F7E2 55%, #FF8A5C 100%); -webkit-background-clip: text; background-clip: text; color: transparent">AI receptionist</span> in two minutes.</h1>
<p class="nx-in" style="margin: 24px 0 0; max-width: 560px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Make four choices and get a plain-English blueprint: what callers hear first, how each call is handled, the questions it asks and when it hands the call to you. Copy it or share the link with your team.</p>
<p class="nx-in" style="margin: 28px 0 0; animation-delay: .22s"><a href="#bd-tool" class="ft-pill">Start my blueprint ›</a></p>
</div>
<figure class="mc-vid nx-in" style="margin: 0; animation-delay: .2s"><video controls playsinline preload="metadata" poster="/assets/builder-video-poster.jpg" aria-label="__BD_SECS__-second video: a contractor misses an evening call, plans an AI receptionist with this builder, and the next morning the call has been answered and booked"><source src="/assets/builder-video.mp4" type="video/mp4"></video><figcaption style="display: flex; justify-content: space-between; gap: 12px; padding: 14px 18px; font-size: 14px"><strong style="font-weight: 600; color: #F4F7F5">Watch in __BD_SECS__ seconds</strong><span style="color: #8E9B95">Then try it yourself below</span></figcaption></figure>
</div>
</div>
</section>

<!-- 2 · BUILDER -->
<section id="bd-tool" aria-label="AI receptionist builder" style="padding: 8px 32px 40px; scroll-margin-top: 90px">
<div class="mc-grid2" style="max-width: 1240px; margin: 0 auto">
<div class="mc-card">
<fieldset class="bd-step"><legend class="bd-leg"><i aria-hidden="true">1</i>Your business</legend>
<div class="bd-chips"><sc-for list="{{inds}}" as="o" hint-placeholder-count="6"><button type="button" class="bd-chip" aria-pressed="{{o.sel}}" onClick="{{o.pick}}">{{o.label}}</button></sc-for></div>
<label class="bd-name" for="bd-name">Business name <small>optional</small></label>
<input id="bd-name" class="mc-num" type="text" maxlength="60" autocomplete="organization" placeholder="e.g. Summit Heating &amp; Air" value="{{nameVal}}" onChange="{{setName}}" style="font-size: 16px; font-weight: 500">
</fieldset>
<fieldset class="bd-step"><legend class="bd-leg"><i aria-hidden="true">2</i>When should it answer?</legend>
<div class="bd-opts"><sc-for list="{{whens}}" as="o" hint-placeholder-count="3"><button type="button" class="bd-opt" aria-pressed="{{o.sel}}" onClick="{{o.pick}}">{{o.label}}<small>{{o.desc}}</small></button></sc-for></div>
</fieldset>
<fieldset class="bd-step"><legend class="bd-leg"><i aria-hidden="true">3</i>What should it handle?</legend>
<p class="bd-muted" style="margin-top: 8px">Pick as many as you like.</p>
<div class="bd-chips" style="margin-top: 10px"><sc-for list="{{tasks}}" as="o" hint-placeholder-count="6"><button type="button" class="bd-chip" aria-pressed="{{o.sel}}" onClick="{{o.pick}}"><span aria-hidden="true">{{o.mark}}</span>{{o.label}}</button></sc-for></div>
</fieldset>
<fieldset class="bd-step"><legend class="bd-leg"><i aria-hidden="true">4</i>Pick a voice and tone</legend>
<div class="bd-voices"><sc-for list="{{voices}}" as="o" hint-placeholder-count="6"><div class="bd-voice" data-sel="{{o.sel}}"><button type="button" class="bd-vplay" data-on="{{o.on}}" aria-label="{{o.playLabel}}" onClick="{{o.play}}"><sc-if value="{{o.on}}" hint-placeholder-val="{{false}}">__STOP__</sc-if><sc-if value="{{o.off}}" hint-placeholder-val="{{true}}">__PLAY__</sc-if></button><button type="button" class="bd-vpick" aria-pressed="{{o.sel}}" onClick="{{o.pick}}">{{o.name}}<small>{{o.desc}}</small></button></div></sc-for></div>
<div class="bd-chips"><sc-for list="{{tones}}" as="o" hint-placeholder-count="3"><button type="button" class="bd-chip" aria-pressed="{{o.sel}}" onClick="{{o.pick}}">{{o.label}}</button></sc-for></div>
<p class="bd-muted">Voice samples are AI-generated and read a greeting for a fictional business. Your receptionist can use any of these voices or another one. <a href="Receptionist.dc.html" class="nx-link" style="color: #8EF0C5">Hear 4 full demo calls ›</a></p>
</fieldset>
</div>

<div class="mc-sticky">
<div class="mc-card mc-res" aria-live="polite">
<p style="margin: 0; __MONO__; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">YOUR BLUEPRINT</p>
<h2 style="margin: 10px 0 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(24px, 2.4vw, 30px); font-weight: 700; letter-spacing: -0.03em; line-height: 1.15">AI receptionist for {{who}}</h2>
<p style="margin: 6px 0 0; font-size: 14px; color: #98A6A0">{{summary}}</p>
<p class="bd-k">WHAT CALLERS HEAR FIRST</p>
<p class="bd-quote">“{{greeting}}”</p>
<p class="bd-k">HOW EACH CALL IS HANDLED</p>
<ol class="bd-flow"><sc-for list="{{flow}}" as="s" hint-placeholder-count="6"><li><b>{{s.b}}</b> {{s.t}}</li></sc-for></ol>
<p class="bd-k">QUESTIONS IT ASKS</p>
<sc-if value="{{hasQs}}" hint-placeholder-val="{{true}}"><ul class="bd-qs"><sc-for list="{{qs}}" as="q" hint-placeholder-count="4"><li>{{q}}</li></sc-for></ul></sc-if>
<sc-if value="{{noQs}}" hint-placeholder-val="{{false}}"><p class="bd-muted">Turn on “Qualifies new leads” or “Books appointments” to add the questions it asks.</p></sc-if>
<p class="bd-k">WHEN IT HANDS THE CALL TO YOU</p>
<p class="bd-p">{{handoff}}</p>
<p class="bd-k">CONNECTS TO</p>
<p class="bd-p">{{connects}}</p>
<div style="margin-top: 24px; display: flex; flex-wrap: wrap; gap: 8px"><button type="button" class="mc-share" onClick="{{copyBp}}">{{copyBpLabel}}</button><button type="button" class="mc-share" onClick="{{copyLink}}">{{copyLinkLabel}}</button><a class="mc-share" href="{{liHref}}" target="_blank" rel="noopener noreferrer" aria-label="Share on LinkedIn (opens in a new tab)">LinkedIn</a></div>
<sc-if value="{{mailReady}}" hint-placeholder-val="{{true}}"><div class="bd-mail">
<p class="bd-k" style="margin-top: 0">EMAIL ME THIS BLUEPRINT</p>
<div class="bd-mrow"><label class="sr-only" for="bd-mname">First name (optional)</label><input id="bd-mname" class="mc-num" type="text" maxlength="40" autocomplete="given-name" placeholder="First name (optional)" value="{{mName}}" onChange="{{setMName}}"><label class="sr-only" for="bd-memail">Email address</label><input id="bd-memail" class="mc-num" type="email" maxlength="254" autocomplete="email" inputmode="email" placeholder="you@business.com" value="{{mEmail}}" onChange="{{setMEmail}}"></div>
<div class="bd-hp" aria-hidden="true"><label for="bd-company">Company</label><input id="bd-company" type="text" tabindex="-1" autocomplete="off" value="{{mHp}}" onChange="{{setMHp}}"></div>
<button type="button" class="bd-send" onClick="{{sendMail}}" disabled="{{mBusy}}">{{sendLabel}}</button>
<p class="bd-mmsg" role="status" data-k="{{mKind}}">{{mMsg}}</p>
<p class="bd-muted" style="margin-top: 6px">We’ll email you this blueprint only, and Nexora Studios receives a copy of your request. No newsletters or sales emails. <a href="Privacy.dc.html#information-we-collect" class="nx-link" style="color: #8EF0C5">Privacy policy</a></p>
</div></sc-if>
<a href="Contact.dc.html" class="ft-pill" style="margin-top: 22px">Get this built for my business <span aria-hidden="true">›</span></a>
<p class="bd-muted" style="margin-top: 14px">This is a proposed setup. What it can actually do depends on your phone system, your software and testing before launch. The builder runs in your browser; nothing is sent to us unless you email it to yourself.</p>
</div>
</div>
</div>
</section>
''' + steps_section('bd-live-h', 'FROM BLUEPRINT TO LIVE', 'How a blueprint becomes', 'a working receptionist.', 'The blueprint is the starting point. Here is what happens if you decide to go ahead.', [
    ('We write it with you', 'On a free call we go through your services, prices, hours and the questions you always ask, so every answer it gives is one you have approved.'),
    ('We connect your tools', 'Usually your existing number is kept and forwarded. We connect your calendar and send summaries wherever your team already works.'),
    ('You hear it before callers do', 'We run test calls for your real situations, adjust the wording with you, and only then switch it on. After launch we review real calls and keep improving it.'),
]) + '''
<!-- 4 · FAQ -->
<section aria-labelledby="bd-faq-h" style="padding: 90px 32px 40px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="bd-faq-h" style="__H2__">Questions business owners ask</h2>
<div style="margin-top: 32px; border-top: 1px solid rgba(255,255,255,0.1)">
<sc-for list="{{faqs}}" as="q" hint-placeholder-count="6"><details class="ft-faq"><summary>{{q.q}}<span class="ft-pm" aria-hidden="true">+</span></summary><p style="margin: 0 0 24px; max-width: 880px; font-size: 16px; color: #A3B1AA">{{q.a}}</p><sc-if value="{{q.has}}" hint-placeholder-val="{{false}}"><a href="{{q.href}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -12px 0 14px; color: #8EF0C5; font-size: 15px; font-weight: 600">{{q.label}} ›</a></sc-if></details></sc-for>
</div>
</div>
</section>

<!-- 5 · MORE FREE TOOLS -->
<section aria-labelledby="bd-more-h" style="padding: 60px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="bd-more-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(26px, 2.6vw, 34px); font-weight: 700; letter-spacing: -0.035em">More free tools</h2>
<ul style="list-style: none; margin: 24px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 16px">
<li><a href="Receptionist.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">LISTEN</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">AI receptionist demo calls ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Hear four calls and watch each one get booked.</span></a></li>
<li><a href="MissedCalls.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">CALCULATOR</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">Missed-call cost calculator ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">See what unanswered calls could cost you each year.</span></a></li>
<li><a href="Demos.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">ALL TOOLS</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">See every free tool ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Calculators, demos and the AI readiness assessment.</span></a></li>
</ul>
</div>
</section>

<!-- 6 · CTA -->
<section aria-labelledby="bd-cta-h" style="padding: 60px 32px 120px">
<div style="box-sizing: border-box; max-width: 1240px; margin: 0 auto; padding: clamp(30px, 4.5vw, 56px); border-radius: 30px; border: 1px solid rgba(142,240,197,0.28); background: radial-gradient(circle at 92% 20%, rgba(255,106,43,0.14), rgba(6,9,10,0) 50%), radial-gradient(circle at 10% 100%, rgba(20,82,58,0.5), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 460px; min-width: 0"><h2 id="bd-cta-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(30px, 3.4vw, 46px); font-weight: 700; line-height: 1.05; letter-spacing: -0.04em">Want this blueprint built and answering your calls?</h2><p style="margin: 14px 0 0; max-width: 560px; font-size: 16.5px; color: #A3B1AA">Bring your blueprint to a free 30-minute call. We will tell you honestly whether an AI receptionist is worth it for your business, and what it would take. <a href="Service-Receptionist.dc.html" class="nx-link" style="color: #8EF0C5">See how our AI receptionist service works</a>.</p></div>
<div style="display: flex; flex-wrap: wrap; gap: 12px"><a href="Contact.dc.html" class="nx-btn" style="display: inline-flex; align-items: center; gap: 8px; min-height: 54px; padding: 0 28px; border-radius: 999px; background: #FF6A2B; color: #06090A; font-weight: 600; font-size: 16px">Book Your AI Discovery Call</a><a href="MissedCalls.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 54px; padding: 0 24px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.18); color: #F4F7F5; font-weight: 500; font-size: 15px">Calculate my missed calls</a></div>
</div>
</section>''').replace('__BD_SECS__', BD_SECS).replace('__BG__', BG_SVG).replace('__MONO__', MONO).replace('__H2__', H2).replace('__PLAY__', RC_PLAY).replace('__STOP__', '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 7h10v10H7z"/></svg>')

BD_JS = """class Component extends DCLogic {
  _d() { return """ + json.dumps({"ind": BD_IND, "when": BD_WHEN, "tasks": BD_TASKS, "tones": BD_TONES, "voices": BD_VOICES}) + """; }
  _st() {
    const st = this.state || {}; const D = this._d();
    return { i: st.i || D.ind[0].k, h: st.h || D.when[0].k, t: st.t || ['faq', 'book', 'qualify', 'urgent'], o: st.o || D.tones[0].k, v: st.v || D.voices[0].k, n: typeof st.n === 'string' ? st.n : '' };
  }
  _used() { if (this._u) return; this._u = true; try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_receptionist_builder' } })); } catch (e) {} }
  _url(s) {
    const p = new URLSearchParams(); p.set('i', s.i); p.set('h', s.h); p.set('t', s.t.join('.')); p.set('o', s.o); p.set('v', s.v); if (s.n) p.set('n', s.n);
    return 'https://ai.nexorastudios.me/tools/ai-receptionist-builder/?' + p.toString();
  }
  _up(patch) {
    this._used();
    const s = Object.assign(this._st(), patch);
    this.setState(Object.assign({}, patch, { cb: false, cl: false }));
    try { history.replaceState(null, '', location.pathname + '?' + this._url(s).split('?')[1]); } catch (e) {}
  }
  componentDidMount() {
    try {
      const q = new URLSearchParams(location.search); const D = this._d(); const ok = (list, v) => list.some((x) => x.k === v);
      const p = {};
      if (ok(D.ind, q.get('i'))) p.i = q.get('i');
      if (ok(D.when, q.get('h'))) p.h = q.get('h');
      if (ok(D.tones, q.get('o'))) p.o = q.get('o');
      if (ok(D.voices, q.get('v'))) p.v = q.get('v');
      if (q.get('t') !== null) p.t = q.get('t').split('.').filter((k) => ok(D.tasks, k));
      if (q.get('n')) p.n = q.get('n').slice(0, 60);
      if (Object.keys(p).length) this.setState(p);
    } catch (e) {}
  }
  _play(k) {
    const st = this.state || {};
    if (!this._a) { try { this._a = new Audio(); this._a.preload = 'none'; this._a.addEventListener('ended', () => this.setState({ pv: null })); } catch (e) { return; } }
    const a = this._a;
    if (st.pv === k && !a.paused) { a.pause(); this.setState({ pv: null }); return; }
    this._used();
    try { a.pause(); } catch (e) {}
    a.src = '/assets/receptionist/greeting-' + k + '.mp3';
    const p = a.play(); if (p && p.catch) p.catch(() => this.setState({ pv: null }));
    this.setState({ pv: k });
  }
  _bp() {
    const s = this._st(), D = this._d();
    const voice = D.voices.find((x) => x.k === s.v), ind = D.ind.find((x) => x.k === s.i), wh = D.when.find((x) => x.k === s.h), tone = D.tones.find((x) => x.k === s.o);
    const has = (k) => s.t.indexOf(k) >= 0;
    const name = s.n.trim();
    const nm = name || 'your business';
    const greeting = tone.hi.replace('{n}', name || '[your business]') + (s.h === 'after' ? ' We’re closed right now, but I can still help. ' : ' ') + tone.ask;
    const flow = [{ b: 'Picks up', t: wh.flow }];
    if (has('urgent')) flow.push({ b: 'Listens for urgent calls first.', t: 'Calls that match your urgent rules are passed to you or your on-call number.' });
    if (has('faq')) flow.push({ b: 'Answers routine questions', t: 'such as ' + ind.faq + ', using only answers you approve.' });
    if (has('qualify')) flow.push({ b: 'Qualifies new callers', t: 'with the questions below and notes every answer.' });
    if (has('book')) flow.push({ b: 'Books the ' + ind.noun, t: 'into an open time on your calendar and texts the caller a confirmation.' });
    if (has('msg')) flow.push({ b: 'Takes a full message', t: 'when a person needs to call back, and tells the caller when to expect it.' });
    if (has('text')) flow.push({ b: 'Texts back missed callers', t: 'who hang up before it answers, so the lead is not lost.' });
    flow.push({ b: 'Sends you a summary', t: 'of every call by text or email, with the caller\\'s details.' });
    const qs = (has('qualify') || has('book')) ? ind.qs : [];
    const handoff = (has('urgent') ? 'Set up to pass you calls about ' + ind.urgent + '.' : 'No live transfers are planned. Calls that sound urgent are sent to you as priority messages.') + ' Callers who describe a life-threatening emergency are asked to call 911. Anything it cannot answer becomes a message for your team.';
    const summary = ind.short + ' · ' + wh.short + ' · Voice: ' + voice.name + ' · ' + tone.label + ' tone';
    return { ind, wh, tone, nm, name, greeting, flow, qs, handoff, summary, connects: ind.connects };
  }
  _text(b) {
    const L = ['AI receptionist blueprint for ' + b.nm, b.summary, '', 'What callers hear first:', '"' + b.greeting + '"', '', 'How each call is handled:'];
    b.flow.forEach((f, i) => L.push((i + 1) + '. ' + f.b + ' ' + f.t));
    if (b.qs.length) { L.push('', 'Questions it asks:'); b.qs.forEach((q) => L.push('- ' + q)); }
    L.push('', 'When it hands the call to you:', b.handoff, '', 'Connects to:', b.connects, '', 'Made with the free AI Receptionist Builder by Nexora Studios:', this._url(this._st()));
    return L.join('\\n');
  }
  _ts() {
    return new Promise((res, rej) => {
      const go = () => {
        try {
          let box = document.getElementById('bd-ts');
          if (!box) { box = document.createElement('div'); box.id = 'bd-ts'; document.body.appendChild(box); }
          if (this._tw !== undefined) { try { window.turnstile.remove(this._tw); } catch (e) {} }
          this._tw = window.turnstile.render(box, { sitekey: '__TS_KEY__', appearance: 'interaction-only', callback: (t) => res(t), 'error-callback': () => rej(new Error('ts')), 'timeout-callback': () => rej(new Error('ts')) });
        } catch (e) { rej(e); }
      };
      if (window.turnstile) return go();
      const s = document.createElement('script'); s.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit'; s.async = true; s.onload = go; s.onerror = () => rej(new Error('ts')); document.head.appendChild(s);
    });
  }
  async _send() {
    const st = this.state || {}; if (st.mBusy) return;
    const email = String(st.mEmail || '').trim();
    if (!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(email)) { this.setState({ mKind: 'err', mMsg: 'Please enter a valid email address.' }); return; }
    this._used();
    this.setState({ mBusy: true, mKind: '', mMsg: 'Checking you’re not a robot…' });
    try {
      const token = await this._ts();
      this.setState({ mMsg: 'Sending…' });
      const s = this._st();
      const r = await fetch('__WORKER__/send', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email, name: st.mName || '', company: st.mHp || '', token, bp: { i: s.i, h: s.h, t: s.t.join('.'), o: s.o, v: s.v, n: s.n } }) });
      const d = await r.json().catch(() => ({}));
      if (r.ok && d.ok) { this.setState({ mBusy: false, mKind: 'ok', mMsg: 'Sent. Check your inbox (and spam folder) in a minute.' }); try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_receptionist_builder_email' } })); } catch (e) {} }
      else this.setState({ mBusy: false, mKind: 'err', mMsg: d.error === 'limit' || d.error === 'busy' ? 'We can’t send more blueprints right now. Please copy it or try again tomorrow.' : d.error === 'email' ? 'Please check the email address.' : 'Something went wrong. Please copy the blueprint instead, or try again.' });
    } catch (e) { this.setState({ mBusy: false, mKind: 'err', mMsg: 'The spam check didn’t load. Please try again, or copy the blueprint instead.' }); }
  }
  _copy(text, key) { try { navigator.clipboard.writeText(text).then(() => this.setState({ [key]: true })); } catch (e) {} }
  renderVals() {
    const st = this.state || {}; const s = this._st(), D = this._d(), b = this._bp();
    const url = this._url(s);
    return {
      inds: D.ind.map((x) => ({ label: x.label, sel: x.k === s.i ? 'true' : 'false', pick: () => this._up({ i: x.k }) })),
      whens: D.when.map((x) => ({ label: x.label, desc: x.desc, sel: x.k === s.h ? 'true' : 'false', pick: () => this._up({ h: x.k }) })),
      tasks: D.tasks.map((x) => { const on = s.t.indexOf(x.k) >= 0; return { label: x.label, mark: on ? '✓' : '+', sel: on ? 'true' : 'false', pick: () => this._up({ t: on ? s.t.filter((k) => k !== x.k) : D.tasks.map((y) => y.k).filter((k) => k === x.k || s.t.indexOf(k) >= 0) }) }; }),
      voices: D.voices.map((x) => { const on = st.pv === x.k; return { name: x.name, desc: x.desc, sel: x.k === s.v ? 'true' : 'false', on, off: !on, playLabel: (on ? 'Stop the ' : 'Play the ') + x.name + ' voice sample', play: () => this._play(x.k), pick: () => { this._up({ v: x.k }); this._play(x.k); } }; }),
      tones: D.tones.map((x) => ({ label: x.label, sel: x.k === s.o ? 'true' : 'false', pick: () => this._up({ o: x.k }) })),
      nameVal: s.n, setName: (e) => this._up({ n: (e && e.target ? e.target.value : '').slice(0, 60) }),
      who: b.name || 'your business', summary: b.summary, greeting: b.greeting, flow: b.flow,
      qs: b.qs, hasQs: b.qs.length > 0, noQs: b.qs.length === 0, handoff: b.handoff, connects: b.connects,
      mailReady: __MAIL_READY__, mName: st.mName || '', mEmail: st.mEmail || '', mHp: st.mHp || '',
      setMName: (e) => this.setState({ mName: (e && e.target ? e.target.value : '').slice(0, 40) }), setMEmail: (e) => this.setState({ mEmail: (e && e.target ? e.target.value : '').slice(0, 254), mMsg: '', mKind: '' }), setMHp: (e) => this.setState({ mHp: e && e.target ? e.target.value : '' }),
      sendMail: () => this._send(), mBusy: !!st.mBusy, sendLabel: st.mBusy ? 'Sending…' : 'Send my blueprint', mMsg: st.mMsg || '', mKind: st.mKind || '',
      copyBp: () => this._copy(this._text(b), 'cb'), copyBpLabel: st.cb ? 'Blueprint copied' : 'Copy blueprint',
      copyLink: () => this._copy(url, 'cl'), copyLinkLabel: st.cl ? 'Link copied' : 'Copy link',
      liHref: 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent('https://ai.nexorastudios.me/tools/ai-receptionist-builder/'),
      faqs: """ + json.dumps(BD_FAQS) + """.map(([q, a, label, href]) => ({ q, a, label, href, has: !!href }))
    };
  }
}"""
BD_JS = BD_JS.replace('__WORKER__', BD_WORKER).replace('__TS_KEY__', BD_TS_KEY).replace('__MAIL_READY__', 'true' if (BD_WORKER and BD_TS_KEY) else 'false')
