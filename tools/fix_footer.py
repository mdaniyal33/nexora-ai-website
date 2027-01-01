# Footer: separate Free Tools column; Company without Home; AI receptionists in brand line. Idempotent.
import sys, os
p = os.path.join(sys.argv[1], 'design/Footer.dc.html'); s = open(p, encoding='utf-8').read()
L = lambda href, t: f'<li><a href="{href}" class="nx-foot" style="color: #B7C3BD">{t}</a></li>'
H = lambda t: f'<p style="margin: 0 0 18px; font-family: \'JetBrains Mono\', monospace; font-size: 11px; letter-spacing: 0.16em; color: #7D8B85">{t}</p>'
UL = '<ul style="list-style: none; margin: 0; padding: 0; display: flex; flex-direction: column; gap: 11px; font-size: 14px">'
done = 'aria-label="Free tools"' in s
start = s.index('<nav aria-label="Company"'); end = s.index('</nav>', start) + 6
tools = [('Demos.dc.html','All Free Tools'),('Assessment.dc.html','AI Readiness Assessment'),('MissedCalls.dc.html','Missed-Call Cost Calculator'),('Roi.dc.html','AI ROI Calculator'),('Receptionist.dc.html','AI Receptionist Demo Calls'),('Builder.dc.html','AI Receptionist Builder'),('DaySim.dc.html','A Day With vs Without AI')]
comp = [('About.dc.html','About Us'),('Solutions.dc.html','Solutions'),('CaseStudies.dc.html','Case Studies'),('Process.dc.html','How We Work'),('Blog.dc.html','Blog'),('Contact.dc.html','Contact')]
new = ('<nav aria-label="Free tools" style="min-width: 0">' + H('FREE TOOLS') + UL + ''.join(L(*t) for t in tools) + '</ul></nav>'
       '<nav aria-label="Company" style="min-width: 0">' + H('COMPANY') + UL + ''.join(L(*t) for t in comp) + '</ul></nav>')
if not done: s = s[:start] + new + s[end:]
a = 'AI automation, intelligent marketing and business dashboards for'
if not done:
    assert s.count(a) == 1
    s = s.replace(a, 'AI automation, AI receptionists, intelligent marketing and business dashboards for')
if not done: s = s.replace('grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 48px', 'grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 40px', 1)
open(p, 'w', encoding='utf-8').write(s); print('footer ok')

# Hide the chat launcher while the footer's bottom bar (Privacy / Terms / Cookie settings) is on screen.
s = open(p, encoding='utf-8').read()
if 'nx-foot-in' not in s:
    a = '<style>body{margin:0}</style>'; assert s.count(a) == 1
    s = s.replace(a, '<style>body{margin:0} html.nx-foot-in .nxa-launch{opacity:0;visibility:hidden;pointer-events:none} .nxa-launch{transition:opacity .25s,visibility .25s}</style>')
    a = '<div style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; margin-top: 120px;'; assert s.count(a) == 1
    s = s.replace(a, '<div class="nx-foot-bar" style="display: flex; flex-wrap: wrap; justify-content: space-between; gap: 16px; margin-top: 120px;')
    a = "  renderVals() { return { year: String(new Date().getFullYear()) }; }"; assert s.count(a) == 1
    s = s.replace(a, a + "\n  componentDidMount() { try { const el = document.querySelector('.nx-foot-bar'); if (el && 'IntersectionObserver' in window) { this._io = new IntersectionObserver((es) => { document.documentElement.classList.toggle('nx-foot-in', es[0].isIntersecting); }); this._io.observe(el); } } catch (e) {} }\n  componentWillUnmount() { try { this._io && this._io.disconnect(); document.documentElement.classList.remove('nx-foot-in'); } catch (e) {} }")
    open(p, 'w', encoding='utf-8').write(s); print('launcher hide ok')
