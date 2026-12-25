# AI receptionist demo video (1280x720, ~30 s): night burst pipe -> closed office phone rings -> the real demo page answering
# (with the plumber call's own audio) -> next morning the plumber arrives -> end card. Original music bed.
import subprocess, sys, os, time, shutil, importlib.util, json, math
from playwright.sync_api import sync_playwright

W, H, FPS = 1280, 720, 30
B = '/home/claude/tools-build/vid_rc'
LOGO = open('/home/claude/nexora-ai-website/tools/blog/logo.b64').read().strip()
OUT = '/home/claude/tools-build/media'
D = '/mnt/user-data/uploads/Downloads/'
CALL = '/home/claude/tools-build/receptionist/out/call-plumber.mp3'
META = json.load(open('/home/claude/tools-build/receptionist/out/meta.json'))['plumber']
shutil.rmtree(B, ignore_errors=True); os.makedirs(B)
def sh(*a): subprocess.run(a, check=True)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).decode())
ENC = ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', str(FPS)]

srv = subprocess.Popen([sys.executable, '-m', 'RangeHTTPServer', '8775'], cwd='/home/claude/tools-build/out', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1.2)
ORIGIN = 'http://127.0.0.1:8775'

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
        ctx = br.new_context(viewport={'width': W, 'height': H}, device_scale_factor=1)
        pg = ctx.new_page(); pg.goto(ORIGIN + '/assets/site.css')
        pg.set_content(page_html(f'<div class="vig"></div>{BADGE}')); pg.wait_for_timeout(500)
        pg.screenshot(path=f'{B}/base.png', omit_background=True)
        caps = {'c1': ('9:47 PM. A pipe just burst.', 'o'), 'c2': ("The plumber's office closed hours ago.", ''), 'c3': ('7:00 AM. Booked and on the way.', '')}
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
<h1><span class="a" style="animation-delay:.25s">Every call answered,</span><span class="a m" style="animation-delay:.4s">even after hours.</span></h1>
<div class="pill a" style="animation-delay:.75s">Hear the demo calls ›</div>
<div class="url a" style="animation-delay:.95s">ai.nexorastudios.me/tools/ai-receptionist-demo</div></div>''', END_CSS))
        pg.wait_for_timeout(600)
        os.makedirs(f'{B}/end')
        for i in range(int(1.8 * FPS)):
            pg.evaluate('t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t * 1000; })', i / FPS)
            pg.screenshot(path=f'{B}/end/{i:04d}.png')
        ctx.close()

        # ---------- act 2: the real demo page, driven through the call timeline
        ctx = br.new_context(viewport={'width': 1040, 'height': 585}, device_scale_factor=1.85)
        ctx.add_init_script("try{localStorage.setItem('nx-consent-v1','denied')}catch(e){}")
        pg = ctx.new_page()
        pg.goto(ORIGIN + '/tools/ai-receptionist-demo/'); pg.wait_for_timeout(1800)
        pg.add_style_tag(content='''[class^=nxa],[class*=" nxa"],#nxa-panel{display:none!important}.nx-in{animation:none!important;opacity:1!important}
