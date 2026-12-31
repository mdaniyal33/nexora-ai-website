# Maintenance fixes (idempotent): dynamic copyright year, launcher hidden over the Services list,
# homepage announcement bar as a labelled region, readable placeholder text on the demo calls page.
import os, sys
SRC, TOOLS = sys.argv[1], sys.argv[2]
D = lambda *p: os.path.join(SRC, *p)
rd = lambda p: open(p, encoding='utf-8').read()
def wr(p, s): open(p, 'w', encoding='utf-8').write(s)
def once(s, a, b, what):
    assert s.count(a) == 1, f'{what}: {s.count(a)} matches'
    return s.replace(a, b, 1)

# 1. footer: year comes from the visitor's clock (build-time value is pre-rendered, runtime keeps it current)
p = D('design/Footer.dc.html'); s = rd(p)
if '{{year}}' not in s:
    s = once(s, '<span>© 2026 Nexora Studios. All rights reserved.</span>', '<span>© {{year}} Nexora Studios. All rights reserved.</span>', 'footer year')
    s = once(s, '  renderVals() { return {}; }', '  renderVals() { return { year: String(new Date().getFullYear()) }; }', 'footer vals')
    wr(p, s)

# 2. Services page: hide the chat launcher while the service list is on screen (same behaviour as the homepage grid)
p = D('design/Services.dc.html'); s = rd(p)
if 'nx-svc-in' not in s:
    s = once(s, '<style>body{margin:0;background:#06090A}',
             '<style>body{margin:0;background:#06090A} html.nx-svc-in .nxa-launch{opacity:0;visibility:hidden;pointer-events:none} .nxa-launch{transition:opacity .25s,visibility .25s,transform .25s,box-shadow .25s,border-color .25s}', 'services css')
    s = once(s, 'class Component extends DCLogic {\n  renderVals() {',
             "class Component extends DCLogic {\n  componentDidMount() { try { const r = document.querySelector('.nx-svcrow'); const el = r && (r.closest('ol, ul') || r.closest('section')); if (el && 'IntersectionObserver' in window) { this._io = new IntersectionObserver((es) => { document.documentElement.classList.toggle('nx-svc-in', es[0].isIntersecting); }); this._io.observe(el); } } catch (e) {} }\n  componentWillUnmount() { try { this._io && this._io.disconnect(); document.documentElement.classList.remove('nx-svc-in'); } catch (e) {} }\n  renderVals() {", 'services observer')
    wr(p, s)

# 3. homepage announcement bar becomes a named landmark (axe "region")
p = D('design/Main.dc.html'); s = rd(p)
A = '<div style="position: relative; z-index: 31; border-bottom: 1px solid rgba(255,255,255,0.06); background: linear-gradient(90deg, rgba(14,42,32,0.6), rgba(6,9,10,0.6), rgba(14,42,32,0.6)); padding: 9px 24px;'
if 'aria-label="Announcement"' not in s:
    s = once(s, A, A.replace('<div style=', '<div role="region" aria-label="Announcement" style=', 1), 'announcement')
    wr(p, s)

# 4. demo calls page: placeholder text colour with enough contrast (#6F7D77 -> #9AA8A2), source and generator
for p in [D('design/Receptionist.dc.html'), os.path.join(TOOLS, 'gen_tools.py')]:
    s = rd(p)
    if '.rc-wait{margin:12px 0 0;font-size:14px;color:#6F7D77}' in s:
        wr(p, s.replace('.rc-wait{margin:12px 0 0;font-size:14px;color:#6F7D77}', '.rc-wait{margin:12px 0 0;font-size:14px;color:#9AA8A2}'))
print('maint ok')

# 5. AI Receptionist page: playing a demo call counts as use of the demo tool (existing nx:tool -> tool_used event,
#    once per page view, only when analytics consent is given). No new event types.
p = D('design/ServiceDetail.dc.html'); s = rd(p)
if 'rc-hear' in s and "tool: 'ai_receptionist_demo'" not in s:
    s = once(s, 'class Component extends DCLogic {',
             "class Component extends DCLogic {\n  componentDidMount() { try { if (this.props.service === 'receptionist' && !window.__nxRcPlay) { window.__nxRcPlay = true; document.addEventListener('play', (e) => { const t = e.target; if (t && t.closest && t.closest('#rc-hear')) document.dispatchEvent(new CustomEvent('nx:tool', { detail: { tool: 'ai_receptionist_demo' } })); }, true); } } catch (e) {} }", 'service play tracking')
    wr(p, s)
print('tracking ok')

# 6. build: article "updated" dates were Date objects printed as "Mon Dec 28" (invalid sitemap lastmod,
#    dateModified and article:modified_time). Normalize them to YYYY-MM-DD like the publish date.
p = D('build2.js'); s = rd(p)
L = "    const date = data.date instanceof Date ? data.date.toISOString().slice(0, 10) : String(data.date || '').slice(0, 10);\n"
if 'updatedYmd' not in s:
    s = once(s, L, L + "    const updatedYmd = data.updated instanceof Date ? data.updated.toISOString().slice(0, 10) : String(data.updated || '').slice(0, 10);\n", 'updated ymd')
    assert s.count('String(data.updated).slice(0, 10)') == 3
    s = s.replace('String(data.updated).slice(0, 10)', 'updatedYmd')
    wr(p, s)
print('dates ok')

# 7. articles: each scrolling table region gets a descriptive, unique label from the heading above it
#    (was the same "Table" for every table, axe landmark-unique). No visual or content change.
p = D('build2.js'); s = rd(p)
OLD = "    html = html.replace(/<table>/g, '<div class=\"nx-table\" role=\"region\" aria-label=\"Table\" tabindex=\"0\"><table>').replace(/<\\/table>/g, '</table></div>');\n"
NEW = r"""    {
      const used = {};
      html = html.replace(/<table>/g, (m, at) => {
        const before = html.slice(0, at);
        const hs = [...before.matchAll(/<h([23])[^>]*>([\s\S]*?)<\/h\1>/g)];
        const head = hs.length ? hs[hs.length - 1][2].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim() : '';
        let label = head ? 'Table: ' + head : 'Table: ' + String(data.title || 'article');
        used[label] = (used[label] || 0) + 1;
        if (used[label] > 1) label += ' (' + used[label] + ')';
        label = label.replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;');
        return '<div class="nx-table" role="region" aria-label="' + label + '" tabindex="0"><table>';
      }).replace(/<\/table>/g, '</table></div>');
    }
"""
if 'used[label]' not in s:
    s = once(s, OLD, NEW, 'table labels')
    wr(p, s)
print('tables ok')
