import json, math, numpy as np
S = {c['id']: c for c in json.load(open('scripts.json'))}; SG = json.load(open('segs.json')); T0 = json.load(open('timing.json'))
for cid in ['plumber','dental','law','salon']:
    c = S[cid]; segs = SG[cid]; m = len(segs); n = len(c['lines'])
    L = np.array([len(t) for _, t in c['lines']], float)
    best = None
    for rate in np.arange(0.036, 0.062, 0.001):
        INF=1e18; dp=np.full((n+1,m+1),INF); bk=np.zeros((n+1,m+1),int); dp[0][0]=0
        for i in range(1,n+1):
            exp = 0.35 + rate*L[i-1]
            for k in range(i,m+1):
                for j in range(i-1,k):
                    if dp[i-1][j]>=INF: continue
                    d = segs[k-1][1]-segs[j][0]
                    gap = (segs[k][0]-segs[k-1][1]) if k<m else 0
                    cost = dp[i-1][j] + 4*math.log(d/exp)**2 - 2*min(gap,1.2)
                    if cost<dp[i][k]: dp[i][k]=cost; bk[i][k]=j
        if best is None or dp[n][m] < best[0]:
            ks=[m]
            for i in range(n,0,-1): ks.append(bk[i][ks[-1]])
            best=(dp[n][m], rate, ks[::-1])
    _, rate, ks = best
    starts=[round(segs[ks[i]][0],2) for i in range(n)]; ends=[round(segs[ks[i+1]-1][1],2) for i in range(n)]
    print(cid, round(rate,3), [(s, round(e-s,1), int(L[i])) for i,(s,e) in enumerate(zip(starts,ends))])
    T0[cid]['starts']=starts; T0[cid]['ends']=ends
json.dump(T0, open('timing2.json','w'))
