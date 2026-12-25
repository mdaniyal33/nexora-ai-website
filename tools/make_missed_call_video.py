# Missed-call calculator video (1280x720, ~24 s): cinematic opening -> live calculator -> end card, with original music.
import subprocess, sys, os, time, shutil, base64, importlib.util, json
from playwright.sync_api import sync_playwright

W, H, FPS = 1280, 720, 30
B = '/home/claude/tools-build/vid'
REEL = '/home/claude/nexora-ai-website/tools/social/assets/Nexora AI receptionist reel.mp4'
LOGO = open('/home/claude/nexora-ai-website/tools/blog/logo.b64').read().strip()
OUT = '/home/claude/tools-build/media'
shutil.rmtree(B, ignore_errors=True); os.makedirs(B)
def sh(*a): subprocess.run(a, check=True)

srv = subprocess.Popen([sys.executable, '-m', 'http.server', '8770', '-d', '/home/claude/tools-build/out'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
ORIGIN = 'http://127.0.0.1:8770'

OVL_CSS = '''html,body{margin:0;width:1280px;height:720px;background:transparent;overflow:hidden;font-family:Inter,system-ui,sans-serif;color:#F4F7F5}
.badge{position:absolute;right:28px;top:26px;display:flex;align-items:center;gap:10px;padding:7px 14px 7px 8px;border-radius:999px;background:rgba(6,9,10,.62);border:1px solid rgba(142,240,197,.28);font-family:'Inter Tight',sans-serif;font-weight:600;font-size:17px}
.badge img{width:30px;height:30px;border-radius:50%}.badge b{color:#8EF0C5;font-weight:600}
.cap{position:absolute;left:40px;bottom:40px;display:flex;align-items:center;gap:14px;padding:14px 24px 14px 20px;border-radius:999px;background:rgba(6,9,10,.72);border:1px solid rgba(142,240,197,.3);font-family:'Inter Tight',sans-serif;font-weight:600;font-size:30px;letter-spacing:-.01em;box-shadow:0 10px 40px rgba(0,0,0,.35)}
.cap i{width:12px;height:12px;border-radius:50%;background:#8EF0C5;box-shadow:0 0 14px #8EF0C5}
.cap.o i{background:#FF8A5C;box-shadow:0 0 14px #FF8A5C}
.vig{position:absolute;inset:0;background:linear-gradient(0deg,rgba(6,9,10,.55),rgba(6,9,10,0) 38%),linear-gradient(180deg,rgba(6,9,10,.35),rgba(6,9,10,0) 22%)}'''
BADGE = f'<div class="badge"><img src="data:image/png;base64,{LOGO}"><span>Nexora <b>Studios</b></span></div>'

def page_html(body, css=OVL_CSS):
    return f'<!doctype html><html><head><base href="{ORIGIN}/"><link rel="stylesheet" href="/assets/site.css"><style>{css}</style></head><body>{body}</body></html>'

try:
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
        # ---------- overlays for act 1 (transparent PNGs)
        ctx = br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1)
        pg = ctx.new_page()
        caps = {'c1': ('The shop is closed for the night.', ''), 'c2': ('A new customer calls…', ''), 'c3': ('…and nobody picks up.', 'o'), 'c4': ('So she calls someone else.', 'o')}
        pg.goto(ORIGIN + '/assets/site.css')
        pg.set_content(page_html(f'<div class="vig"></div>{BADGE}')); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{B}/base.png', omit_background=True)
        for k, (t, cls) in caps.items():
            pg.set_content(page_html(f'<div class="cap {cls}"><i></i>{t}</div>')); pg.wait_for_timeout(300)
            pg.screenshot(path=f'{B}/{k}.png', omit_background=True)

        # ---------- act 3: end card frames
        END_CSS = OVL_CSS + '''body{background:#06090A}
.bg{position:absolute;inset:0;background:radial-gradient(60% 70% at 85% 20%,rgba(20,82,58,.6),rgba(6,9,10,0) 60%),radial-gradient(50% 60% at 5% 100%,rgba(255,106,43,.16),rgba(6,9,10,0) 60%)}
.grid{position:absolute;inset:0;background-image:linear-gradient(rgba(142,240,197,.05) 1px,transparent 1px),linear-gradient(90deg,rgba(142,240,197,.05) 1px,transparent 1px);background-size:48px 48px}
.w{position:absolute;left:96px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center}
.lg{display:flex;align-items:center;gap:14px;font-family:'Inter Tight',sans-serif;font-weight:600;font-size:26px}.lg img{width:52px;height:52px;border-radius:50%}.lg b{color:#8EF0C5;font-weight:600}
h1{margin:34px 0 0;font-family:'Inter Tight',sans-serif;font-weight:700;font-size:78px;line-height:1;letter-spacing:-.045em}
h1 span{display:block}.m{background:linear-gradient(90deg,#8EF0C5,#C9F7E2 55%,#FF8A5C);-webkit-background-clip:text;background-clip:text;color:transparent}
.pill{display:inline-flex;align-self:flex-start;margin-top:38px;padding:16px 30px;border-radius:999px;background:#8EF0C5;color:#06090A;font-family:'Inter Tight',sans-serif;font-weight:700;font-size:26px}
.url{margin-top:22px;font-family:'JetBrains Mono',monospace;font-size:18px;color:#98A6A0}
.a{opacity:0;transform:translateY(22px);animation:up .7s cubic-bezier(.2,.8,.2,1) forwards;animation-play-state:paused}
@keyframes up{to{opacity:1;transform:none}}'''
        pg.set_content(page_html(f'''<div class="bg"></div><div class="grid"></div><div class="w">
<div class="lg a" style="animation-delay:0s"><img src="data:image/png;base64,{LOGO}"><span>Nexora <b>Studios</b></span></div>
<h1><span class="a" style="animation-delay:.25s">What are missed calls</span><span class="a m" style="animation-delay:.4s">costing you?</span></h1>
<div class="pill a" style="animation-delay:.75s">Try it free ›</div>
<div class="url a" style="animation-delay:.95s">ai.nexorastudios.me/tools/missed-call-calculator</div></div>''', END_CSS))
        pg.wait_for_timeout(600)
        os.makedirs(f'{B}/end')
        for i in range(int(1.8 * FPS)):
            t = i / FPS
            pg.evaluate('t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t * 1000; })', t)
            pg.screenshot(path=f'{B}/end/{i:04d}.png')
        ctx.close()

        # ---------- act 2: live calculator, recorded frame by frame
        ctx = br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1.5)
        ctx.add_init_script("try{localStorage.setItem('nx-consent-v1','denied')}catch(e){}")
        pg = ctx.new_page()
        pg.goto(ORIGIN + '/tools/missed-call-calculator/'); pg.wait_for_timeout(1800)
        pg.add_style_tag(content='''[class^=nxa],[class*=" nxa"],#nxa-panel{display:none!important}.nx-in{animation:none!important;opacity:1!important}
#vcap{position:fixed;left:32px;bottom:30px;z-index:99;display:flex;align-items:center;gap:12px;padding:11px 20px 11px 16px;border-radius:999px;background:rgba(6,9,10,.9);border:1px solid rgba(142,240,197,.4);font:600 21px 'Inter Tight',sans-serif;color:#F4F7F5;box-shadow:0 10px 40px rgba(0,0,0,.5)}
#vcap i{width:10px;height:10px;border-radius:50%;background:#8EF0C5;box-shadow:0 0 12px #8EF0C5}
.vhi{outline:3px solid #FF8A5C!important;outline-offset:3px}
.mc-sticky{position:static!important}''')
        pg.evaluate("() => { const c = document.querySelector('.mc-grid2'); window.scrollTo(0, c.getBoundingClientRect().top + window.scrollY - 18); }")
        pg.wait_for_timeout(400)
        A2 = f'{B}/a2'; os.makedirs(A2); n = [0]; lst = open(f'{A2}/list.txt', 'w')
        def snap(sec):
            p = f'{A2}/{n[0]:04d}.jpg'; pg.screenshot(path=p, type='jpeg', quality=93); lst.write(f"file '{p}'\nduration {sec:.4f}\n"); n[0] += 1
        def cap(t):
            pg.evaluate("t => { let c = document.getElementById('vcap'); if (!c) { c = document.createElement('div'); c.id = 'vcap'; document.body.appendChild(c); } c.innerHTML = '<i></i>' + t; }", t)
        def ind(v): pg.select_option('#mc-ind', v); pg.wait_for_timeout(120)
        def slide(sel, a, b, sec):
            k = int(sec * FPS)
            for i in range(k + 1):
                x = a + (b - a) * (0.5 - 0.5 * __import__('math').cos(__import__('math').pi * i / k))
                pg.evaluate("([s, v]) => { const e = document.querySelector(s); e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }", [sel, str(round(x))])
                snap(1 / FPS)
        cap('Pick your type of business'); snap(1.3)
        ind('legal'); snap(1.4)
        ind('dental'); snap(1.4)
        ind('realestate'); snap(1.3)
        ind('home'); cap('Move the sliders to match yours'); snap(0.8)
        slide('#mc-miss', 22, 35, 2.0); snap(0.5)
        slide('#mc-calls', 70, 120, 1.6); snap(0.3)
        pg.evaluate("document.querySelector('.mc-res').classList.add('vhi')"); cap('See what missed calls could cost you each year'); snap(2.6)
        lst.write(f"file '{A2}/{n[0]-1:04d}.jpg'\n"); lst.close()
        br.close()
