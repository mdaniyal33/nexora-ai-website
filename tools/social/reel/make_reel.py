"""Nexora reel builder: full-screen footage + brand overlay + captions + end card + music -> 1080x1920 MP4.
Reference (approved 2026-12-19): tools/social/assets/Nexora AI receptionist reel.mp4

Usage: python3 tools/social/reel/make_reel.py spec.json out.mp4
spec.json:
{
  "clips": [ {"file": "s1.mp4", "start": 0.3, "dur": 7.2, "crop": "585:1040:67:20", "volume": 0.9}, ... ],   # 3-4 shots, 5-8 s each
  "fade": 0.5,                                                     # crossfade between shots
  "captions": [ {"l1": "Shop's closed.", "l2": "Day's done.", "start": 0.6, "end": 3.4}, ... ],
                 # l1 white, l2 mint; wrap a word in *stars* to make it orange; 2 short lines max
  "end": {"lines": ["AI Receptionists", "for *Small Businesses*"], "pre": "Try our AI receptionist:",
          "pill": "+1 (332) 220-1890", "url": "ai.nexorastudios.me", "dur": 4.6},
  "music": "auto"   # "auto" = generate the original ambient bed (no licensing issues) or a path to a licensed track
}
Needs ffmpeg, playwright (chromium), numpy. Check frames afterwards (ffmpeg -ss T -frames:v 1).
"""
import json, os, re, subprocess, sys, tempfile, pathlib, html
import numpy as np, wave
HERE = pathlib.Path(__file__).resolve().parent; SOCIAL = HERE.parent
LOGO = (SOCIAL.parent / 'blog' / 'logo.b64').read_text().strip()
FONTS = SOCIAL / 'fonts'

def sh(*a): subprocess.run(a, check=True)

def music(path, T, seed=7):
    sr = 44100; n = int(sr * T); out = np.zeros(n); rng = np.random.default_rng(seed)
    note = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[57, 64, 67, 71, 72], [53, 60, 64, 69, 72], [48, 55, 62, 64, 67], [55, 59, 62, 64, 71]]
    seg = T / 4
    for ci, ch in enumerate(chords):
        s = int(ci * seg * sr); e = min(n, int((ci + 1) * seg * sr + 1.5 * sr)); tt = np.arange(e - s) / sr
        env = np.minimum(1, tt / 1.8) * np.exp(-np.maximum(0, tt - seg) / 0.9)
        for m in ch:
            for det in (-0.12, 0.12):
                ph = rng.uniform(0, 6.28); f = note(m)
                out[s:e] += 0.05 * env * (np.sin(2 * np.pi * f * (1 + det / 100) * tt + ph) + 0.25 * np.sin(2 * np.pi * 2 * f * tt + ph))
        out[s:e] += 0.09 * env * np.sin(2 * np.pi * note(ch[0] - 12) * tt)
        for k in range(4):
            ps = s + int(k * seg / 4 * sr); f = note(ch[(k * 2) % len(ch)] + 12); pe = min(n, ps + int(2.5 * sr)); pt = np.arange(pe - ps) / sr
            out[ps:pe] += 0.045 * np.exp(-pt * 2.2) * (np.sin(2 * np.pi * f * pt) + 0.3 * np.sin(4 * np.pi * f * pt)) * (1 - np.exp(-pt * 80))
    nz = np.convolve(rng.normal(0, 1, n), np.ones(400) / 400, 'same'); out += 0.02 * nz / np.abs(nz).max()
    rev = out.copy()
    for d, g in ((0.031, .5), (0.047, .45), (0.071, .4), (0.113, .35), (0.173, .3)):
        D = int(d * sr); r = np.zeros(n); r[D:] = out[:-D] * g; rev += r
    out = rev; fi, fo = int(1.5 * sr), int(3 * sr); out[:fi] *= np.linspace(0, 1, fi); out[-fo:] *= np.linspace(1, 0, fo)
    out = out / np.abs(out).max() * 0.7; st = np.stack([out, np.roll(out, int(0.012 * sr))], 1)
    with wave.open(path, 'w') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st * 32767).astype('<i2').tobytes())

def fmt(t):  # *word* -> orange
    return re.sub(r'\*(.+?)\*', r'<span class="o">\1</span>', html.escape(t))

