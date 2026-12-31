# ---------------------------------------------------------------- A Day With vs Without AI (simulator)
# To add an industry later: append one dict to DS_IND. Everything on the page is generated from it.
# Times are minutes after midnight. Call/enquiry pools are cycled in order.
# Call kinds: new (a new booking), urgent (booked, but a person takes it), question, existing (not a new booking).
DS_IND = [
    {"k": "home", "label": "Home services", "short": "home services business", "builder": "home",
     "open": 480, "close": 1080, "evening": 1215, "who": "you", "whoCap": "You",
     "def": {"c": 10, "a": 20, "m": 40, "e": 3},
     "missDay": "You’re on a job and can’t pick up. It goes to voicemail.",
     "xferMiss": "AI tries to transfer it, but you can’t pick up. It takes the details, texts you a priority alert and tells the caller you’ll call back. Anyone in danger is told to call 911.",
     "missAfter": "Closed. It goes to voicemail, and they may call someone else.",
     "calls": [
        {"k": "new", "title": "AC not cooling, wants a visit", "wo": "You answer between jobs and book a visit.", "wi": "AI asks your screening questions and books an open slot."},
        {"k": "question", "title": "Do you service tankless water heaters?", "wo": "Answered by you, a few minutes off the job.", "wi": "Answered from your approved FAQ, with details sent by text."},
        {"k": "new", "title": "New customer with a leaking kitchen faucet", "wo": "You answer and book them in.", "wi": "AI books the visit and texts a confirmation."},
        {"k": "urgent", "title": "Burst pipe, water on the floor", "wo": "You take the call and head over.", "wi": "AI flags it as urgent and passes the call to you. You pick up and head over.", "you": True},
        {"k": "existing", "title": "Customer wants to move Friday’s appointment", "wo": "You find a new time from memory and update the calendar later.", "wi": "AI moves it to an open slot and texts the new time."},
        {"k": "new", "title": "Quote request: water heater replacement", "wo": "You answer and book an estimate visit.", "wi": "AI collects the details and books an estimate visit."},
        {"k": "question", "title": "What does a drain cleaning cost?", "wo": "Answered by you between jobs.", "wi": "AI gives your approved price range. Exact price after inspection."},
        {"k": "new", "title": "Property manager needs a furnace check", "wo": "You answer and book it.", "wi": "AI books the visit and notes the unit and access details."},
        {"k": "existing", "title": "Is the technician still on the way?", "wo": "You check with the crew and promise to call back.", "wi": "AI can’t see where the crew is. It gives the booked window and texts you to call back.", "you": True, "woCb": True, "wiCb": True},
        {"k": "new", "title": "Noisy furnace, wants it looked at", "wo": "You answer and book a visit.", "wi": "AI asks your questions and books an open slot."}
     ],
     "enq": [
        {"k": "book", "title": "Web form: annual AC tune-up", "wi": "Instant reply with a booking link. They pick a time."},
        {"k": "quote", "title": "Text with photos: deck repair quote", "wi": "Instant reply with next steps. The quote itself waits for you.", "you": True},
        {"k": "book", "title": "Facebook message: dryer vent cleaning", "wi": "Instant reply with a booking link. They pick a time."},
        {"k": "quote", "title": "Web form: bathroom remodel estimate", "wi": "Instant reply and an estimate visit offered. Pricing waits for you.", "you": True},
        {"k": "book", "title": "Web form: kitchen sink install", "wi": "Instant reply with a booking link. They pick a time."},
        {"k": "quote", "title": "Web form: new water heater price", "wi": "Instant reply with your price range. Final quote waits for you.", "you": True}
     ],
     "admin": [
        {"t": 750, "title": "Write and send quotes", "wo": {"f": "quotes", "per": 20, "txt": "Typed by hand over lunch.", "st": "hand"}, "wi": {"f": "quotes", "per": 5, "txt": "AI drafts each one from your price sheet. You check and send.", "st": "aiyou"}},
        {"t": 1110, "title": "Follow up last week’s estimates", "wo": {"f": "fixed", "per": 0, "txt": "Forgotten again. The estimates go cold.", "st": "skip"}, "wi": {"f": "fixed", "per": 0, "txt": "Polite follow-up texts go out on schedule. Replies come to you.", "st": "auto"}},
        {"t": 1215, "title": "Reply to web forms and texts", "wo": {"f": "enq", "per": 6, "txt": "Typed at the kitchen table.", "st": "hand"}, "wi": {"f": "enq", "per": 0, "txt": "Already answered during the day.", "st": "auto"}},
        {"t": 1245, "title": "Call people back", "wo": {"f": "cbw", "per": 5, "txt": "Returning voicemails and promised callbacks, hours later.", "st": "hand"}, "wi": {"f": "cbi", "per": 5, "txt": "Only the calls AI handed over, plus skimming each call summary, done during the day.", "st": "aiyou"}},
        {"t": 1275, "title": "Invoices and tomorrow’s schedule", "wo": {"f": "fixed", "per": 45, "txt": "Done by hand after dinner.", "st": "hand"}, "wi": {"f": "fixed", "per": 10, "txt": "Drafted automatically. You approve them before closing.", "st": "aiyou"}},
        {"t": 1290, "title": "Ask finished jobs for reviews", "wo": {"f": "fixed", "per": 0, "txt": "Skipped. There’s no time left.", "st": "skip"}, "wi": {"f": "fixed", "per": 0, "txt": "Review requests go out after each finished job.", "st": "auto"}}
     ]},
    {"k": "dental", "label": "Dental clinic", "short": "dental clinic", "builder": "dental",
     "open": 480, "close": 1020, "evening": 1080, "who": "your team", "whoCap": "Your team",
     "def": {"c": 14, "a": 15, "m": 25, "e": 3},
     "missDay": "The front desk is with a patient. It goes to voicemail.",
     "xferMiss": "AI tries to transfer it, but nobody can pick up. It takes the details, alerts the team as a priority and tells the patient to expect a call back. Anyone in danger is told to call 911.",
     "missAfter": "The office is closed. It goes to voicemail.",
     "calls": [
        {"k": "new", "title": "New patient wants a cleaning", "wo": "Front desk books them and emails the forms.", "wi": "AI books a new-patient visit and texts the forms link."},
        {"k": "existing", "title": "Patient needs to move Thursday’s visit", "wo": "Front desk finds a new time.", "wi": "AI moves it to an open slot and texts the new time."},
        {"k": "question", "title": "Do you take my insurance plan?", "wo": "Front desk checks the list and answers.", "wi": "AI answers from your list of accepted plans. Coverage questions go to staff to call back.", "you": True, "wiCb": True},
        {"k": "new", "title": "Asking about a whitening consultation", "wo": "Front desk books the consultation.", "wi": "AI explains the consultation and books it."},
        {"k": "urgent", "title": "Severe toothache and swelling", "wo": "Front desk fits them into today’s emergency slot.", "wi": "AI flags it as urgent and transfers it. The front desk picks up and books the emergency slot.", "you": True},
        {"k": "question", "title": "Are you open on Saturdays?", "wo": "Answered by the front desk.", "wi": "Answered from your approved hours."},
        {"k": "question", "title": "Is it normal for a new filling to feel high?", "wo": "Front desk takes a message for the clinical team to call back.", "wi": "AI gives no clinical advice. It takes a message for the clinical team to call back.", "you": True, "woCb": True, "wiCb": True},
        {"k": "new", "title": "New patient with a broken crown", "wo": "Front desk books the first opening.", "wi": "AI books the first opening and flags it for the dentist."},
        {"k": "existing", "title": "Question about a bill from last visit", "wo": "Front desk looks it up and promises to call back.", "wi": "AI takes the details. Billing staff call back.", "you": True, "woCb": True, "wiCb": True},
        {"k": "new", "title": "First cleaning in years, a little nervous", "wo": "Front desk books it.", "wi": "AI books it and notes they’d like extra time."}
     ],
     "enq": [
        {"k": "book", "title": "Website form: new patient cleaning", "wi": "Instant reply with a booking link. They pick a time."},
        {"k": "book", "title": "Facebook message: wants an evening appointment", "wi": "Instant reply with your evening openings and a booking link."},
        {"k": "quote", "title": "Web form: how much does Invisalign cost?", "wi": "Instant reply with next steps. Treatment pricing waits for the team.", "you": True},
        {"k": "book", "title": "Website form: checkup for a new patient", "wi": "Instant reply with a booking link. They pick a time."},
        {"k": "quote", "title": "Email: send my X-rays to a specialist", "wi": "Request logged and acknowledged. Records stay with your team.", "you": True},
        {"k": "book", "title": "Website form: whitening appointment", "wi": "Instant reply with a booking link. They pick a time."}
     ],
     "admin": [
        {"t": 750, "title": "Confirm tomorrow’s appointments", "wo": {"f": "fixed", "per": 40, "txt": "Phoning patients one by one over lunch.", "st": "hand"}, "wi": {"f": "fixed", "per": 10, "txt": "Reminder texts go out automatically. Staff handle the replies.", "st": "aiyou"}},
        {"t": 870, "title": "Call patients due for a cleaning", "wo": {"f": "fixed", "per": 30, "txt": "Working through the recall list by phone.", "st": "hand"}, "wi": {"f": "fixed", "per": 5, "txt": "Recall texts with a booking link go out. Staff check the list.", "st": "aiyou"}},
        {"t": 930, "title": "Verify insurance for tomorrow’s patients", "wo": {"f": "fixed", "per": 30, "txt": "Calls and portal checks, by hand.", "st": "hand"}, "wi": {"f": "fixed", "per": 25, "txt": "Still a person’s job. AI only collected the member details at booking.", "st": "you"}},
        {"t": 1050, "title": "Call patients back", "wo": {"f": "cbw", "per": 5, "txt": "Returning voicemails and promised callbacks after closing.", "st": "hand"}, "wi": {"f": "cbi", "per": 5, "txt": "Only the calls AI handed over, plus skimming each call summary, done during the day.", "st": "aiyou"}},
        {"t": 1080, "title": "Reply to web forms and messages", "wo": {"f": "enq", "per": 6, "txt": "Typed after the last patient leaves.", "st": "hand"}, "wi": {"f": "enq", "per": 0, "txt": "Already answered during the day.", "st": "auto"}},
        {"t": 1095, "title": "Ask today’s patients for a review", "wo": {"f": "fixed", "per": 0, "txt": "Skipped. Everyone has gone home.", "st": "skip"}, "wi": {"f": "fixed", "per": 0, "txt": "A review request goes out after each visit.", "st": "auto"}}
     ]}
]
DS_FAQS = [
    ["Is this based on a real business?", "No. It is an illustrative simulation. Every event and number comes from the inputs you set and the assumptions listed under “How this day is calculated”. It is not data from a real business or a Nexora Studios client.", "", ""],
    ["Will an AI receptionist really answer every call?", "It can be set up to answer every call it receives, or only the ones your team can’t pick up. How well it handles them depends on the setup, the answers you approve and testing before launch. Urgent and sensitive calls should always reach a person.", "Plan your AI receptionist", "Builder.dc.html"],
    ["What still needs a person?", "Pricing and quotes, urgent jobs, clinical questions, insurance checks, billing and complaints. In the simulator these are marked “Needs you”. AI takes the repetitive work and the first response, and people make the decisions.", "", ""],
    ["Does AI replace my front desk?", "Usually not. Most small businesses use it for the calls and messages their team can’t get to, after-hours calls and repetitive follow-ups, so staff can focus on the people in front of them.", "See AI chatbots and customer support", "Service-Chatbots.dc.html"],
    ["Is this set up for patient privacy rules like HIPAA?", "This simulator uses no patient data at all. A real setup for a dental clinic has to be configured for your privacy obligations, including HIPAA in the US, and that is part of planning it with you. Nothing here should be taken as a compliance assessment.", "", ""],
    ["Can I share my version of the day?", "Yes. “Copy link” saves only your business type and the four numbers you set. No names, emails or other personal details are in the link.", "", ""]
]

