import json, numpy as np, librosa, math, torch, functools
torch.load = functools.partial(torch.load, weights_only=False)
from resemblyzer import VoiceEncoder
enc = VoiceEncoder('cpu', verbose=False)
S = json.load(open('scripts.json')); SG = json.load(open('segs.json'))
def emb(y, sr, segs):
    E = []
    for a, b, _ in segs:
        z = y[int(a*sr):int(b*sr)]
        if len(z) < sr * 0.6: z = np.pad(z, (0, int(sr*0.6) - len(z)))
        E.append(enc.embed_utterance(z.astype(np.float32)))
    return np.array(E)
# Fola reference from plumber's known AI turns (long ones)
y, sr = librosa.load('raw/plumber.wav', sr=16000)
P = SG['plumber']; EP = emb(y, sr, P)
ai_idx = [i for i,(a,b,_) in enumerate(P) if a in (0.0,) or (b-a>1.5 and a in (11.6,21.0,22.9,29.3,33.5,42.6,51.1))]
fola = EP[ai_idx].mean(0); fola /= np.linalg.norm(fola)
out = {}
for c in S:
    y, sr = librosa.load(f"raw/{c['id']}.wav", sr=16000)
    segs = SG[c['id']]; m = len(segs); n = len(c['lines'])
    E = emb(y, sr, segs); durs = np.array([b - a for a, b, _ in segs])
    s = E @ fola
    # caller centroid = segments least like fola
    order = np.argsort(s); cal = E[order[:max(2, m//4)]].mean(0); cal /= np.linalg.norm(cal)
    for it in range(4):
        sc = np.stack([E @ fola, E @ cal], 1); lab = sc.argmax(1)
        if (lab==1).sum(): cal = np.average(E[lab==1],0,durs[lab==1]); cal/=np.linalg.norm(cal)
    sc = np.stack([E @ fola, E @ cal], 1)
    print(c['id'], ' '.join(f"{a:.1f}:{'AC'[int(q[1]>q[0])]}{abs(q[0]-q[1]):.2f}" for (a,b,_), q in zip(segs, sc)))
    L = np.array([len(t) + 12 for _, t in c['lines']], float); T = segs[-1][1]-segs[0][0]
    INF=1e18; dp=np.full((n+1,m+1),INF); bk=np.zeros((n+1,m+1),int); dp[0][0]=0
    for i in range(1,n+1):
        spk=(i-1)%2; exp=T*L[i-1]/L.sum()
        for k in range(i,m+1):
            for j in range(i-1,k):
                if dp[i-1][j]>=INF: continue
                d=segs[k-1][1]-segs[j][0]
                cost=dp[i-1][j]+sum((sc[q][1-spk]-sc[q][spk])*durs[q]*20 for q in range(j,k))+1.0*math.log(d/exp)**2
                if cost<dp[i][k]: dp[i][k]=cost; bk[i][k]=j
    ks=[m]
    for i in range(n,0,-1): ks.append(bk[i][ks[-1]])
    ks=ks[::-1]
    starts=[round(segs[ks[i]][0],2) for i in range(n)]; ends=[round(segs[ks[i+1]-1][1],2) for i in range(n)]
    out[c['id']]={'starts':starts,'ends':ends,'dur':round(len(y)/sr,2)}
    print('  ',[(s,round(e-s,1),int(L[i]-12), round((e-s)/(L[i]-12)*100,1)) for i,(s,e) in enumerate(zip(starts,ends))])
json.dump(out,open('timing.json','w'))
