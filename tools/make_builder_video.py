# AI receptionist builder video (1280x720, ~27 s): dusk, a call he can't take -> the real builder page being filled in
# (Fola greeting plays) -> next morning he reads the summary and smiles -> end card. Original music bed.
import subprocess, sys, os, shutil, importlib.util, json

W, H, FPS = 1280, 720, 30
B = '/home/claude/tools-build/vid_bd'
LOGO = open('/home/claude/nexora-ai-website/tools/blog/logo.b64').read().strip()
OUT = '/home/claude/tools-build/media'
D = '/mnt/user-data/uploads/Downloads/'
GREET = '/home/claude/tools-build/greetings/greeting-fola.mp3'
ORIGIN = 'http://localhost:8765'
shutil.rmtree(B, ignore_errors=True); os.makedirs(B)
def sh(*a): subprocess.run(a, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS)]
from playwright.sync_api import sync_playwright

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

CURSOR = '<svg xmlns="http://www.w3.org/2000/svg" width="26" height="26" viewBox="0 0 24 24"><path d="M4 2l16 9.5-7 1.6 4.2 7.3-3 1.7-4.2-7.3L5 20z" fill="#fff" stroke="#06090A" stroke-width="1.4" stroke-linejoin="round"/></svg>'

with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    ctx = br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1)
    pg = ctx.new_page(); pg.goto(ORIGIN + '/assets/site.css')
    pg.set_content(page_html(f'<div class="vig"></div>{BADGE}')); pg.wait_for_timeout(500)
    pg.screenshot(path=f'{B}/base.png', omit_background=True)
    caps = {'c1': ('6:40 PM. Another call he can\u2019t take.', 'o'), 'c3': ('7:05 AM. The call was answered and booked.', '')}
    for k, (t, cls) in caps.items():
        pg.set_content(page_html(f'<div class="cap {cls}"><i></i>{t}</div>')); pg.wait_for_timeout(300)
        pg.screenshot(path=f'{B}/{k}.png', omit_background=True)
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
<h1><span class="a" style="animation-delay:.25s">Plan your AI receptionist</span><span class="a m" style="animation-delay:.4s">in two minutes.</span></h1>
<div class="pill a" style="animation-delay:.75s">Try the free builder \u203a</div>
<div class="url a" style="animation-delay:.95s">ai.nexorastudios.me/tools/ai-receptionist-builder</div></div>''', END_CSS))
    pg.wait_for_timeout(600)
    os.makedirs(f'{B}/end')
    for i in range(int(1.8 * FPS)):
        pg.evaluate('t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t * 1000; })', i / FPS)
        pg.screenshot(path=f'{B}/end/{i:04d}.png')
    ctx.close()

    # ---------- act 2: the real builder page
    ctx = br.new_context(viewport={'width': 1040, 'height': 585}, device_scale_factor=1.85)
    ctx.add_init_script("try{localStorage.setItem('nx-consent-v1','denied')}catch(e){}")
    # the greeting is heard from the video's own audio track, not the page
    ctx.add_init_script("HTMLMediaElement.prototype.play = function(){ return Promise.resolve(); };")
    pg = ctx.new_page()
    pg.goto(ORIGIN + '/tools/ai-receptionist-builder/'); pg.wait_for_timeout(2000)
    pg.add_style_tag(content='''[class^=nxa],[class*=" nxa"],#nxa-panel{display:none!important}.nx-in{animation:none!important;opacity:1!important}
