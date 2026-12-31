# Rebuild gen_tools.py = repo HEAD version + "A Day With vs Without AI" (idempotent)
import subprocess
g = subprocess.check_output(['git', '-C', '/home/claude/nexora-ai-website', 'show', 'd98f76a:tools/gen_tools.py']).decode()
part = open('/home/claude/tools-build/day_part.py').read()
assert g.count('\nPAGES = [') == 1
g = g.replace('\nPAGES = [', '\n' + part + '\n\nPAGES = [', 1)
entry = """    dict(design='DaySim.dc.html', path='/tools/a-day-with-ai/', crumb='A Day With vs Without AI',
         title='A Day With vs Without AI: Small Business Simulator | Nexora',
         desc='Watch the same small business day twice: by hand, and with an AI receptionist and automations. Set your own calls and enquiries. Illustrative, free, no sign-up.',
         body=DS_BODY, code=DS_JS, height=3400, app='A Day With vs Without AI'),
    dict(design='Demos.dc.html',"""
assert g.count("    dict(design='Demos.dc.html',") == 1
g = g.replace("    dict(design='Demos.dc.html',", entry, 1)
# Free Tools page: third row, right after the builder
DAY_SECS = int(open('/home/claude/tools-build/day-video.secs').read().strip())
row = ('    {"ready": True, "id": "day", "eyebrow": "SIMULATION · 1 MINUTE", "title": "Same day, with and without AI", '
       '"desc": "Pick home services or a dental clinic, set your calls and enquiries, and watch one day run twice, side by side. See what AI handles, what it resolves and what still needs a person. Illustrative, with every assumption shown.", '
       '"cta": "Play the day", "href": "DaySim.dc.html", "video": "/assets/day-video.mp4", "poster": "/assets/day-video-poster.jpg", '
       '"seconds": %d, "date": "2027-01-01", "portrait": False, "ratio": "16/9", '
       '"vlabel": "%d-second recording of the real simulator: a plumber\'s Tuesday, with and without AI"},\n') % (DAY_SECS, DAY_SECS)
k = '    {"ready": True, "id": "missed-calls",'
assert g.count(k) == 1
g = g.replace(k, row + k, 1)
# Missed-call calculator only: one contextual link under the result (the same sentence also ends the ROI calculator)
mk = 'Nothing you type is stored or sent anywhere.</p>'
assert g.count(mk) == 2
mi = g.index(mk, g.index('MC_BODY = f\'\'\'')); assert mi < g.index('ROI2_BODY = f\'\'\'')
g = g[:mi + len(mk)] + '\n<p style="margin: 12px 0 0; font-size: 14px; line-height: 1.6; color: #B7C3BD">Want to see those calls across a whole day? <a href="DaySim.dc.html" class="nx-link" style="color: #8EF0C5">Play a day with vs without AI ›</a></p>' + g[mi + len(mk):]
tail = r'''
# ---------------------------------------------------------------- A Day With vs Without AI: footer link + llms.txt
fp = os.path.join(SRC, 'design/Footer.dc.html')
f = open(fp).read()
if 'DaySim.dc.html' not in f:
    B = '<a href="Builder.dc.html" class="nx-foot" style="color: #B7C3BD">AI Receptionist Builder</a></li>'
    assert f.count(B) == 1, 'builder footer link not found'
    A = '<a href="Assessment.dc.html" class="nx-foot" style="color: #B7C3BD">AI Readiness Assessment</a></li>'
    li = f[f.rfind('<li', 0, f.index(A)):f.index(A)]
    open(fp, 'w').write(f.replace(B, B + li + '<a href="DaySim.dc.html" class="nx-foot" style="color: #B7C3BD">A Day With vs Without AI</a></li>'))
lp = os.path.join(SRC, 'static/llms.txt')
l = open(lp).read()
if 'a-day-with-ai' not in l:
    K = '- [AI receptionist builder]'
    assert l.count(K) == 1, 'llms builder line not found'
    i = l.index(K); j = l.index('\n', i) + 1
    l = l[:j] + '- [A day with vs without AI](https://ai.nexorastudios.me/tools/a-day-with-ai/): An interactive, illustrative simulation of one small business day (home services or dental clinic) handled by hand and with an AI receptionist and automations, with adjustable calls and enquiries, live counters and clearly stated assumptions. Shows which tasks still need a person.\n' + l[j:]
    open(lp, 'w').write(l)
# AI Chatbots + AI Business Automation pages: one contextual link in the "In short" paragraph
sp = os.path.join(SRC, 'design/ServiceDetail.dc.html')
sd = open(sp).read()
if 'DaySim.dc.html' not in sd:
    for key, ins in [('chatbots', ' To see one working across a whole business day, play the free '), ('automation', ' To see automations working across a whole business day, play the free ')]:
        i = sd.index(' "%s": {' % key); j = sd.index('"p3": [', i); k = sd.index('\n  ],\n  "faqH"', j)
        sd = sd[:k] + ',\n   [\n    %s\n   ],\n   [\n    "A Day With vs Without AI simulator",\n    "DaySim.dc.html"\n   ],\n   [\n    "."\n   ]' % json.dumps(ins) + sd[k:]
    open(sp, 'w').write(sd)
'''
g += tail
open('/home/claude/tools-build/gen_tools.py', 'w').write(g)
print('applied')
