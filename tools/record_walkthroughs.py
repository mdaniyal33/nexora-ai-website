# Records short walkthrough videos of the two calculators being used on the built site (frames -> MP4).
import subprocess, sys, time, os, shutil
from playwright.sync_api import sync_playwright

OUT = '/home/claude/tools-build/media'
FR = '/home/claude/tools-build/frames'
os.makedirs(OUT, exist_ok=True)
srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8766', '-d', '/home/claude/tools-build/out'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
FPS = 30

CSS = """
.sc-host[data-sc-name=Header], [class^=nxa], [class*=' nxa'], #nxa-panel {display:none!important}
.tc-panel{box-shadow:none!important}
.nx-in{animation:none!important;opacity:1!important}
#rec-cap{position:fixed;left:50%;bottom:34px;transform:translateX(-50%);padding:12px 22px;border-radius:999px;background:rgba(6,9,10,.92);border:1px solid rgba(142,240,197,.45);color:#F4F7F5;font:600 22px Inter,system-ui,sans-serif;z-index:99;white-space:nowrap}
#rec-cap b{color:#8EF0C5}
.rec-hi{outline:3px solid #FF8A5C!important;outline-offset:-3px;border-radius:18px;transition:none}
"""


def record(name, path, steps):
    d = os.path.join(FR, name)
    shutil.rmtree(d, ignore_errors=True); os.makedirs(d)
    n = [0]
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        ctx = br.new_context(viewport={'width': 1440, 'height': 900}, device_scale_factor=1)
        ctx.add_init_script("try{localStorage.setItem('nx-consent-v1','denied')}catch(e){}")
        pg = ctx.new_page()
        pg.goto('http://127.0.0.1:8766' + path); pg.wait_for_timeout(1500)
        pg.add_style_tag(content=CSS)
        pg.wait_for_timeout(300)
        comp = ctx.new_page(); comp.set_viewport_size({'width': 1280, 'height': 800})
        comp.goto('http://127.0.0.1:8766/assets/site.css')
        comp.set_content(COMP); comp.wait_for_timeout(600)
        state = {'cap': ''}

        def snap(sec):
            import base64
            img = 'data:image/png;base64,' + base64.b64encode(pg.locator('.tc-panel').screenshot(type='png')).decode()
            comp.evaluate('([i, c]) => { document.getElementById("p").src = i; document.getElementById("c").innerHTML = c; }', [img, state['cap']])
            comp.wait_for_function('() => document.getElementById("p").complete')
            p = os.path.join(d, f'{n[0]:04d}.jpg'); comp.screenshot(path=p, type='jpeg', quality=92)
            with open(os.path.join(d, 'list.txt'), 'a') as f:
                f.write(f"file '{p}'\nduration {sec}\n")
            n[0] += 1

        def cap(html):
            state['cap'] = html

        def hi(sel):
            pg.evaluate("s => { document.querySelectorAll('.rec-hi').forEach(e => e.classList.remove('rec-hi')); if (s) { const e = document.querySelector(s); if (e) e.classList.add('rec-hi'); } }", sel)

        def type_into(sel, text):
            pg.click(sel); pg.fill(sel, ''); snap(0.25)
            for i in range(len(text)):
                pg.fill(sel, text[:i + 1]); snap(0.16)

        for st in steps:
            kind = st[0]
            if kind == 'cap': cap(st[1])
            elif kind == 'hold': snap(st[1])
            elif kind == 'type': type_into(st[1], st[2])
            elif kind == 'select': pg.select_option(st[1], st[2]); snap(0.6)
            elif kind == 'hi': hi(st[1])
        snap(0.04)
        br.close()
    tmp = os.path.join(OUT, name + '.tmp.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(d, 'list.txt'),
                    '-vf', f'scale=1440:900:flags=lanczos,fps={FPS},format=yuv420p,scale=1280:800',
                    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24', '-movflags', '+faststart', '-an', tmp], check=True)
    os.replace(tmp, os.path.join(OUT, name + '.mp4'))
    last = sorted(f for f in os.listdir(d) if f.endswith('.jpg'))[-1]
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', os.path.join(d, last), '-vf', 'scale=1280:800', '-q:v', '4', os.path.join(OUT, name + '-poster.jpg')], check=True)


COMP = '''<!doctype html><html><head><base href="http://127.0.0.1:8766/"><link rel="stylesheet" href="/assets/site.css"><style>
html,body{margin:0;width:1280px;height:800px;overflow:hidden;background:#06090A;font-family:Inter,system-ui,sans-serif;color:#F4F7F5}
.bg{position:absolute;inset:0;background:radial-gradient(circle at 78% 40%,rgba(20,82,58,.55),rgba(6,9,10,0) 55%),radial-gradient(circle at 5% 95%,rgba(255,106,43,.10),rgba(6,9,10,0) 45%)}
.l{position:absolute;left:72px;top:0;bottom:0;width:560px;display:flex;flex-direction:column;justify-content:center}
.k{font-family:'JetBrains Mono',monospace;font-size:15px;letter-spacing:.16em;color:#8EF0C5;display:flex;align-items:center;gap:10px}
.k i{width:8px;height:8px;border-radius:50%;background:#8EF0C5}
#c{margin-top:22px;font-family:'Inter Tight',sans-serif;font-weight:700;font-size:54px;line-height:1.05;letter-spacing:-.04em}
#c b{display:block;color:#8EF0C5;font-weight:700}
.brand{position:absolute;left:72px;bottom:48px;font-family:'Inter Tight',sans-serif;font-weight:600;font-size:20px;color:#C3D0CA}
.brand span{color:#8EF0C5}
.r{position:absolute;right:56px;top:20px;bottom:20px;width:560px;display:flex;align-items:center;justify-content:center}
#p{max-width:560px;max-height:760px;border-radius:24px;box-shadow:0 40px 90px rgba(0,0,0,.6)}
</style></head><body><div class="bg"></div><div class="l"><div class="k"><i></i>FREE TOOL · REAL CALCULATOR</div><div id="c"></div></div>
<div class="brand">Nexora <span>Studios</span> · ai.nexorastudios.me</div><div class="r"><img id="p" alt=""></div></body></html>'''

try:
    record('missed-call-walkthrough', '/tools/missed-call-calculator/', [
        ('cap', 'A real calculator. <b>Results update as you type.</b>'), ('hold', 1.6),
        ('cap', 'Calls per week: <b>120</b>'), ('type', '#tc-calls', '120'), ('hold', 0.8),
        ('cap', 'Calls nobody answers: <b>25%</b>'), ('type', '#tc-miss', '25'), ('hold', 0.8),
        ('cap', 'What a new customer is worth: <b>$450</b>'), ('type', '#tc-value', '450'), ('hold', 0.8),
        ('hi', '[aria-live=polite]'), ('cap', 'Revenue at risk, <b>per month and per year</b>'), ('hold', 2.6),
        ('hi', ''), ('cap', 'Try it free with <b>your own numbers.</b>'), ('hold', 1.8),
    ])
    record('roi-walkthrough', '/tools/ai-roi-calculator/', [
        ('cap', 'Is automating a task <b>worth it?</b>'), ('hold', 1.6),
        ('cap', 'Pick the task'), ('select', '#tc-task', 'leads'), ('hold', 0.6),
        ('cap', 'Hours it takes each week: <b>12</b>'), ('type', '#tc-hours', '12'), ('hold', 0.8),
        ('cap', 'Hourly cost of that time: <b>$30</b>'), ('type', '#tc-rate', '30'), ('hold', 0.8),
        ('cap', 'Setup cost: <b>$2,000</b>'), ('type', '#tc-setup', '2000'), ('hold', 0.8),
        ('hi', '[aria-live=polite]'), ('cap', 'Yearly savings and <b>payback period</b>'), ('hold', 2.6),
        ('hi', ''), ('cap', 'Try it free with <b>your own numbers.</b>'), ('hold', 1.8),
    ])
finally:
    srv.terminate()
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)) // 1024, 'KB')
