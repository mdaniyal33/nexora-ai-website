
# BUILDER_TAIL: only when the email form is switched on (Worker URL + Turnstile key set)
if BD_WORKER and BD_TS_KEY:
    import re
    # 1) privacy policy: say what the builder's email form collects
    pp = os.path.join(SRC, 'design', 'Privacy.dc.html')
    t = open(pp).read()
    A = 'The AI check on our homepage and our AI readiness assessment run in your browser and do not send your answers to us.'
    if 'blueprint' not in t:
        assert t.count(A) == 1, 'privacy anchor not found'
        t = t.replace(A, A + ' Our free tools also run in your browser. If you ask our AI receptionist builder to email you your blueprint, we collect your email address, your first name if you give it and the choices in your blueprint, and use them only to send you that email. Nexora Studios also receives a copy of the request so we can see it. We do not add you to a mailing list or send you marketing emails. The request passes through Cloudflare, which also runs a security check to stop spam, and the email is sent by Resend.')
        t = re.sub(r'Last updated: <time datetime="[0-9-]+">[^<]+', 'Last updated: <time datetime="2026-12-29">December 29, 2026', t, count=1)
        open(pp, 'w').write(t)
    # 2) Content-Security-Policy: allow Cloudflare Turnstile and our own Worker, nothing wider
    bp = os.path.join(SRC, 'build2.js')
    b = open(bp).read()
    if 'challenges.cloudflare.com' not in b:
        S = "https://www.googletagmanager.com https://connect.facebook.net\","
        C = "\"connect-src 'self' https://api.web3forms.com"
        F = "\"frame-src https://cal.com"
        assert b.count(S) == 1 and b.count(C) == 1 and b.count(F) == 1, 'CSP anchors not found'
        b = b.replace(S, S[:-2] + " https://challenges.cloudflare.com\",").replace(C, C + ' ' + BD_WORKER).replace(F, "\"frame-src https://challenges.cloudflare.com https://cal.com")
        open(bp, 'w').write(b)
