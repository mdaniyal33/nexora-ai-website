# One name for the blog: "Blog" (menu, labels); "The Nexora Journal" stays as the blog's title. Idempotent.
import os, sys
SRC = sys.argv[1]
def edit(rel, pairs):
    p = os.path.join(SRC, rel); s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        if b in s and a not in s: continue
        assert s.count(a) == 1, (rel, a[:60], s.count(a)); s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
edit('design/Header.dc.html', [("{ key: 'blog', label: 'Insights', href: 'Blog.dc.html' }", "{ key: 'blog', label: 'Blog', href: 'Blog.dc.html' }")])
edit('design/Blog.dc.html', [('>INSIGHTS</p>', '>BLOG</p>')])
edit('design/Main.dc.html', [('color: #8EF0C5">INSIGHTS</p>', 'color: #8EF0C5">BLOG</p>')])
print('labels ok')