CSS = '''@font-face{font-family:IT;src:url(inter-tight.woff2);font-weight:100 900}@font-face{font-family:IN;src:url(inter.woff2);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;overflow:hidden;font-family:IN;color:#fff}
.brand{position:absolute;left:64px;top:84px;display:flex;align-items:center;gap:16px;font-family:IT;font-weight:600;font-size:34px;text-shadow:0 2px 14px rgba(0,0,0,.45)}
.brand img{width:70px;height:70px;border-radius:50%} .brand b{color:#8EF0C5;font-weight:600}
.grad{position:absolute;left:0;right:0;bottom:0;height:820px;background:linear-gradient(180deg,rgba(6,16,12,0) 0%,rgba(6,16,12,.55) 45%,rgba(6,16,12,.85) 100%)}
.top{position:absolute;left:0;right:0;top:0;height:260px;background:linear-gradient(180deg,rgba(6,16,12,.45),rgba(6,16,12,0))}
h1{position:absolute;left:64px;right:64px;bottom:300px;font-family:IT;font-weight:800;font-size:84px;line-height:1.05;letter-spacing:-.03em;text-shadow:0 3px 26px rgba(0,0,0,.4)}
h1 span.l{display:block} .m{color:#8EF0C5} .o{color:#FF7A3D}'''