DS_CSS = """
.ds-tabs{display:flex;flex-wrap:wrap;gap:10px}
.ds-tab{min-height:46px;padding:0 20px;border-radius:999px;border:1px solid rgba(255,255,255,0.14);background:transparent;color:#C8D3CE;font:inherit;font-size:15px;font-weight:600;cursor:pointer}
.ds-tab[aria-pressed="true"]{border-color:rgba(142,240,197,0.6);background:rgba(142,240,197,0.1);color:#F4F7F5}
.ds-adj{margin-top:18px;border-radius:18px;border:1px solid rgba(255,255,255,0.09);background:#080D0C}
.ds-adj summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:52px;padding:0 18px;font-weight:600;font-size:15px;color:#E6EDEA}
.ds-adj summary::-webkit-details-marker{display:none}
.ds-adj summary small{font-weight:400;color:#A9B6B0;font-size:13px}
.ds-sliders{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px 22px;padding:4px 18px 20px}
.ds-sl label{display:flex;justify-content:space-between;gap:8px;font-size:13.5px;color:#B7C3BD}
.ds-sl output{font-family:'JetBrains Mono',monospace;color:#8EF0C5;font-size:13.5px}
.ds-sl input[type=range]{width:100%;margin:12px 0 0;accent-color:#8EF0C5;min-height:28px}
.ds-sim{margin-top:20px;border-radius:28px;border:1px solid rgba(142,240,197,0.22);background:radial-gradient(circle at 100% 0%,rgba(20,82,58,0.45),rgba(6,9,10,0) 45%),radial-gradient(circle at 0% 0%,rgba(255,106,43,0.07),rgba(6,9,10,0) 40%),#090E0D;overflow:hidden}
.ds-top{display:flex;flex-wrap:wrap;align-items:center;gap:14px 18px;padding:20px clamp(16px,2.4vw,28px);border-bottom:1px solid rgba(255,255,255,0.07)}
.ds-clock{margin:0;line-height:1.1;font-family:'JetBrains Mono',monospace;font-size:clamp(26px,3vw,36px);font-weight:600;letter-spacing:-0.02em;color:#F4F7F5;min-width:5.6em;font-variant-numeric:tabular-nums}
.ds-clock small{display:block;font-size:11.5px;letter-spacing:0.14em;color:#A9B6B0;font-weight:500}
.ds-btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:0 18px;border-radius:999px;border:1px solid rgba(255,255,255,0.16);background:transparent;color:#F4F7F5;font:inherit;font-size:14.5px;font-weight:600;cursor:pointer}
.ds-btn svg{width:16px;height:16px}
.ds-play{background:#8EF0C5;border-color:#8EF0C5;color:#06090A;min-width:132px}
.ds-btn:focus-visible,.ds-tab:focus-visible{outline:2px solid #8EF0C5;outline-offset:2px}
.ds-scrub{flex:1 1 220px;min-width:180px}
.ds-scrub input{width:100%;accent-color:#8EF0C5;min-height:28px;margin:0}
.ds-board{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-bottom:1px solid rgba(255,255,255,0.07)}
.ds-side{padding:18px clamp(16px,2.4vw,28px) 20px}
.ds-side + .ds-side{border-left:1px solid rgba(255,255,255,0.07)}
.ds-side h2{margin:0;display:flex;align-items:center;gap:10px;font-family:'JetBrains Mono',monospace;font-size:12px;letter-spacing:0.16em;font-weight:600}
.ds-side[data-k="wo"] h2{color:#FFB08F}.ds-side[data-k="wi"] h2{color:#8EF0C5}
.ds-side h2 i{width:9px;height:9px;border-radius:50%;background:currentColor}
.ds-mets{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin:14px 0 0;padding:0;list-style:none}
.ds-met{padding:12px 12px 13px;border-radius:14px;border:1px solid rgba(255,255,255,0.07);background:rgba(255,255,255,0.02)}
.ds-met b{display:block;font-family:'Inter Tight',sans-serif;font-size:clamp(22px,2.2vw,28px);font-weight:700;letter-spacing:-0.03em;font-variant-numeric:tabular-nums;color:#F4F7F5}
.ds-side[data-k="wo"] .ds-met[data-bad="true"] b{color:#FFB08F}
.ds-side[data-k="wi"] .ds-met b{color:#C9F7E2}
.ds-met span{display:block;margin-top:2px;font-size:12.5px;line-height:1.35;color:#A9B6B0}
.ds-feed{position:relative;max-height:560px;overflow-y:auto;overscroll-behavior:contain;padding:8px clamp(10px,1.6vw,18px) 18px;scroll-behavior:smooth}
.ds-feed ol{list-style:none;margin:0;padding:0;position:relative}
.ds-feed ol::before{content:"";position:absolute;left:50%;top:6px;bottom:6px;width:1px;background:rgba(255,255,255,0.08)}
.ds-row{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,220px) minmax(0,1fr);gap:12px;align-items:stretch;padding:8px 0;transition:opacity .35s,transform .35s}
.ds-row[data-on="false"] .ds-lane{background:transparent;border-style:dashed;border-color:rgba(255,255,255,0.12)}
.ds-row[data-on="false"] .ds-lane > *{visibility:hidden}
.ds-row[data-on="false"] .ds-mid strong{color:#C8D3CE}
.ds-lane > *{transition:opacity .35s}
.ds-row[data-on="false"] .ds-lane > *{opacity:0}
.ds-mid{position:relative;z-index:1;align-self:center;text-align:center;padding:10px 12px;border-radius:14px;background:#0B1210;border:1px solid rgba(255,255,255,0.08)}
.ds-mid time{display:block;font-family:'JetBrains Mono',monospace;font-size:12.5px;letter-spacing:0.06em;color:#8EF0C5}
.ds-mid strong{display:block;margin-top:4px;font-size:13.5px;line-height:1.35;font-weight:600;color:#F4F7F5}
.ds-mid em{display:inline-block;margin-top:5px;font-style:normal;font-size:11.5px;letter-spacing:0.06em;text-transform:uppercase;color:#A3B1AA}
.ds-lane{display:flex;flex-direction:column;justify-content:center;gap:6px;padding:10px 13px;border-radius:14px;border:1px solid rgba(255,255,255,0.07);font-size:13.5px;line-height:1.45;color:#B7C3BD}
.ds-lane[data-st="miss"]{border-color:rgba(255,120,90,0.35);background:rgba(255,106,43,0.07)}
.ds-lane[data-st="late"],.ds-lane[data-st="skip"]{border-color:rgba(255,190,110,0.28);background:rgba(255,170,60,0.05)}
.ds-lane[data-st="auto"]{border-color:rgba(142,240,197,0.3);background:rgba(142,240,197,0.06)}
.ds-lane[data-st="you"],.ds-lane[data-st="aiyou"]{border-color:rgba(160,190,255,0.32);background:rgba(120,150,255,0.06)}
.ds-pill{align-self:flex-start;display:inline-flex;align-items:center;gap:6px;padding:3px 9px;border-radius:999px;font-family:'JetBrains Mono',monospace;font-size:10.5px;letter-spacing:0.08em;text-transform:uppercase;font-weight:600}
.ds-lane[data-st="miss"] .ds-pill{background:rgba(255,106,43,0.18);color:#FFB08F}
.ds-lane[data-st="late"] .ds-pill,.ds-lane[data-st="skip"] .ds-pill{background:rgba(255,170,60,0.16);color:#FFD59A}
.ds-lane[data-st="hand"] .ds-pill{background:rgba(255,255,255,0.08);color:#C8D3CE}
.ds-lane[data-st="auto"] .ds-pill{background:rgba(142,240,197,0.16);color:#8EF0C5}
.ds-lane[data-st="you"] .ds-pill,.ds-lane[data-st="aiyou"] .ds-pill{background:rgba(150,175,255,0.16);color:#C5D2FF}
.ds-cap{display:flex;justify-content:space-between;gap:10px;padding:0 0 2px;font-family:'JetBrains Mono',monospace;font-size:11.5px;letter-spacing:0.14em;color:#A3B1AA}
.ds-sum{padding:20px clamp(16px,2.4vw,28px) 24px;border-top:1px solid rgba(255,255,255,0.07)}
.ds-sum p{margin:0;font-size:16px;line-height:1.6;color:#E6EDEA}
.ds-ctas{display:flex;flex-wrap:wrap;gap:10px;margin-top:18px}
.ds-cta2{display:inline-flex;align-items:center;min-height:52px;padding:0 22px;border-radius:999px;border:1px solid rgba(255,255,255,0.22);color:#F4F7F5;font-weight:600;font-size:15px}
.ds-note{margin:16px 0 0;font-size:13.5px;line-height:1.55;color:#A3B1AA}
.ds-legend{display:flex;flex-wrap:wrap;gap:8px 14px;margin:0;padding:12px clamp(16px,2.4vw,28px);list-style:none;border-bottom:1px solid rgba(255,255,255,0.07);font-size:13px;color:#B7C3BD}
.ds-legend li{display:flex;align-items:center;gap:6px}
.ds-legend i{width:10px;height:10px;border-radius:3px}
.ds-cap-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:14px;margin:30px 0 0;padding:0;list-style:none}
.ds-cap-grid li{padding:22px 22px 24px;border-radius:20px;border:1px solid rgba(255,255,255,0.08);background:#0A100E}
.ds-cap-grid b{display:block;font-family:'Inter Tight',sans-serif;font-size:18px;color:#F4F7F5}
.ds-cap-grid span{display:block;margin-top:8px;font-size:14.5px;line-height:1.55;color:#A3B1AA}
.ds-cap-grid a{display:inline-flex;align-items:center;min-height:40px;margin-top:8px;color:#8EF0C5;font-weight:600;font-size:14.5px}
.ds-assume{margin:14px 0 0;padding-left:20px;font-size:14.5px;line-height:1.6;color:#A3B1AA}
.ds-assume li{margin-bottom:6px}
.ds-mini{display:none;width:100%;border-collapse:collapse;font-size:13px}
.ds-mini th,.ds-mini td{padding:6px 10px;text-align:left;border-bottom:1px solid rgba(255,255,255,0.06)}
.ds-mini thead th{font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:0.1em;font-weight:600;color:#A9B6B0}
.ds-mini thead th:nth-child(2){color:#FFB08F}.ds-mini thead th:nth-child(3){color:#8EF0C5}
.ds-mini tbody th{font-weight:400;color:#C8D3CE}
.ds-mini td{font-family:'Inter Tight',sans-serif;font-weight:700;font-size:15px;font-variant-numeric:tabular-nums;white-space:nowrap}
.ds-mini td:nth-child(2){color:#FFB08F}.ds-mini td:nth-child(3){color:#C9F7E2}
@media (max-width:1060px){.ds-sliders{grid-template-columns:repeat(2,minmax(0,1fr))}.ds-mets{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){
 .ds-feed{max-height:62vh}
 .ds-feed ol::before{display:none}
 .ds-row{grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:6px;padding:7px 0}
 .ds-mid{grid-column:1 / -1;order:-1;text-align:left;display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px;padding:8px 10px}
 .ds-mid strong{margin-top:0}.ds-mid em{display:none}
 .ds-lane{padding:8px 9px;font-size:12.5px;gap:5px}
 .ds-pill{font-size:10.5px;padding:2px 7px}
 .ds-feed{overscroll-behavior:auto;max-height:58vh}
 .ds-board{display:none}
 .ds-mini{display:table}
 .ds-legend{gap:4px 10px;font-size:12px;padding:8px 12px}
 .ds-top{gap:10px 12px;padding:14px 14px}
 .ds-clock{font-size:26px;min-width:0}
 .ds-btn{min-height:44px;padding:0 14px}
 .ds-play{min-width:110px}
 .ds-sliders{grid-template-columns:minmax(0,1fr)}
}
.nxa-launch{transition:opacity .25s,transform .25s,visibility .25s}
html.ds-in .nxa-launch{opacity:0;visibility:hidden;pointer-events:none;transform:translateY(16px)}
@media (prefers-reduced-motion:reduce){.ds-row{transition:none}.ds-feed{scroll-behavior:auto}}
"""
CSS = CSS + DS_CSS

