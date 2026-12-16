logo=open('/home/claude/nexora-ai-website/tools/blog/logo.b64').read().strip()
head='<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="base.css"><style>html,body{width:1080px;height:1350px} .brand{position:absolute;left:80px;top:72px;display:flex;align-items:center;gap:18px;font-family:IT;font-weight:700;font-size:34px} .brand img{width:64px;height:64px;border-radius:50%} .brand b{color:#8EF0C5;font-weight:500} .foot{position:absolute;left:80px;right:80px;bottom:70px;display:flex;justify-content:space-between;font-size:26px;color:#C9D3CE} .item{display:flex;gap:28px;align-items:flex-start;margin-top:34px} .num{flex:0 0 76px;height:76px;border-radius:22px;background:rgba(142,240,197,.10);border:1px solid rgba(142,240,197,.4);color:#8EF0C5;font-family:IT;font-weight:700;font-size:36px;display:flex;align-items:center;justify-content:center} .it h3{font-family:IT;font-size:36px;font-weight:700;letter-spacing:-.01em} .it p{margin-top:6px;font-size:25px;color:#A9B6B0;line-height:1.35}</style></head><body><div class="grid"></div>'
brand=f'<div class="brand"><img src="data:image/png;base64,{logo}"><span>Nexora <b>Studios</b></span></div>'
foot='<div class="foot"><span>AI automation for small businesses</span><span>ai.nexorastudios.me</span></div>'
intro=head+brand+'''<div style="position:absolute;left:80px;right:80px;top:250px"><div class="eyebrow" style="font-size:24px">Hello, we're new here</div>
<h1 style="font-size:96px;margin-top:26px">Your business,<br>minus the <em>busywork.</em></h1>
<p style="margin-top:34px;font-size:32px;color:#A9B6B0;line-height:1.4">We help small businesses in the US and UK hand repetitive work to AI.</p>
<div style="margin-top:56px">
<div class="item"><div class="num">☎</div><div class="it"><h3>AI receptionists</h3><p>Answer calls, qualify enquiries, book appointments</p></div></div>
<div class="item"><div class="num">💬</div><div class="it"><h3>Website chatbots</h3><p>Answer questions from your own content, 24/7</p></div></div>
<div class="item"><div class="num">⚡</div><div class="it"><h3>Workflow automation</h3><p>Connect the tools you already use</p></div></div>
</div></div>'''+foot+'</body></html>'
items=[("Missed calls and after-hours enquiries","An AI receptionist answers, takes details and books."),("Booking appointments and reminders","Fewer no-shows, no phone tag."),("Answering the same questions again and again","Hours, prices, services: let a chatbot handle them."),("Following up with new leads","Every enquiry gets a reply within minutes."),("Copying data between apps","Form to CRM to spreadsheet, automatically.")]
lst=head+brand+'<div style="position:absolute;left:80px;right:80px;top:230px"><div class="eyebrow" style="font-size:24px">Where to start with AI</div><h1 style="font-size:78px;margin-top:22px">5 tasks to automate <em>first</em></h1><div style="margin-top:30px">'+''.join(f'<div class="item"><div class="num">{i+1}</div><div class="it"><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate(items))+'</div></div>'+foot+'</body></html>'
open('intro.html','w').write(intro); open('five.html','w').write(lst)
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1350})
    for n in ['intro','five']:
        pg.goto(f'file:///tmp/social/{n}.html'); pg.wait_for_timeout(400); pg.screenshot(path=f'/tmp/social/{n}.png')
    b.close()
