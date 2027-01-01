# Free Tools page: tools first (incl. assessment + quick check), then in-house demo videos in their own section. Idempotent.
import sys, os
p = os.path.join(sys.argv[1], 'design/Demos.dc.html'); s = open(p, encoding='utf-8').read()
if 'id="ft-demos-h"' in s: print('already applied'); sys.exit()
def rep(a, b):
    global s; assert s.count(a) == 1, a[:80]; s = s.replace(a, b)
# 1. split the row loop: tools list, then small cards, then demos section
loop_start = s.index('<sc-for list="{{rows}}" as="r"'); loop_end = s.index('</article></sc-for>', loop_start) + len('</article></sc-for>')
loop = s[loop_start:loop_end]
tools_loop = loop.replace('list="{{rows}}"', 'list="{{tools}}"', 1)
demos_loop = loop.replace('list="{{rows}}"', 'list="{{demos}}"', 1).replace('hint-placeholder-count="4"', 'hint-placeholder-count="2"', 1)
s = s[:loop_start] + tools_loop + s[loop_end:]
rep('<section aria-label="Free tools and demos" style="padding: 0 32px 40px">', '<section aria-label="Free tools" style="padding: 0 32px 40px">')
# find end of the tools section (the one containing the small cards) and insert demos section after it
sec_end = s.index('</section>', s.index('<a href="Main.dc.html#assessment" class="ft-small">')) + len('</section>')
demos = ('\n\n<section aria-labelledby="ft-demos-h" style="padding: 80px 32px 40px">\n'
 '<div style="max-width: 1240px; margin: 0 auto; display: flex; flex-direction: column; gap: 20px">\n'
 '<div style="max-width: 760px; margin-bottom: 12px"><p style="margin: 0; font-family: \'JetBrains Mono\', monospace; font-size: 12px; letter-spacing: 0.16em; color: #8EF0C5">IN-HOUSE DEMOS</p>'
 '<h2 id="ft-demos-h" style="margin: 16px 0 0; font-family: \'Inter Tight\', sans-serif; font-weight: 700; font-size: clamp(32px, 3.6vw, 50px); line-height: 1.04; letter-spacing: -0.04em">See our own systems in action</h2>'
 '<p style="margin: 16px 0 0; font-size: 16.5px; line-height: 1.65; color: #A3B1AA">Short recordings of the systems Nexora Studios runs for its own marketing and content.</p></div>\n'
 + demos_loop + '\n</div>\n</section>')
s = s[:sec_end] + demos + s[sec_end:]
# 2. data
rep("    const rows = R.filter((r) => r.ready);", "    const rows = R.filter((r) => r.ready);\n    const DEMO = ['marketing', 'creative'];\n    const mk = (list) => list.map((r, i) => ({")
a = s[s.index("      rows: rows.map((r, i) => ({"):s.index("      faqs: F.map")]
body = a[len("      rows: rows.map((r, i) => ({"):]
body = body.rstrip()
assert body.endswith('})),'), body[-40:]
s = s.replace(a, "      tools: mk(rows.filter((r) => !DEMO.includes(r.id))),\n      demos: mk(rows.filter((r) => DEMO.includes(r.id))).map((x) => Object.assign(x, { first: 'false' })),\n")
s = s.replace("    const mk = (list) => list.map((r, i) => ({", "    const mk = (list) => list.map((r, i) => ({" + body[:-len('})),')] + "}));", 1)
# 3. hero line matches the new order
rep('and watch real systems we built at work.', 'and watch systems we run for our own business.')
open(p, 'w', encoding='utf-8').write(s); print('free tools ok')
