import w from './worker.js';
const store = new Map(); const sent = [];
const env = { RESEND_API_KEY: 'test', TURNSTILE_SECRET: 'test', OWNER_EMAIL: 'owner@example.com', LIMITS: { get: async (k) => store.get(k) ?? null, put: async (k, v) => { store.set(k, v); } } };
let tsOK = true;
globalThis.fetch = async (u, o) => {
  if (String(u).includes('turnstile')) return new Response(JSON.stringify({ success: tsOK, hostname: 'ai.nexorastudios.me' }));
  if (String(u).includes('resend')) { sent.push(JSON.parse(o.body)); return new Response('{"id":"x"}', { status: 200 }); }
};
const waits = []; const ctx = { waitUntil: (p) => waits.push(p) };
const call = async (body, origin = 'https://ai.nexorastudios.me', ip = '1.2.3.4') => { const r = await w.fetch(new Request('https://w.example/send', { method: 'POST', headers: { Origin: origin, 'CF-Connecting-IP': ip }, body: JSON.stringify(body) }), env, ctx); await Promise.all(waits); return [r.status, await r.json()]; };
const bp = { i: 'dental', h: 'after', t: 'faq.book.text', o: 'pro', v: 'arlo', n: 'Bright Smile Dental' };
console.log('ok send', await call({ email: 'sam@example.com', name: 'Sam', token: 't', bp }));
console.log('emails sent', sent.length, '|', sent[0].subject, '|', sent[0].to, '| reply_to', sent[0].reply_to);
console.log(sent[0].text.split('\n').slice(0, 12).join(' / '));
console.log('owner note:', sent[1].subject);
console.log('bad origin', await call({ email: 'a@b.co', token: 't', bp }, 'https://evil.example'));
console.log('bad email', await call({ email: 'nope', token: 't', bp }));
console.log('honeypot', await call({ email: 'a@b.co', token: 't', company: 'x', bp }), 'sent still', sent.length);
tsOK = false; console.log('turnstile fail', await call({ email: 'a@b.co', token: 't', bp })); tsOK = true;
const spam = await call({ email: 'victim@example.com', name: 'Visit http://spam.ru now', token: 't', bp: { ...bp, n: 'BUY at www.scam.com <b>now</b>' } });
console.log('spam text cleaned:', spam, '|', sent.at(-2).subject, '|', sent.at(-2).text.split('\n')[0]);
let last; for (let i = 0; i < 6; i++) last = await call({ email: `x${i}@example.com`, token: 't', bp }, undefined, '9.9.9.9');
console.log('ip limit after 6:', last);
console.log('same email limit:', (await call({ email: 'sam@example.com', token: 't', bp }, undefined, '5.5.5.5')), (await call({ email: 'SAM@example.com', token: 't', bp }, undefined, '6.6.6.6')));
console.log('GET', (await w.fetch(new Request('https://w.example/'), env, ctx)).status);