DS_ICON = {
    'play': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>',
    'pause': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 5h4v14H7zM13 5h4v14h-4z"/></svg>',
    'restart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 3-6.7"/><path d="M3 4v5h5"/></svg>',
}

DS_BODY = ('''<!-- 1 · HERO -->
<section aria-labelledby="ds-h1" style="position: relative; padding: 44px 32px 22px; overflow: hidden">
__BG__
<div style="position: relative; max-width: 1240px; margin: 0 auto">
<nav aria-label="Breadcrumb" class="nx-in" style="__MONO__; font-size: 12px; letter-spacing: 0.08em; color: #7D8B85"><ol style="list-style: none; margin: 0; padding: 0; display: flex; flex-wrap: wrap; gap: 10px"><li><a href="Main.dc.html" class="nx-link" style="color: #98A6A0">Home</a></li><li aria-hidden="true">/</li><li><a href="Demos.dc.html" class="nx-link" style="color: #98A6A0">Free Tools</a></li><li aria-hidden="true">/</li><li aria-current="page" style="color: #E6EDEA">A Day With vs Without AI</li></ol></nav>
<p class="nx-in" style="margin: 30px 0 0; display: inline-flex; padding: 8px 16px; border-radius: 999px; border: 1px solid rgba(142,240,197,0.35); background: rgba(142,240,197,0.06); __MONO__; font-size: 12px; letter-spacing: 0.14em; color: #8EF0C5">INTERACTIVE SIMULATION · ILLUSTRATIVE</p>
<h1 id="ds-h1" class="nx-in" style="margin: 22px 0 0; max-width: 980px; font-family: 'Inter Tight', sans-serif; font-weight: 700; font-size: clamp(38px, 4.6vw, 64px); line-height: 1.02; letter-spacing: -0.05em; animation-delay: .1s">Same day. Same calls. <span style="background: linear-gradient(90deg, #FF8A5C 0%, #C9F7E2 55%, #8EF0C5 100%); -webkit-background-clip: text; background-clip: text; color: transparent">Two very different evenings.</span></h1>
<p class="nx-in" style="margin: 20px 0 0; max-width: 760px; font-size: 18px; line-height: 1.65; color: #B7C3BD; animation-delay: .16s">Pick your business, set how busy your day is and press play. One day runs twice, side by side: handled by hand, and with AI answering calls, replying to enquiries and following up. You also see exactly where a person is still needed.</p>
</div>
</section>

<!-- 2 · SIMULATOR -->
<section id="ds-tool" aria-label="Day simulator" style="padding: 10px 32px 40px; scroll-margin-top: 90px">
<div style="max-width: 1240px; margin: 0 auto">
<div class="ds-tabs" role="group" aria-label="Business type"><sc-for list="{{inds}}" as="o" hint-placeholder-count="2"><button type="button" class="ds-tab" aria-pressed="{{o.sel}}" onClick="{{o.pick}}">{{o.label}}</button></sc-for></div>
<details class="ds-adj"><summary>Adjust your day <small>{{adjSummary}}</small></summary>
<div class="ds-sliders">
<div class="ds-sl"><label for="ds-c">Calls on a typical day <output for="ds-c">{{cVal}}</output></label><input id="ds-c" type="range" min="4" max="20" step="1" value="{{cVal}}" onChange="{{setC}}"></div>
<div class="ds-sl"><label for="ds-a">Calls outside opening hours <output for="ds-a">{{aVal}}%</output></label><input id="ds-a" type="range" min="0" max="50" step="5" value="{{aVal}}" onChange="{{setA}}"></div>
<div class="ds-sl"><label for="ds-m">Daytime calls nobody can pick up <output for="ds-m">{{mVal}}%</output></label><input id="ds-m" type="range" min="0" max="70" step="5" value="{{mVal}}" onChange="{{setM}}"></div>
<div class="ds-sl"><label for="ds-e">Web forms and messages <output for="ds-e">{{eVal}}</output></label><input id="ds-e" type="range" min="0" max="6" step="1" value="{{eVal}}" onChange="{{setE}}"></div>
</div>
</details>

<div class="ds-sim">
<div class="ds-top">
<p class="ds-clock" aria-hidden="true"><small>{{indShort}}</small>{{clock}}</p>
<button type="button" class="ds-btn ds-play" onClick="{{toggle}}"><sc-if value="{{playing}}" hint-placeholder-val="{{false}}">__PAUSE__</sc-if><sc-if value="{{notPlaying}}" hint-placeholder-val="{{true}}">__PLAY__</sc-if>{{playLabel}}</button>
<button type="button" class="ds-btn" onClick="{{restart}}" aria-label="Restart the day">__RESTART__<span>Restart</span></button>
<button type="button" class="ds-btn" onClick="{{speed}}" aria-label="{{speedAria}}">{{speedLabel}}</button>
<div class="ds-scrub"><label class="sr-only" for="ds-t">Time of day</label><input id="ds-t" type="range" min="{{tMin}}" max="{{tMax}}" step="5" value="{{tNow}}" aria-valuetext="{{clock}}" onChange="{{scrub}}"></div>
</div>
<div class="ds-board">
<div class="ds-side" data-k="wo"><h2><i aria-hidden="true"></i>WITHOUT AI</h2><ul class="ds-mets"><sc-for list="{{wo}}" as="x" hint-placeholder-count="6"><li class="ds-met" data-bad="{{x.bad}}" data-m="{{x.m}}"><b>{{x.v}}</b><span>{{x.l}}</span></li></sc-for></ul></div>
<div class="ds-side" data-k="wi"><h2><i aria-hidden="true"></i>WITH AI</h2><ul class="ds-mets"><sc-for list="{{wi}}" as="x" hint-placeholder-count="6"><li class="ds-met" data-m="{{x.m}}"><b>{{x.v}}</b><span>{{x.l}}</span></li></sc-for></ul></div>
</div>
<table class="ds-mini" aria-label="Running totals"><thead><tr><th scope="col">SO FAR</th><th scope="col">WITHOUT AI</th><th scope="col">WITH AI</th></tr></thead><tbody><sc-for list="{{mini}}" as="x" hint-placeholder-count="6"><tr><th scope="row">{{x.l}}</th><td>{{x.a}}</td><td>{{x.b}}</td></tr></sc-for></tbody></table>
<ul class="ds-legend" aria-label="Legend"><li><i style="background: #FF8A5C"></i>Missed</li><li><i style="background: #FFD59A"></i>Waiting or skipped</li><li><i style="background: #C8D3CE"></i>Done by hand</li><li><i style="background: #8EF0C5"></i>Automated</li><li><i style="background: #AFC0FF"></i>Needs a person</li></ul>
<div class="ds-feed" id="ds-feed" tabindex="0" aria-label="Timeline of the day">
<div class="ds-cap" aria-hidden="true"><span>WITHOUT AI</span><span>WITH AI</span></div>
<ol><sc-for list="{{rows}}" as="r" hint-placeholder-count="12"><li class="ds-row" data-on="{{r.on}}" data-i="{{r.i}}">
<div class="ds-lane" data-st="{{r.wst}}"><span class="ds-pill">{{r.wpill}}</span><span>{{r.wtxt}}</span></div>
<div class="ds-mid"><time>{{r.time}}</time><strong>{{r.title}}</strong><em>{{r.kind}}</em></div>
<div class="ds-lane" data-st="{{r.ist}}"><span class="ds-pill">{{r.ipill}}</span><span>{{r.itxt}}</span></div>
</li></sc-for></ol>
</div>
<div class="ds-sum">
<p role="status">{{summary}}</p>
<div class="ds-ctas"><a href="{{builderHref}}" class="ft-pill">Build the receptionist for this day <span aria-hidden="true">›</span></a><a href="Contact.dc.html" class="ds-cta2 nx-ghost">Book Your AI Discovery Call</a></div>
<div style="margin-top: 14px; display: flex; flex-wrap: wrap; gap: 8px"><button type="button" class="mc-share" onClick="{{copyLink}}">{{copyLinkLabel}}</button><a class="mc-share" href="{{liHref}}" target="_blank" rel="noopener noreferrer" aria-label="Share on LinkedIn (opens in a new tab)">LinkedIn</a></div>
<p class="ds-note">Illustrative simulation, not data from a real business or a Nexora Studios client. Every number comes from your inputs and the assumptions below. Real results depend on your business, your setup and testing.</p>
</div>
</div>

<details class="ds-adj" style="margin-top: 18px"><summary>How this day is calculated <small>Assumptions</small></summary>
<ul class="ds-assume" style="padding: 0 18px 18px 38px"><sc-for list="{{assume}}" as="a" hint-placeholder-count="8"><li>{{a}}</li></sc-for></ul>
</details>
</div>
</section>

<!-- 3 · WHAT AI DID -->
<section aria-labelledby="ds-cap-h" style="padding: 80px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<p style="margin: 0 0 18px; __MONO__; font-size: 12px; letter-spacing: 0.18em; color: #8EF0C5">WHAT WAS WORKING IN THE BACKGROUND</p>
<h2 id="ds-cap-h" style="__H2__; max-width: 860px">More than a receptionist. <span style="font-weight: 300; color: #8E9B95">And a person where it counts.</span></h2>
<ul class="ds-cap-grid">
<li><b>AI receptionist</b><span>Answers calls your team can’t get to, books into open times and passes urgent calls to a person.</span><a href="Service-Chatbots.dc.html" class="nx-link">AI chatbots and customer support ›</a></li>
<li><b>Instant enquiry replies</b><span>Web forms and messages get a reply in a minute, with a booking link or the next step.</span><a href="Service-Chatbots.dc.html" class="nx-link">How enquiries are handled ›</a></li>
<li><b>Follow-ups and reminders</b><span>Estimate follow-ups, appointment reminders, recall texts and review requests go out on schedule.</span><a href="Service-Automation.dc.html" class="nx-link">AI business automation ›</a></li>
<li><b>Drafted paperwork</b><span>Quotes, invoices and summaries are drafted for a person to check and send.</span><a href="Service-Automation.dc.html" class="nx-link">Automating admin ›</a></li>
<li><b>A person for judgment calls</b><span>Pricing, urgent jobs, clinical questions, insurance and complaints stay with you or your team.</span><a href="Contact.dc.html" class="nx-link">Talk it through on a call ›</a></li>
</ul>
</div>
</section>

<!-- 4 · FAQ -->
<section aria-labelledby="ds-faq-h" style="padding: 80px 32px 40px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="ds-faq-h" style="__H2__">Questions business owners ask</h2>
<div style="margin-top: 32px; border-top: 1px solid rgba(255,255,255,0.1)">
<sc-for list="{{faqs}}" as="q" hint-placeholder-count="6"><details class="ft-faq"><summary>{{q.q}}<span class="ft-pm" aria-hidden="true">+</span></summary><p style="margin: 0 0 24px; max-width: 880px; font-size: 16px; color: #A3B1AA">{{q.a}}</p><sc-if value="{{q.has}}" hint-placeholder-val="{{false}}"><a href="{{q.href}}" class="nx-link" style="display: inline-flex; align-items: center; min-height: 44px; margin: -12px 0 14px; color: #8EF0C5; font-size: 15px; font-weight: 600">{{q.label}} ›</a></sc-if></details></sc-for>
</div>
</div>
</section>

<!-- 5 · MORE FREE TOOLS -->
<section aria-labelledby="ds-more-h" style="padding: 60px 32px 20px">
<div style="max-width: 1240px; margin: 0 auto">
<h2 id="ds-more-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(26px, 2.6vw, 34px); font-weight: 700; letter-spacing: -0.035em">More free tools</h2>
<ul style="list-style: none; margin: 24px 0 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr)); gap: 16px">
<li><a href="Builder.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">BUILDER · 2 MINUTES</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">AI receptionist builder ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Plan the greeting, call flow and handoff rules.</span></a></li>
<li><a href="MissedCalls.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">CALCULATOR</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">Missed-call cost calculator ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Put a number on unanswered calls, with your own figures.</span></a></li>
<li><a href="Receptionist.dc.html" class="mc-math nx-link" style="display: block; height: 100%; box-sizing: border-box; color: inherit"><span style="__MONO__; font-size: 12px; letter-spacing: 0.12em; color: #8EF0C5">LISTEN</span><strong style="display: block; margin-top: 10px; font-family: 'Inter Tight', sans-serif; font-size: 20px">AI receptionist demo calls ›</strong><span style="display: block; margin-top: 6px; font-size: 14.5px; color: #A3B1AA">Hear four calls and watch each one get booked.</span></a></li>
</ul>
</div>
</section>

<!-- 6 · CTA -->
<section id="ds-cta" aria-labelledby="ds-cta-h" style="padding: 60px 32px 120px">
<div style="box-sizing: border-box; max-width: 1240px; margin: 0 auto; padding: clamp(30px, 4.5vw, 56px); border-radius: 30px; border: 1px solid rgba(142,240,197,0.28); background: radial-gradient(circle at 92% 20%, rgba(255,106,43,0.14), rgba(6,9,10,0) 50%), radial-gradient(circle at 10% 100%, rgba(20,82,58,0.5), rgba(6,9,10,0) 55%), #0A100E; display: flex; flex-wrap: wrap; gap: 28px; align-items: center; justify-content: space-between">
<div style="flex: 1 1 460px; min-width: 0"><h2 id="ds-cta-h" style="margin: 0; font-family: 'Inter Tight', sans-serif; font-size: clamp(30px, 3.4vw, 46px); font-weight: 700; line-height: 1.05; letter-spacing: -0.04em">Want your real day to look like the second one?</h2><p style="margin: 14px 0 0; max-width: 560px; font-size: 16.5px; color: #A3B1AA">On a free 30-minute call we look at where your calls, enquiries and admin time actually go, and tell you honestly which parts are worth automating and which are not.</p></div>
<div style="display: flex; flex-wrap: wrap; gap: 12px"><a href="{{builderHref}}" class="ft-pill" style="min-height: 54px">Build the receptionist for this day <span aria-hidden="true">›</span></a><a href="Contact.dc.html" class="nx-ghost" style="display: inline-flex; align-items: center; min-height: 54px; padding: 0 24px; border-radius: 999px; border: 1px solid rgba(255,255,255,0.22); color: #F4F7F5; font-weight: 600; font-size: 15px">Book Your AI Discovery Call</a></div>
</div>
</section>''').replace('__BG__', BG_SVG).replace('__MONO__', MONO).replace('__H2__', H2).replace('__PLAY__', DS_ICON['play']).replace('__PAUSE__', DS_ICON['pause']).replace('__RESTART__', DS_ICON['restart'])

