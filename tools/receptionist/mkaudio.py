import json, numpy as np, soundfile as sf, scipy.signal as ss, subprocess, os
T = json.load(open('timing_final.json')); S = json.load(open('scripts.json'))
os.makedirs('out', exist_ok=True)
SR = 24000
RING = 2.2  # one ring + pause
def ring():
    t = np.arange(int(SR*RING))/SR
    tone = (np.sin(2*np.pi*440*t) + np.sin(2*np.pi*480*t)) * 0.08
    env = ((t > 0.1) & (t < 1.3)).astype(float)
    env = ss.convolve(env, np.hanning(600)/np.hanning(600).sum(), mode='same')
    return tone * env
b, a = ss.butter(4, [300/(SR/2), 3400/(SR/2)], 'band')
meta = {}
for c in S:
    y, sr = sf.read(f"raw/{c['id']}.wav"); assert sr == SR
    st = T[c['id']]['starts'] + [len(y)/SR]
    out = y.copy()
    for i in range(len(c['lines'])):
        if c['lines'][i][0] != 'Caller': continue
        a0, a1 = int(max(0, st[i]-0.05)*SR), int(min(len(y)/SR, st[i+1]-0.02)*SR)
        seg = ss.lfilter(b, a, y[a0:a1]) * 1.25
        f = np.ones(a1-a0); k = min(240, (a1-a0)//4); f[:k] = np.linspace(0,1,k); f[-k:] = np.linspace(1,0,k)
        out[a0:a1] = seg * f + y[a0:a1] * (1-f)
    full = np.concatenate([ring(), out])
    full = full / max(1e-6, np.abs(full).max()) * 0.89
    sf.write(f"out/{c['id']}.wav", full, SR)
    subprocess.run(['ffmpeg','-v','error','-y','-i',f"out/{c['id']}.wav",'-c:a','libmp3lame','-b:a','64k','-ac','1',f"out/call-{c['id']}.mp3"], check=True)
    meta[c['id']] = {'dur': round(len(full)/SR, 2), 'starts': [round(s + RING, 2) for s in T[c['id']]['starts']]}
json.dump(meta, open('out/meta.json','w'), indent=1)
print(json.dumps({k:v['dur'] for k,v in meta.items()}), [os.path.getsize(f'out/call-{k}.mp3')//1024 for k in meta])