finally:
    srv.terminate()

# ---------- encode act 1: four Flow shots (16:9, with their own sound), slow drift, crossfaded, with overlays
D = '/mnt/user-data/uploads/Downloads/'
shots = [(D + 'Woman_locking_flower_shop_door_d7d285c7.mp4', 1.4, 2.8),
         (D + 'Woman_holding_ringing_smartphone_d6969dd6.mp4', 0.3, 3.0),
         (D + 'Smartphone_ringing_on_shop_counter_1d2f214c.mp4', 2.2, 2.7),
         (D + 'Woman_holding_ringing_smartphone_d6969dd6.mp4', 4.9, 2.6)]
for i, (src, ss, d) in enumerate(shots):
    sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(ss), '-t', str(d), '-i', src,
       '-vf', f"scale=1356:763:flags=lanczos,crop=1280:720:x='(iw-1280)*t/{d}':y='(ih-720)/2',fps={FPS},format=yuv420p",
       '-af', 'volume=8dB,aresample=44100', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-c:a', 'aac', '-b:a', '160k', f'{B}/s{i}.mp4')
XF = 0.4
ds = [s[2] for s in shots]
offs = []; acc = 0
for i in range(1, len(ds)):
    acc += ds[i - 1] - (XF if i > 1 else 0); offs.append(acc - XF)