DS_JS = """class Component extends DCLogic {
  _d() { return """ + json.dumps(DS_IND) + """; }
  _ind() { const D = this._d(); const st = this.state || {}; return D.find((x) => x.k === st.b) || D[0]; }
  _in() {
    const st = this.state || {}; const I = this._ind(); const cl = (v, lo, hi, d) => { v = parseInt(v, 10); return isNaN(v) ? d : Math.max(lo, Math.min(hi, v)); };
    return { c: cl(st.c, 4, 20, I.def.c), a: cl(st.a, 0, 50, I.def.a), m: cl(st.m, 0, 70, I.def.m), e: cl(st.e, 0, 6, I.def.e) };
  }
  _fmt(t) { t = ((Math.round(t) % 1440) + 1440) % 1440; let h = Math.floor(t / 60), m = t % 60; const ap = h >= 12 ? 'PM' : 'AM'; h = h % 12 || 12; return h + ':' + String(m).padStart(2, '0') + ' ' + ap; }
  _hm(min) { min = Math.round(min); const h = Math.floor(min / 60), m = min % 60; return h ? (m ? h + 'h ' + m + 'm' : h + 'h') : m + 'm'; }
  _r5(t) { return Math.round(t / 5) * 5; }
  // Builds the whole day from the selected business and inputs. Every counter is a sum over these rows.
  _sim() {
    if (this._cache && this._ck === JSON.stringify([this._ind().k, this._in()])) return this._cache;
    const I = this._ind(), N = this._in();
    const C = N.c, aft = Math.round(C * N.a / 100), day = C - aft, miss = Math.round(day * N.m / 100), W = N.e;
    const early = Math.ceil(aft / 2), late = aft - early;
    const times = [];
    for (let k = 0; k < early; k++) times.push({ t: this._r5(I.open - 90 + (k + 0.5) * (75 / early)), after: true });
    for (let k = 0; k < day; k++) times.push({ t: this._r5(I.open + 20 + (k + 0.5) * ((I.close - I.open - 40) / day)), after: false });
    for (let k = 0; k < late; k++) times.push({ t: this._r5(I.close + 20 + (k + 0.5) * (180 / late)), after: true });
    times.sort((x, y) => x.t - y.t);
    const rows = []; let dj = 0;
    times.forEach((x, i) => {
      const tp = I.calls[i % I.calls.length]; const books = tp.k === 'new' || tp.k === 'urgent';
      let missed = x.after;
      if (!x.after) { missed = day > 0 && Math.floor((dj + 1) * miss / day) > Math.floor(dj * miss / day); dj++; }
      // With AI, a transfer to a person only connects if that person could have picked up anyway (the same moment in the other lane).
      const xferFail = tp.k === 'urgent' && missed;
      rows.push({ t: x.t, kind: 'Call', title: tp.title,
        w: missed ? { st: 'miss', txt: x.after ? I.missAfter : I.missDay, ans: 0, vm: 1, cb: 1, res: 0, book: 0 } : { st: 'hand', txt: tp.wo, ans: 1, vm: 0, cb: tp.woCb ? 1 : 0, res: tp.woCb ? 0 : 1, book: books ? 1 : 0 },
        i: xferFail ? { st: 'you', txt: I.xferMiss, ans: 1, cb: 1, res: 0, book: 0, you: 1, xf: 1 } : { st: tp.you ? 'you' : 'auto', txt: tp.wi, ans: 1, cb: tp.wiCb ? 1 : 0, res: tp.wiCb ? 0 : 1, book: books ? 1 : 0, you: tp.you ? 1 : 0 } });
    });
    const vmCount = rows.reduce((s, r) => s + r.w.vm, 0);
    const cbW = rows.reduce((s, r) => s + r.w.cb, 0), cbI = rows.reduce((s, r) => s + r.i.cb, 0), xfFail = rows.reduce((s, r) => s + (r.i.xf || 0), 0);
    let quoteEnq = 0;
    for (let k = 0; k < W; k++) {
      const tp = I.enq[k % I.enq.length]; if (tp.k === 'quote') quoteEnq++;
      const t = this._r5(I.open + 60 + (k + 0.5) * ((I.close + 150 - I.open - 60) / W));
      const reply = t < I.evening ? I.evening : I.open + 1440; const wait = reply - t;
      rows.push({ t, kind: 'Enquiry', title: tp.title,
        w: { st: 'late', txt: 'Sits unanswered. Reply goes out at ' + this._fmt(reply) + (reply >= 1440 ? ' tomorrow' : '') + ', ' + this._hm(wait) + ' later.', wait, enq: 1, fast: 0, book: 0 },
        i: { st: tp.you ? 'you' : 'auto', txt: tp.wi, wait: 1, enq: 1, fast: 1, book: tp.k === 'book' ? 1 : 0, you: tp.you ? 1 : 0 } });
    }
    // Callbacks take 5 minutes each in both lanes; with AI, skimming each call summary adds 1 minute per call.
    const amount = (f, per) => f === 'quotes' ? (quoteEnq + 1) * per : f === 'enq' ? W * per : f === 'cbw' ? cbW * per : f === 'cbi' ? cbI * per + C : per;
    I.admin.forEach((a) => {
      if (a.wo.f === 'enq' && W === 0) return;
      const wm = amount(a.wo.f, a.wo.per), im = amount(a.wi.f, a.wi.per);
      const extra = a.wo.st === 'skip' ? '' : ' (' + this._hm(wm) + ')';
      const iextra = im > 0 ? ' (' + this._hm(im) + ')' : '';
      rows.push({ t: a.t, kind: 'Admin', title: a.title,
        w: { st: a.wo.st, txt: a.wo.txt + extra, min: wm, ah: a.t >= I.close ? wm : 0 },
        i: { st: a.wi.st, txt: a.wi.txt + iextra, min: im, ah: 0, you: a.wi.st === 'you' || a.wi.st === 'aiyou' ? 1 : 0 } });
    });
    rows.sort((x, y) => x.t - y.t);
    const start = Math.min(I.open - 90, rows.length ? rows[0].t - 10 : I.open);
    const end = Math.max(I.close + 240, rows.length ? rows[rows.length - 1].t + 20 : I.close);
    this._cache = { rows, start, end, C, W, aft, day, miss, vmCount, cbW, cbI, xfFail, quoteEnq, I, N };
    this._ck = JSON.stringify([I.k, N]);
    return this._cache;
  }
  _tot(rows, side, upto) {
    const T = { ans: 0, vm: 0, cb: 0, res: 0, enq: 0, fast: 0, book: 0, min: 0, ah: 0, you: 0, wait: 0 };
    rows.forEach((r) => { if (r.t > upto) return; const s = r[side]; Object.keys(T).forEach((k) => { T[k] += s[k] || 0; }); });
    return T;
  }
  _url() {
    const N = this._in(); const p = new URLSearchParams(); p.set('b', this._ind().k); p.set('c', N.c); p.set('a', N.a); p.set('m', N.m); p.set('e', N.e);
    return 'https://ai.nexorastudios.me/tools/a-day-with-ai/?' + p.toString();
  }
  _used() { if (this._u) return; this._u = true; try { document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_day_simulator' } })); } catch (e) {} }
  _set(patch, keepTime) {
    this._stop();
    const sim0 = this._sim();
    this.setState(Object.assign({}, patch, { cl: false }));
    setTimeout(() => {
      const s = this._sim();
      this.setState({ t: keepTime ? s.end : s.start });
      try { history.replaceState(null, '', location.pathname + '?' + this._url().split('?')[1]); } catch (e) {}
    }, 0);
  }
  componentDidMount() {
    const p = {};
    try {
      const q = new URLSearchParams(location.search); const D = this._d();
      if (D.some((x) => x.k === q.get('b'))) p.b = q.get('b');
      ['c', 'a', 'm', 'e'].forEach((k) => { if (q.get(k) !== null && q.get(k) !== '') p[k] = q.get(k); });
      this._auto = q.get('autoplay') === '1';
    } catch (e) {}
    this._rm = false; try { this._rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches; } catch (e) {}
    // Keep the floating chat button out of the way of the simulator, its results and the final call to action.
    try {
      const vis = new Set();
      const io = new IntersectionObserver((es) => { es.forEach((x) => { if (x.isIntersecting) vis.add(x.target.id); else vis.delete(x.target.id); }); document.documentElement.classList.toggle('ds-in', vis.size > 0); }, { rootMargin: '0px 0px -60px 0px' });
      setTimeout(() => ['ds-tool', 'ds-cta'].forEach((id) => { const el = document.getElementById(id); if (el) io.observe(el); }), 0);
    } catch (e) {}
    this.setState(p);
    setTimeout(() => {
      const s = this._sim();
      // Reduced motion: show the finished day straight away.
      this.setState({ t: this._rm && !this._auto ? s.end : s.start });
      if (this._auto) setTimeout(() => this._play(), 600);
    }, 0);
  }
  _stop() { if (this._raf) { cancelAnimationFrame(this._raf); this._raf = null; } if ((this.state || {}).playing) this.setState({ playing: false }); }
  _play() {
    const s = this._sim(); const st = this.state || {};
    this._used();
    let t0 = typeof st.t === 'number' ? st.t : s.start; if (t0 >= s.end) t0 = s.start;
    const span = s.end - s.start; const dur = (st.fast ? 12 : 24) * 1000;
    let last = performance.now(), acc = t0, lastPush = 0;
    this.setState({ playing: true, t: t0 });
    const step = (now) => {
      const sp = ((this.state || {}).fast ? 12 : 24) * 1000;
      acc += (now - last) * span / sp; last = now;
      if (acc >= s.end) { this._raf = null; this.setState({ t: s.end, playing: false }); this._follow(s.end); return; }
      if (now - lastPush > 90) { lastPush = now; this.setState({ t: acc }); this._follow(acc); }
      this._raf = requestAnimationFrame(step);
    };
    this._raf = requestAnimationFrame(step);
  }
  // Keeps the newest event in view inside the timeline box only. The page itself never scrolls.
  _follow(t) {
    try {
      const feed = document.getElementById('ds-feed'); if (!feed) return;
      const rows = this._sim().rows; let idx = -1; rows.forEach((r, i) => { if (r.t <= t) idx = i; });
      if (idx < 0) { feed.scrollTop = 0; return; }
      const el = feed.querySelector('.ds-row[data-i="' + idx + '"]'); if (!el) return;
      const target = el.offsetTop + el.offsetHeight - feed.clientHeight + 40;
      if (target > feed.scrollTop + 4 || target < feed.scrollTop - feed.clientHeight) feed.scrollTop = Math.max(0, target);
    } catch (e) {}
  }
  _copy(text) { try { navigator.clipboard.writeText(text).then(() => this.setState({ cl: true })); } catch (e) {} }
  renderVals() {
    const st = this.state || {}; const D = this._d(); const I = this._ind(); const N = this._in(); const s = this._sim();
    const t = typeof st.t === 'number' ? Math.max(s.start, Math.min(s.end, st.t)) : s.start;
    const done = t >= s.end;
    const wo = this._tot(s.rows, 'w', t), wi = this._tot(s.rows, 'i', t);
    const seen = s.rows.filter((r) => r.t <= t);
    const callsSeen = seen.filter((r) => r.kind === 'Call').length, enqSeen = seen.filter((r) => r.kind === 'Enquiry').length;
    const avgWait = enqSeen ? wo.wait / enqSeen : 0;
    const pill = { miss: 'Missed', late: 'Waiting', skip: 'Skipped', hand: 'By hand', auto: 'Automated', you: 'Needs a person', aiyou: 'AI + a person' };
    const fin = this._tot(s.rows, 'w', 9999), fii = this._tot(s.rows, 'i', 9999);
    const who = I.who;
    const summary = done
      ? 'In this illustrative day, AI answered ' + fii.ans + ' of ' + s.C + ' calls against ' + fin.ans + ' by hand. ' + fii.res + ' were resolved on the call (' + fin.res + ' without AI) and ' + fii.cb + ' still needed a callback (' + fin.cb + ' without AI)' + (s.xfFail ? ', including ' + s.xfFail + ' urgent transfer nobody could pick up' : '') + '. Bookings: ' + fii.book + ' against ' + fin.book + '. Admin time: ' + this._hm(fii.min) + ' against ' + this._hm(fin.min) + ', with after-hours admin going from ' + this._hm(fin.ah) + ' to ' + this._hm(fii.ah) + '. ' + fii.you + ' item' + (fii.you === 1 ? '' : 's') + ' needed ' + who + ', by design.'
      : (st.playing ? 'Playing the day…' : 'Press play to run the day, or drag the slider to any time.');
    const builderH = N.a >= N.m ? 'after' : 'busy';
    const builderHref = '/tools/ai-receptionist-builder/?i=' + I.builder + '&h=' + builderH + '&t=faq.book.qualify.urgent.text';
    const kinds = {}; I.calls.forEach((c) => { kinds[c.k] = (kinds[c.k] || 0) + 1; });
    const assume = [
      'Illustrative simulation of a ' + I.short + ' open ' + this._fmt(I.open) + ' to ' + this._fmt(I.close) + '. Not data from a real business or client.',
      N.c + ' calls: ' + s.aft + ' outside opening hours (' + N.a + '%) and ' + s.day + ' during the day, of which ' + s.miss + ' (' + N.m + '%) can’t be picked up because ' + who + (who === 'you' ? ' are' : ' is') + ' busy.',
      'Calls rotate through ' + I.calls.length + ' typical calls for this business: ' + (kinds.new || 0) + ' new bookings, ' + (kinds.urgent || 0) + ' urgent, ' + (kinds.question || 0) + ' questions and ' + (kinds.existing || 0) + ' existing customers. New and urgent calls count as bookings when someone handles them.',
      'Without AI, missed and after-hours calls go to voicemail and are not counted as bookings that day. Every voicemail, and every call where someone promised to call back, takes 5 minutes to return.',
      'Without AI, web forms and messages are answered in one go at ' + this._fmt(I.evening) + ', 6 minutes each. Replies sent after closing are not counted as same-day bookings.',
      'With AI, the AI receptionist is set to answer every call, book into open calendar times and pass urgent or sensitive calls to a person. A transfer only connects if a person could have picked up at that moment (the same moment in the without-AI lane). If not, AI takes the details, sends a priority alert and the caller gets a callback.',
      '“Answered” means someone or something picked up. “Resolved on the call” means the caller got what they needed without a callback. Calls AI hands over for a callback (billing, clinical, live job status, coverage) are answered but not resolved. With AI, each callback still takes 5 minutes and skimming each call summary takes 1 minute.',
      'With AI, enquiries get an instant reply; booking requests count as bookings, and pricing or sensitive requests wait for a person.',
      'Admin times (quotes, reminders, invoices and so on) are planning estimates, not measurements. With AI, the remaining review work is done before closing.',
      'All figures are illustrative and recalculated from the four inputs above. This simulator does not estimate revenue, and nothing here is a guarantee of results or a compliance assessment.'
    ];
    const met = (v, l, bad, m) => ({ v: String(v), l, bad: bad ? 'true' : 'false', m: m || 'main' });
    return {
      inds: D.map((x) => ({ label: x.label, sel: x.k === I.k ? 'true' : 'false', pick: () => this._set({ b: x.k, c: x.def.c, a: x.def.a, m: x.def.m, e: x.def.e }) })),
      indShort: I.label.toUpperCase(),
      cVal: N.c, aVal: N.a, mVal: N.m, eVal: N.e,
      adjSummary: N.c + ' calls · ' + N.a + '% after hours · ' + N.m + '% missed while busy · ' + N.e + ' enquiries',
      setC: (e) => this._set({ c: e.target.value }), setA: (e) => this._set({ a: e.target.value }), setM: (e) => this._set({ m: e.target.value }), setE: (e) => this._set({ e: e.target.value }),
      clock: this._fmt(t), tMin: s.start, tMax: s.end, tNow: this._r5(t),
      scrub: (e) => { this._stop(); const v = parseInt(e.target.value, 10); this.setState({ t: v }); this._used(); this._follow(v); },
      playing: !!st.playing, notPlaying: !st.playing,
      playLabel: st.playing ? 'Pause' : (done ? 'Replay' : (t > s.start ? 'Resume' : 'Play the day')),
      toggle: () => { if ((this.state || {}).playing) this._stop(); else { if (done) this.setState({ t: s.start }); setTimeout(() => this._play(), 0); } },
      restart: () => { this._stop(); this.setState({ t: s.start }); this._follow(s.start); setTimeout(() => this._play(), 0); },
      speed: () => this.setState({ fast: !st.fast }), speedLabel: st.fast ? '2×' : '1×', speedAria: st.fast ? 'Speed: 2 times. Switch to normal speed' : 'Speed: normal. Switch to 2 times',
      wo: [met(wo.ans + '/' + callsSeen, 'Calls answered', wo.ans < callsSeen), met(wo.res, 'Resolved on the call'), met(wo.cb, 'Callbacks owed', wo.cb > 0), met(wo.book, 'Bookings made'), met(enqSeen ? this._hm(avgWait) : '–', 'Avg. wait for an enquiry reply', enqSeen > 0), met(this._hm(wo.min), 'Admin time'), met(this._hm(wo.ah), 'After-hours admin', wo.ah > 0), met('All', 'Handled by a person')],
      wi: [met(wi.ans + '/' + callsSeen, 'Calls answered'), met(wi.res, 'Resolved on the call'), met(wi.cb, 'Callbacks owed'), met(wi.book, 'Bookings made'), met(enqSeen ? '~1m' : '–', 'Avg. wait for an enquiry reply'), met(this._hm(wi.min), 'Admin time'), met(this._hm(wi.ah), 'After-hours admin'), met(wi.you, 'Needed a person')],
      mini: [{ l: 'Calls answered', a: wo.ans + '/' + callsSeen, b: wi.ans + '/' + callsSeen }, { l: 'Resolved on the call', a: String(wo.res), b: String(wi.res) }, { l: 'Callbacks owed', a: String(wo.cb), b: String(wi.cb) }, { l: 'Bookings', a: String(wo.book), b: String(wi.book) }, { l: 'Enquiry reply wait', a: enqSeen ? this._hm(avgWait) : '–', b: enqSeen ? '~1m' : '–' }, { l: 'Admin time', a: this._hm(wo.min), b: this._hm(wi.min) }, { l: 'After-hours admin', a: this._hm(wo.ah), b: this._hm(wi.ah) }, { l: 'Needed a person', a: 'All', b: String(wi.you) }],
      rows: s.rows.map((r, i) => ({ i: String(i), on: r.t <= t ? 'true' : 'false', time: this._fmt(r.t), title: r.title, kind: r.kind + (r.t < I.open || r.t >= I.close ? ' · after hours' : ''), wst: r.w.st, wpill: pill[r.w.st], wtxt: r.w.txt, ist: r.i.st, ipill: pill[r.i.st], itxt: r.i.txt })),
      summary, builderHref, assume,
      copyLink: () => this._copy(this._url()), copyLinkLabel: st.cl ? 'Link copied' : 'Copy link to this day',
      liHref: 'https://www.linkedin.com/sharing/share-offsite/?url=' + encodeURIComponent('https://ai.nexorastudios.me/tools/a-day-with-ai/'),
      faqs: """ + json.dumps(DS_FAQS) + """.map(([q, a, label, href]) => ({ q, a, label, href, has: !!href }))
    };
  }
}"""
