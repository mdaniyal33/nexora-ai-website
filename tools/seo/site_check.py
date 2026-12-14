import json, re, os, glob, collections
from playwright.sync_api import sync_playwright
import sys
SITE=sys.argv[1] if len(sys.argv)>1 else '/tmp/nx-site'
PORT=8790
import subprocess, time
srv=subprocess.Popen(['python3','-m','http.server',str(PORT),'-d',SITE],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
B=f'http://localhost:{PORT}'
pages=sorted(p.replace(SITE,'').replace('index.html','') for p in glob.glob(SITE+'/**/index.html',recursive=True))
res={}; inbound=collections.Counter()
with sync_playwright() as pw:
    b=pw.chromium.launch()
    for path in pages:
        pg=b.new_page(viewport={'width':390,'height':844}); errs=[]; reqs=[]
        pg.on('pageerror',lambda e: errs.append(str(e)[:100])); pg.on('console',lambda m: m.type=='error' and errs.append(m.text[:100]))
        pg.on('requestfinished',lambda r: reqs.append(r))
        pg.goto(B+path, wait_until='networkidle')
        d=pg.evaluate("""()=>{
          const q=s=>document.querySelector(s), qa=s=>[...document.querySelectorAll(s)];
          const main=q('main')||document.body;
          const hs=qa('h1,h2,h3,h4,h5,h6').map(h=>+h.tagName[1]);
          let skips=0; for(let i=1;i<hs.length;i++) if(hs[i]-hs[i-1]>1) skips++;
          const links=qa('a[href]').map(a=>a.getAttribute('href'));
          const imgs=qa('img').map(i=>({src:i.currentSrc||i.src,alt:i.getAttribute('alt'),w:i.getAttribute('width'),nat:i.naturalWidth,disp:Math.round(i.getBoundingClientRect().width)}));
          const lds=qa('script[type="application/ld+json"]').map(s=>{try{const j=JSON.parse(s.textContent);return (j['@graph']||[j]).map(x=>x['@type'])}catch(e){return ['INVALID']}}).flat();
          const small=qa('a,button').filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&(r.height<24||r.width<24)}).length;
          return {title:document.title, desc:(q('meta[name=description]')||{}).content||'', canon:(q('link[rel=canonical]')||{}).href||'',
            robots:(q('meta[name=robots]')||{}).content||'', lang:document.documentElement.lang, h1:qa('h1').length, h1t:(q('h1')||{}).innerText||'', skips,
            words:main.innerText.split(/\\s+/).filter(Boolean).length, links, imgs, lds, og:!!q('meta[property="og:image"]'), tw:!!q('meta[name="twitter:card"]'),
            overflow:document.documentElement.scrollWidth>innerWidth, small}
        }""")
        kb=sum((r.sizes()['responseBodySize'] or 0) for r in reqs)/1024
        d['kb']=round(kb); d['nreq']=len(reqs); d['errs']=errs
        d['third']=sorted({re.sub(r'https?://([^/]+).*',r'\1',r.url) for r in reqs if 'localhost' not in r.url})
        res[path]=d
        for l in set(d['links']):
            if l.startswith('/') or 'ai.nexorastudios.me' in l:
                inbound[re.sub(r'https://ai\.nexorastudios\.me','',l).split('#')[0].split('?')[0]]+=1
        pg.close()
    b.close()
json.dump({'res':res,'inbound':inbound},open(sys.argv[2] if len(sys.argv)>2 else '/tmp/site_check.json','w'))
titles=collections.Counter(r['title'] for r in res.values()); descs=collections.Counter(r['desc'] for r in res.values())
for p,r in res.items():
    flags=[]
    if not 30<=len(r['title'])<=60: flags.append(f"title {len(r['title'])}")
    if not 120<=len(r['desc'])<=160: flags.append(f"desc {len(r['desc'])}")
    if titles[r['title']]>1: flags.append('dup title')
    if descs[r['desc']]>1: flags.append('dup desc')
    if r['canon']!='https://ai.nexorastudios.me'+p: flags.append('canon '+r['canon'])
    if r['h1']!=1: flags.append(f"h1={r['h1']}")
    if r['skips']: flags.append(f"heading skips {r['skips']}")
    if 'noindex' in r['robots']: flags.append('NOINDEX')
    na=[i for i in r['imgs'] if i['alt'] is None]; nd=[i for i in r['imgs'] if not i['w']]
    if na: flags.append(f"img no alt {len(na)}")
    if nd: flags.append(f"img no dims {len(nd)}")
    over=[i['src'].split('/')[-1] for i in r['imgs'] if i['nat'] and i['disp'] and i['nat']>i['disp']*3]
    if r['overflow']: flags.append('MOBILE OVERFLOW')
    if r['errs']: flags.append('console '+str(r['errs'][:2]))
    if 'INVALID' in r['lds']: flags.append('INVALID JSON-LD')
    print(f"{p:48} w={r['words']:5} kb={r['kb']:4} req={r['nreq']:2} ld={','.join(sorted(set(r['lds'])))} small_tap={r['small']} in={inbound[p]} {' | '.join(flags)} 3p={r['third']}")
print('not linked internally:',[p for p in res if inbound[p]==0])
# hydration check: the skip-link target must survive the client-side render
with sync_playwright() as pw:
    b=pw.chromium.launch(); pg=b.new_page()
    missing=[]
    for path in pages:
        pg.goto(B+path, wait_until='networkidle'); pg.wait_for_timeout(500)
        if not pg.evaluate('!!document.getElementById("main")'): missing.append(path)
    print('skip-link target (#main) missing after load:', missing)
    b.close()
srv.terminate()