def render_overlays(spec, tmp):
    from playwright.sync_api import sync_playwright
    for f in ('inter-tight.woff2', 'inter.woff2'): (tmp / f).write_bytes((FONTS / f).read_bytes())
    pages = {'base': f'<div class="top"></div><div class="grad"></div><div class="brand"><img src="data:image/png;base64,{LOGO}"><span>Nexora <b>Studios</b></span></div>'}
    for i, c in enumerate(spec['captions']):
        pages[f'c{i}'] = f'<h1><span class="l">{fmt(c["l1"])}</span><span class="l m">{fmt(c.get("l2", ""))}</span></h1>'
    e = spec['end']; lines = '<br>'.join(fmt(l).replace('class="o"', 'style="color:#8EF0C5"') for l in e['lines'])
    pages['end'] = f'''<div style="position:absolute;inset:0;background:radial-gradient(70% 50% at 80% 90%,rgba(255,106,43,.22),rgba(255,106,43,0) 60%),radial-gradient(80% 60% at 10% 10%,rgba(22,110,78,.55),rgba(22,110,78,0) 62%),linear-gradient(180deg,rgba(8,17,13,.80),rgba(8,17,13,.92))"></div>
<div style="position:absolute;left:0;right:0;top:560px;text-align:center"><img src="data:image/png;base64,{LOGO}" style="width:190px;height:190px;border-radius:50%;box-shadow:0 0 0 3px rgba(142,240,197,.25),0 0 80px rgba(142,240,197,.18)">
<div style="margin-top:34px;font-family:IT;font-weight:600;font-size:44px">Nexora <b style="color:#8EF0C5;font-weight:600">Studios</b></div>
<div style="margin-top:70px;font-family:IT;font-weight:800;font-size:76px;line-height:1.06;letter-spacing:-.03em">{lines}</div>
{f'<div style="margin-top:64px;font-size:36px;color:#C9D3CE">{html.escape(e["pre"])}</div>' if e.get('pre') else ''}
{f'<div style="display:inline-block;margin-top:22px;padding:24px 44px;border-radius:999px;background:#FF7A3D;color:#0A0908;font-family:IT;font-weight:800;font-size:56px">{html.escape(e["pill"])}</div>' if e.get('pill') else ''}
<div style="margin-top:44px;font-family:IT;font-weight:600;font-size:40px;color:#8EF0C5">{html.escape(e.get("url", "ai.nexorastudios.me"))}</div></div>'''
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        for k, body in pages.items():
            (tmp / f'{k}.html').write_text(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
            pg.goto((tmp / f'{k}.html').as_uri()); pg.wait_for_timeout(300); pg.screenshot(path=str(tmp / f'{k}.png'), omit_background=True)
            if k.startswith('c') and pg.evaluate("Math.max(...[...document.querySelectorAll('h1 span.l')].map(e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().right}))") > 1016:
                print(f'WARNING: caption {k} is too wide; shorten it')
        b.close()

def main(spec_path, out):
    spec = json.load(open(spec_path)); tmp = pathlib.Path(tempfile.mkdtemp()); F = spec.get('fade', 0.5)
    V = 'scale=1080:1920:flags=lanczos,fps=30,format=yuv420p,eq=saturation=1.04:contrast=1.03'
    segs = []
    for i, c in enumerate(spec['clips']):
        vf = (f'crop={c["crop"]},' if c.get('crop') else '') + V
        o = tmp / f'v{i}.mov'
        sh('ffmpeg', '-v', 'error', '-y', '-ss', str(c.get('start', 0)), '-t', str(c['dur']), '-i', c['file'], '-vf', vf,
           '-af', f'aresample=48000,volume={c.get("volume", 0.9)}', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'pcm_s16le', str(o))
        segs.append((o, c['dur']))
    render_overlays(spec, tmp)
    ed = spec['end'].get('dur', 4.6)
    sh('ffmpeg', '-v', 'error', '-y', '-sseof', '-0.1', '-i', str(segs[-1][0]), '-frames:v', '1', str(tmp / 'last.png'))
    sh('ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', str(ed), '-i', str(tmp / 'last.png'), '-loop', '1', '-t', str(ed), '-i', str(tmp / 'end.png'),
       '-f', 'lavfi', '-t', str(ed), '-i', 'anullsrc=r=48000:cl=stereo', '-filter_complex',
       "[0]scale=1188:2112,gblur=sigma=28,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[b];[1]format=rgba,fade=in:st=0.15:d=0.7:alpha=1[e];[b][e]overlay=0:0,format=yuv420p[v]",
       '-map', '[v]', '-map', '2', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'pcm_s16le', str(tmp / 'vend.mov'))
    segs.append((tmp / 'vend.mov', ed))
    ins, fc, off, lv, la = [], [], 0, '0:v', '0:a'
    for i, (p, d) in enumerate(segs): ins += ['-i', str(p)]
    for i in range(1, len(segs)):
        off = (off + segs[i - 1][1] - F) if i > 1 else (segs[0][1] - F)
        fc.append(f'[{lv}][{i}:v]xfade=transition=fade:duration={F}:offset={off:.3f}[xv{i}]')
        fc.append(f'[{la}][{i}:a]acrossfade=d={F}[xa{i}]'); lv, la = f'xv{i}', f'xa{i}'
    total = sum(d for _, d in segs) - F * (len(segs) - 1); end_start = total - ed
    sh('ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(fc), '-map', f'[{lv}]', '-map', f'[{la}]',
       '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16', '-c:a', 'pcm_s16le', str(tmp / 'joined.mov'))
    mus = str(tmp / 'music.wav')
    if spec.get('music', 'auto') == 'auto': music(mus, total + 2)
    else: mus = spec['music']
    L = ['-loop', '1', '-t', f'{total:.3f}', '-i']
    ins = ['-i', str(tmp / 'joined.mov')] + L + [str(tmp / 'base.png')]
    f = [f'[1]format=rgba,fade=in:st=0:d=0.6:alpha=1,fade=out:st={end_start - 0.3:.2f}:d=0.5:alpha=1[B]', '[0:v][B]overlay=0:0[o0]']
    for i, c in enumerate(spec['captions']):
        ins += L + [str(tmp / f'c{i}.png')]; k = i + 2
        f.append(f'[{k}]format=rgba,fade=in:st={c["start"]}:d=0.4:alpha=1,fade=out:st={c["end"] - 0.35:.2f}:d=0.35:alpha=1[T{i}]')
        f.append(f'[o{i}][T{i}]overlay=0:0[o{i + 1}]')
    mi = len(spec['captions']) + 2; ins += ['-i', mus]
    f.append(f'[o{len(spec["captions"])}]format=yuv420p[v]')
    f.append(f"[{mi}:a]atrim=0:{total:.3f},aresample=48000,volume='if(lt(t,{end_start:.2f}),0.30,0.55)':eval=frame,afade=out:st={total - 1.7:.2f}:d=1.7[m]")
    f.append(f'[0:a]afade=out:st={end_start - 0.2:.2f}:d=0.8[n];[n][m]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.9,loudnorm=I=-15:TP=-1.5:LRA=9[a]')
    sh('ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', ';'.join(f), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-preset', 'veryfast',
       '-crf', '19', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', '30', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-movflags', '+faststart', out)
    print(f'saved {out} ({total:.1f} s)')

if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