A1 = sum(ds) - XF * (len(ds) - 1)
caps_t = []
starts = [0] + offs
for i in range(len(ds)):
    st = starts[i] + (0.25 if i == 0 else XF + 0.05); en = (offs[i] + 0.05) if i < len(offs) else A1 - 0.15
    caps_t.append((st, en))
fc = ''
prev = '0:v'; prevA = '0:a'
for i, o in enumerate(offs):
    fc += f"[{prev}][{i+1}:v]xfade=transition=fade:duration={XF}:offset={o}[x{i}];[{prevA}][{i+1}:a]acrossfade=d={XF}[ax{i}];"
    prev = f'x{i}'; prevA = f'ax{i}'
fc += f"[{prev}]format=yuva420p[v];[4]format=rgba[b];[v][b]overlay=0:0[v0];"
for i, (a, b) in enumerate(caps_t):
    fc += f"[{5+i}]format=rgba,fade=in:st={a}:d=0.3:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[c{i}];[v{i}][c{i}]overlay=0:0:shortest=1[v{i+1}];"
fc = fc.rstrip(';')
sh('ffmpeg', '-y', '-loglevel', 'error', *sum([['-i', f'{B}/s{i}.mp4'] for i in range(4)], []),
   '-loop', '1', '-t', str(A1), '-i', f'{B}/base.png', *sum([['-loop', '1', '-t', str(A1), '-i', f'{B}/c{i+1}.png'] for i in range(4)], []),
   '-filter_complex', fc, '-map', '[v4]', '-map', f'[{prevA}]', '-t', str(A1), '-r', str(FPS), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p',
   '-c:a', 'aac', '-b:a', '160k', f'{B}/act1.mp4')

# ---------- encode act 2 and act 3
sh('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/a2/list.txt',
   '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', f'{B}/act2.mp4')
sh('ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{B}/end/%04d.png', '-vf', f'tpad=stop_mode=clone:stop_duration=3.2,format=yuv420p',
   '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', f'{B}/act3.mp4')

def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
a1, a2, a3 = dur(f'{B}/act1.mp4'), dur(f'{B}/act2.mp4'), dur(f'{B}/act3.mp4')
X2 = 0.5
T = a1 + a2 + a3 - 2 * X2

# ---------- music: the original ambient bed from the reel tool (no licensing issues)
spec = importlib.util.spec_from_file_location('mr', '/home/claude/nexora-ai-website/tools/social/reel/make_reel.py')
mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
mr.music(f'{B}/music.wav', T + 0.5)

tmp = f'{OUT}/missed-call-video.tmp.mp4'
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/act1.mp4', '-i', f'{B}/act2.mp4', '-i', f'{B}/act3.mp4', '-i', f'{B}/music.wav',
   '-filter_complex', f"[0:v][1:v]xfade=transition=fade:duration={X2}:offset={a1-X2}[x];[x][2:v]xfade=transition=fade:duration={X2}:offset={a1+a2-2*X2},format=yuv420p[v];"
   f"[0:a]afade=out:st={a1-X2-0.6}:d=1.1,apad=whole_dur={T}[fx];[3:a]atrim=0:{T},volume='if(lt(t,{a1-0.8}),0.35,0.8)':eval=frame,afade=out:st={T-2}:d=2[mu];[fx][mu]amix=inputs=2:duration=longest:normalize=0,atrim=0:{T}[a]",
   '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-t', str(T), tmp)
os.replace(tmp, f'{OUT}/missed-call-video.mp4')
sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.4', '-i', f'{OUT}/missed-call-video.mp4', '-frames:v', '1', '-q:v', '3', f'{OUT}/missed-call-video-poster.jpg')
print(json.dumps({'act1': a1, 'act2': a2, 'act3': a3, 'total': T, 'kb': os.path.getsize(f'{OUT}/missed-call-video.mp4') // 1024}))
