# Rebuild gen_tools.py = repo HEAD version + builder section (idempotent)
import subprocess
g=subprocess.check_output(['git','-C','/home/claude/nexora-ai-website','show','HEAD:tools/gen_tools.py']).decode()
part=open('/home/claude/tools-build/builder_part.py').read()
g=g.replace('\nPAGES = [', '\n'+part+'\n\nPAGES = [',1)
entry="""    dict(design='Builder.dc.html', path='/tools/ai-receptionist-builder/', crumb='AI Receptionist Builder',
         title='AI Receptionist Builder: Plan Yours Free | Nexora',
         desc='Free AI receptionist builder: make four choices and get a plain-English blueprint with the greeting, call flow, questions and handoff rules. No sign-up.',
         body=BD_BODY, code=BD_JS, height=3600, app='AI Receptionist Builder'),
    dict(design='Demos.dc.html',"""
g=g.replace("    dict(design='Demos.dc.html',",entry,1)
old="""elif 'Receptionist.dc.html' not in f:"""
new="""elif 'Builder.dc.html' not in f and 'Receptionist.dc.html' in f:
    R2 = '<a href="Receptionist.dc.html" class="nx-foot" style="color: #B7C3BD">AI Receptionist Demo Calls</a></li>'
    assert f.count(R2) == 1, 'receptionist footer link not found'
    open(fp, 'w').write(f.replace(R2, R2 + li + '<a href="Builder.dc.html" class="nx-foot" style="color: #B7C3BD">AI Receptionist Builder</a></li>'))
elif 'Receptionist.dc.html' not in f:"""
assert g.count(old)==1
g=g.replace(old,new,1)
g=g.replace("for f in glob.glob('/home/claude/tools-build/receptionist/out/call-*.mp3'):", "for f in glob.glob('/home/claude/tools-build/receptionist/out/call-*.mp3') + glob.glob('/home/claude/tools-build/greetings/greeting-*.mp3'):",1)
row = '''    {"ready": True, "id": "builder", "eyebrow": "FREE TOOL · 2 MINUTES", "title": "Plan your AI receptionist in two minutes", "desc": "Pick your business, when it should answer, what it should handle and the voice. Get a plain-English blueprint with the greeting, call flow, questions and handoff rules, ready to copy or share.", "cta": "Start my blueprint", "href": "Builder.dc.html", "video": "/assets/builder-video.mp4", "poster": "/assets/builder-video-poster.jpg", "seconds": 29, "date": "2026-12-28", "portrait": False, "ratio": "16/9", "vlabel": "29-second video: a missed evening call, then the real builder"},
'''
k = '    {"ready": True, "id": "missed-calls",'
assert g.count(k) == 1
g = g.replace(k, row + k, 1)
k2 = "    if p['design'] == 'MissedCalls.dc.html':"
assert g.count(k2) == 1
g = g.replace(k2, '''    if p['design'] == 'Builder.dc.html':
        graph.append({"@type": "VideoObject", "@id": url + "#video", "name": "Plan an AI receptionist in two minutes", "description": "A " + BD_SECS + "-second video: a contractor misses an evening call, plans an AI receptionist with the free builder, and the next morning the call has been answered and booked.", "thumbnailUrl": SITE + "/assets/builder-video-poster.jpg", "contentUrl": SITE + "/assets/builder-video.mp4", "uploadDate": "2026-12-28", "duration": "PT" + BD_SECS + "S", "publisher": {"@id": SITE + "/#org"}})
''' + k2, 1)
g += open('/home/claude/tools-build/builder_tail.py').read()
open('/home/claude/tools-build/gen_tools.py','w').write(g)
print('applied')