#vcap{position:fixed;left:26px;bottom:24px;z-index:99;display:flex;align-items:center;gap:10px;padding:9px 17px 9px 13px;border-radius:999px;background:rgba(6,9,10,.92);border:1px solid rgba(142,240,197,.4);font:600 18px 'Inter Tight',sans-serif;color:#F4F7F5;box-shadow:0 10px 40px rgba(0,0,0,.5)}
#vcap i{width:10px;height:10px;border-radius:50%;background:#8EF0C5;box-shadow:0 0 12px #8EF0C5}
#vcur{position:fixed;z-index:100;left:0;top:0;pointer-events:none;filter:drop-shadow(0 2px 4px rgba(0,0,0,.6))}
html{scroll-behavior:auto!important}''')
    pg.evaluate("svg => { const c = document.createElement('div'); c.id = 'vcur'; c.innerHTML = svg; document.body.appendChild(c); }", CURSOR)
    A2 = f'{B}/a2'; os.makedirs(A2); n = [0]; lst = open(f'{A2}/list.txt', 'w'); clock = [0.0]
    def snap(sec):
        p = f'{A2}/{n[0]:04d}.jpg'; pg.screenshot(path=p, type='jpeg', quality=92); lst.write(f"file '{p}'\nduration {sec:.4f}\n"); n[0] += 1; clock[0] += sec
    def cap(t):
        pg.evaluate("t => { let c = document.getElementById('vcap'); if (!c) { c = document.createElement('div'); c.id = 'vcap'; document.body.appendChild(c); } c.innerHTML = '<i></i>' + t; }", t)
    cur = [700.0, 420.0]
    def put(x, y): pg.evaluate("([x, y]) => { const c = document.getElementById('vcur'); c.style.transform = 'translate(' + x + 'px,' + y + 'px)'; }", [x, y]); cur[0], cur[1] = x, y
    def center(sel):
        return pg.evaluate("s => { const r = document.querySelector(s).getBoundingClientRect(); return [r.left + r.width / 2, r.top + r.height / 2]; }", sel)
    def move(sel, frames=10):
        x1, y1 = center(sel); x0, y0 = cur
        for k in range(1, frames + 1):
            t = k / frames; e = t * t * (3 - 2 * t)
            put(x0 + (x1 - x0) * e, y0 + (y1 - y0) * e); snap(1 / FPS)
    def scroll_to(sel, off, frames=12):
        y0 = pg.evaluate('window.scrollY')
        y1 = pg.evaluate("([s, o]) => document.querySelector(s).getBoundingClientRect().top + window.scrollY - o", [sel, off])
        for k in range(1, frames + 1):
            t = k / frames; e = t * t * (3 - 2 * t)
            pg.evaluate('y => window.scrollTo(0, y)', y0 + (y1 - y0) * e); snap(1 / FPS)
    pg.evaluate("() => window.scrollTo(0, document.getElementById('bd-tool').getBoundingClientRect().top + window.scrollY - 12)"); pg.wait_for_timeout(300)
    put(*cur)
    cap('Plan your AI receptionist in 2 minutes'); snap(0.9)
    move('#bd-name', 12)
    pg.click('#bd-name'); snap(0.15)
    cap('Your business name goes into the greeting')
    for ch in 'Summit Heating & Air':
        pg.keyboard.type(ch); pg.wait_for_timeout(25); snap(1 / 15)
    snap(0.6)
    scroll_to('.bd-step:nth-of-type(3)', 40, 14)
    tx = '.bd-chips .bd-chip:nth-child(6)'
    pg.evaluate("() => document.querySelectorAll('.bd-step')[2].querySelectorAll('.bd-chip')[5].id = 'v-text'")
    cap('Pick what it should handle'); move('#v-text', 12)
    pg.click('#v-text'); pg.wait_for_timeout(120); snap(0.8)
    scroll_to('.bd-voices', 90, 14)
    pg.evaluate("() => document.querySelector('.bd-vplay').id = 'v-play'")
    cap('Hear the voice your callers will hear'); move('#v-play', 12)
    pg.click('#v-play'); pg.wait_for_timeout(120)
    G0 = clock[0]
    GD = dur(GREET)
    snap(GD + 0.25)
    pg.evaluate("() => document.querySelector('.bd-vplay').click()"); pg.wait_for_timeout(100)
    cap('Get a ready-to-use blueprint')
    pg.evaluate("() => document.querySelector('.mc-sticky .bd-quote').id = 'v-quote'")
    scroll_to('#bd-tool', 12, 16)
    move('#v-quote', 12); snap(1.3)
    pg.evaluate("() => { const b = [...document.querySelectorAll('.mc-res .mc-share')][0]; b.id = 'v-copy'; }")
    scroll_to('.mc-res .mc-share', 300, 16)
    move('#v-copy', 10)
    pg.evaluate("() => { const o = navigator.clipboard; try { Object.defineProperty(navigator, 'clipboard', { value: { writeText: () => Promise.resolve() } }); } catch (e) {} }")
    pg.click('#v-copy'); pg.wait_for_timeout(150); snap(1.4)
    lst.write(f"file '{A2}/{n[0]-1:04d}.jpg'\n"); lst.close()
    br.close()
print('act2 seconds', round(clock[0], 2), 'greeting at', round(G0, 2))

# ---------- Flow shots
def shot(src, ss, d, out, push=True):
    vf = f"scale=1356:763:flags=lanczos,crop=1280:720:x='(iw-1280)*t/{d}':y='(ih-720)/2',fps={FPS},format=yuv420p" if push else f'scale={W}:{H},fps={FPS},format=yuv420p'
    sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(ss), '-t', str(d), '-i', src, '-vf', vf, '-af', 'aresample=44100', *ENC, '-c:a', 'aac', '-b:a', '160k', out)
shot(D + 'Technician_loads_toolbox_into_van_7e8707c8.mp4', 0.4, 4.4, f'{B}/sA.mp4')
shot(D + 'Man_smiling_reading_phone_message_2059d084.mp4', 1.6, 5.6, f'{B}/sC.mp4')
def with_cap(src, d, capimg, out):
    sh('ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-loop', '1', '-t', str(d), '-i', f'{B}/base.png', '-loop', '1', '-t', str(d), '-i', capimg,
       '-filter_complex', f"[0:v]format=yuva420p[v];[1]format=rgba[b];[v][b]overlay[v0];[2]format=rgba,fade=in:st=0.35:d=0.3:alpha=1,fade=out:st={d-0.5}:d=0.3:alpha=1[k];[v0][k]overlay=shortest=1[v1]",
       '-map', '[v1]', '-map', '0:a', '-t', str(d), *ENC, '-c:a', 'aac', '-b:a', '160k', out)
with_cap(f'{B}/sA.mp4', 4.4, f'{B}/c1.png', f'{B}/act1.mp4')
with_cap(f'{B}/sC.mp4', 5.6, f'{B}/c3.png', f'{B}/act3.mp4')
# act 2: page frames + the greeting at the moment the play button is pressed
sh('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/a2/list.txt', '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p', *ENC[:-2], f'{B}/a2v.mp4')
a2 = dur(f'{B}/a2v.mp4')
ms = int(G0 * 1000)
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', GREET, '-filter_complex', f"[0:a]aresample=44100,adelay={ms}|{ms},apad=whole_dur={a2},atrim=0:{a2}[a]", '-map', '[a]', '-ac', '1', '-c:a', 'aac', '-b:a', '160k', f'{B}/a2a.m4a')
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/a2v.mp4', '-i', f'{B}/a2a.m4a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', f'{B}/act2.mp4')
# act 4: end card
sh('ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{B}/end/%04d.png', '-vf', 'tpad=stop_mode=clone:stop_duration=2.6,format=yuv420p', *ENC[:-2], f'{B}/act4.mp4')

a1, a2, a3, a4 = (dur(f'{B}/act{i}.mp4') for i in (1, 2, 3, 4))
X = 0.45
T = a1 + a2 + a3 + a4 - 3 * X
spec = importlib.util.spec_from_file_location('mr', '/home/claude/nexora-ai-website/tools/social/reel/make_reel.py')
mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
mr.music(f'{B}/music.wav', T + 0.5)
o1 = a1 - X; o2 = o1 + a2 - X; o3 = o2 + a3 - X
g0 = o1 + G0; g1 = g0 + dur(GREET) + 0.2
tmp = f'{OUT}/builder-video.tmp.mp4'
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/act1.mp4', '-i', f'{B}/act2.mp4', '-i', f'{B}/act3.mp4', '-i', f'{B}/act4.mp4', '-i', f'{B}/music.wav',
   '-f', 'lavfi', '-t', str(a4), '-i', 'anullsrc=r=44100:cl=stereo',
   '-filter_complex',
   f"[0:v][1:v]xfade=transition=fade:duration={X}:offset={o1}[x1];[x1][2:v]xfade=transition=fade:duration={X}:offset={o2}[x2];[x2][3:v]xfade=transition=fade:duration={X}:offset={o3},format=yuv420p[v];"
   f"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.7[s1];[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=1.5[s2];[2:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.6[s3];[5:a]aformat=sample_rates=44100:channel_layouts=stereo[s4];"
   f"[s1][s2]acrossfade=d={X}[y1];[y1][s3]acrossfade=d={X}[y2];[y2][s4]acrossfade=d={X},atrim=0:{T}[fx];"
   f"[4:a]atrim=0:{T},volume='if(between(t,{g0-0.3},{g1}),0.12,if(lt(t,{o1}),0.45,0.8))':eval=frame,afade=out:st={T-2}:d=2[mu];[fx][mu]amix=inputs=2:duration=longest:normalize=0,atrim=0:{T}[a]",
   '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-t', str(T), tmp)
os.replace(tmp, f'{OUT}/builder-video.mp4')
sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(o1 + 3.45), '-i', f'{OUT}/builder-video.mp4', '-frames:v', '1', '-q:v', '3', f'{OUT}/builder-video-poster.jpg')
print(json.dumps({'act1': a1, 'act2': a2, 'act3': a3, 'act4': a4, 'total': round(T, 2), 'greeting_at': round(g0, 2), 'kb': os.path.getsize(f'{OUT}/builder-video.mp4') // 1024}))