#vcap{position:fixed;left:26px;bottom:24px;z-index:99;display:flex;align-items:center;gap:10px;padding:9px 17px 9px 13px;border-radius:999px;background:rgba(6,9,10,.92);border:1px solid rgba(142,240,197,.4);font:600 18px 'Inter Tight',sans-serif;color:#F4F7F5;box-shadow:0 10px 40px rgba(0,0,0,.5)}
#vcap i{width:10px;height:10px;border-radius:50%;background:#8EF0C5;box-shadow:0 0 12px #8EF0C5}
.rc-tx{scroll-behavior:auto!important}.rc-new{animation:none!important}''')
        pg.evaluate("() => { const a = document.getElementById('rc-audio'); a.preload = 'auto'; a.load(); }")
        pg.wait_for_function("() => document.getElementById('rc-audio').readyState >= 1", timeout=15000)
        def scroll_to(sel, off):
            pg.evaluate("([s, o]) => { const c = document.querySelector(s); window.scrollTo(0, c.getBoundingClientRect().top + window.scrollY - o); }", [sel, off])
        scroll_to('#rc-demo-h', 14); pg.wait_for_timeout(300)
        A2 = f'{B}/a2'; os.makedirs(A2); n = [0]; lst = open(f'{A2}/list.txt', 'w')
        def snap(sec):
            p = f'{A2}/{n[0]:04d}.jpg'; pg.screenshot(path=p, type='jpeg', quality=92); lst.write(f"file '{p}'\nduration {sec:.4f}\n"); n[0] += 1
        def cap(t):
            pg.evaluate("t => { let c = document.getElementById('vcap'); if (!c) { c = document.createElement('div'); c.id = 'vcap'; document.body.appendChild(c); } c.innerHTML = '<i></i>' + t; }", t)
        def seek(t):
            pg.evaluate("t => new Promise(r => { const a = document.getElementById('rc-audio'); const done = () => { a.removeEventListener('seeked', done); a.dispatchEvent(new Event('timeupdate')); r(); }; a.addEventListener('seeked', done); a.currentTime = t; setTimeout(done, 1500); })", t)
            pg.wait_for_timeout(40)
        STEP = 1 / 15
        cap('An AI receptionist picks up, day or night')
        snap(0.6)
        pg.evaluate("() => document.getElementById('rc-audio').dispatchEvent(new Event('play'))")
        S1, E1 = 1.2, 13.6   # ring -> greeting -> caller -> shut-off advice
        t = S1
        while t < E1:
            if abs(t - 7.0) < STEP / 2: cap('It listens, and fills in the details as it goes')
            seek(t); snap(STEP); t += STEP
        # jump: the booking line, with the panels in view
        bk = META['starts'][10]
        cap('It books the job and texts the owner')
        S2 = bk; E2 = bk + 3.4
        t = S2
        while t < E2:
            seek(t); snap(STEP); t += STEP
        seek(META['dur'] - 0.02)
        pg.evaluate("() => document.getElementById('rc-audio').dispatchEvent(new Event('ended'))"); pg.wait_for_timeout(200)
        snap(0.5)
        for k in range(1, 10):
            pg.evaluate("y => window.scrollTo(0, y)", pg.evaluate("window.scrollY") + 21); snap(1 / 30)
        snap(1.6)
        lst.write(f"file '{A2}/{n[0]-1:04d}.jpg'\n"); lst.close()
        A2_AUDIO = [(S1, E1), (S2, E2)]
        br.close()
finally:
    srv.terminate()

# ---------- encode the Flow shots (with their own sound, quieter)
def shot(src, ss, d, out, push=True):
    vf = f"scale=1356:763:flags=lanczos,crop=1280:720:x='(iw-1280)*t/{d}':y='(ih-720)/2',fps={FPS},format=yuv420p" if push else f'scale={W}:{H},fps={FPS},format=yuv420p'
    sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', str(ss), '-t', str(d), '-i', src, '-vf', vf, '-af', 'volume=2dB,aresample=44100', *ENC, '-c:a', 'aac', '-b:a', '160k', out)
shot(D + 'Man_fixing_leaking_pipe_0acb31ec.mp4', 0.3, 4.4, f'{B}/sA.mp4')
shot(D + 'Smartphone_ringing_on_office_desk_3c606fda.mp4', 2.4, 3.6, f'{B}/sB.mp4')
shot(D + 'Homeowner_greeting_plumber_at_door_d705937c.mp4', 0.6, 5.6, f'{B}/sC.mp4')
XF = 0.4
# act 1: A + B crossfaded, overlays + captions
a1 = 4.4 + 3.6 - XF
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/sA.mp4', '-i', f'{B}/sB.mp4', '-loop', '1', '-t', str(a1), '-i', f'{B}/base.png',
   '-loop', '1', '-t', str(a1), '-i', f'{B}/c1.png', '-loop', '1', '-t', str(a1), '-i', f'{B}/c2.png',
   '-filter_complex', f"[0:v][1:v]xfade=transition=fade:duration={XF}:offset={4.4-XF}[x];[0:a][1:a]acrossfade=d={XF}[a];"
   f"[x]format=yuva420p[v];[2]format=rgba[b];[v][b]overlay[v0];"
   f"[3]format=rgba,fade=in:st=0.25:d=0.3:alpha=1,fade=out:st={4.4-0.35}:d=0.3:alpha=1[k1];[v0][k1]overlay[v1];"
   f"[4]format=rgba,fade=in:st={4.4-XF+0.05}:d=0.3:alpha=1,fade=out:st={a1-0.45}:d=0.3:alpha=1[k2];[v1][k2]overlay=shortest=1[v2]",
   '-map', '[v2]', '-map', '[a]', '-t', str(a1), *ENC, '-c:a', 'aac', '-b:a', '160k', f'{B}/act1.mp4')
# act 2: page frames + the call audio for the same moments
sh('ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{B}/a2/list.txt', '-vf', f'scale={W}:{H}:flags=lanczos,fps={FPS},format=yuv420p', *ENC[:-2], f'{B}/a2v.mp4')
a2 = dur(f'{B}/a2v.mp4')
(s1, e1), (s2, e2) = A2_AUDIO
pre = 0.6
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', CALL, '-filter_complex',
   f"[0:a]atrim={s1}:{e1},asetpts=PTS-STARTPTS,afade=out:st={e1-s1-0.25}:d=0.25[p];[0:a]atrim={s2}:{e2},asetpts=PTS-STARTPTS,afade=in:d=0.15,afade=out:st={e2-s2-0.3}:d=0.3[q];"
   f"anullsrc=r=44100:cl=mono,atrim=0:{pre}[z];[z][p][q]concat=n=3:v=0:a=1,aresample=44100,apad=whole_dur={a2},atrim=0:{a2}[a]",
   '-map', '[a]', '-c:a', 'aac', '-b:a', '160k', f'{B}/a2a.m4a')
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/a2v.mp4', '-i', f'{B}/a2a.m4a', '-c:v', 'copy', '-c:a', 'copy', '-shortest', f'{B}/act2.mp4')
# act 3: morning shot + caption
a3 = 5.6
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/sC.mp4', '-loop', '1', '-t', str(a3), '-i', f'{B}/base.png', '-loop', '1', '-t', str(a3), '-i', f'{B}/c3.png',
   '-filter_complex', f"[0:v]format=yuva420p[v];[1]format=rgba[b];[v][b]overlay[v0];[2]format=rgba,fade=in:st=0.45:d=0.3:alpha=1,fade=out:st={a3-0.5}:d=0.3:alpha=1[k];[v0][k]overlay=shortest=1[v1]",
   '-map', '[v1]', '-map', '0:a', '-t', str(a3), *ENC, '-c:a', 'aac', '-b:a', '160k', f'{B}/act3.mp4')
# act 4: end card
sh('ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', f'{B}/end/%04d.png', '-vf', 'tpad=stop_mode=clone:stop_duration=2.6,format=yuv420p', *ENC[:-2], f'{B}/act4.mp4')

a1, a2, a3, a4 = (dur(f'{B}/act{i}.mp4') for i in (1, 2, 3, 4))
X = 0.45
T = a1 + a2 + a3 + a4 - 3 * X
spec = importlib.util.spec_from_file_location('mr', '/home/claude/nexora-ai-website/tools/social/reel/make_reel.py')
mr = importlib.util.module_from_spec(spec); spec.loader.exec_module(mr)
mr.music(f'{B}/music.wav', T + 0.5)
o1 = a1 - X; o2 = o1 + a2 - X; o3 = o2 + a3 - X
tmp = f'{OUT}/receptionist-video.tmp.mp4'
sh('ffmpeg', '-y', '-loglevel', 'error', '-i', f'{B}/act1.mp4', '-i', f'{B}/act2.mp4', '-i', f'{B}/act3.mp4', '-i', f'{B}/act4.mp4', '-i', f'{B}/music.wav',
   '-f', 'lavfi', '-t', str(a4), '-i', 'anullsrc=r=44100:cl=stereo',
   '-filter_complex',
   f"[0:v][1:v]xfade=transition=fade:duration={X}:offset={o1}[x1];[x1][2:v]xfade=transition=fade:duration={X}:offset={o2}[x2];[x2][3:v]xfade=transition=fade:duration={X}:offset={o3},format=yuv420p[v];"
   f"[0:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.8[s1];[1:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=1.6[s2];[2:a]aformat=sample_rates=44100:channel_layouts=stereo,volume=0.6[s3];[5:a]aformat=sample_rates=44100:channel_layouts=stereo[s4];"
   f"[s1][s2]acrossfade=d={X}[y1];[y1][s3]acrossfade=d={X}[y2];[y2][s4]acrossfade=d={X},atrim=0:{T}[fx];"
   f"[4:a]atrim=0:{T},volume='if(lt(t,{o1}),0.45,if(lt(t,{o2+X}),0.14,0.85))':eval=frame,afade=out:st={T-2}:d=2[mu];[fx][mu]amix=inputs=2:duration=longest:normalize=0,atrim=0:{T}[a]",
   '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '22', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', '-t', str(T), tmp)
os.replace(tmp, f'{OUT}/receptionist-video.mp4')
sh('ffmpeg', '-y', '-loglevel', 'error', '-ss', '1.6', '-i', f'{OUT}/receptionist-video.mp4', '-frames:v', '1', '-q:v', '3', f'{OUT}/receptionist-video-poster.jpg')
print(json.dumps({'act1': a1, 'act2': a2, 'act3': a3, 'act4': a4, 'total': T, 'kb': os.path.getsize(f'{OUT}/receptionist-video.mp4') // 1024}))
