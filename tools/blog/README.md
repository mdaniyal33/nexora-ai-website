# tools/blog

Tools for writing and illustrating Nexora blog articles. This folder is not part of the website.

- GUIDE.md: how articles are written, illustrated and published
- PLAN.md: publishing mode, topic backlog and published list
- SPEC.md: image types and rules
- blog_images.py: image generator (needs Python with Playwright + Pillow and the Inter font)
- specs/: one JSON image spec per article

Local build check, from the repo root:

    mkdir -p /tmp/nx-src && unzip -qo source.zip -d /tmp/nx-src && (cd /tmp/nx-src && npm ci --no-audit --no-fund)
    REPO=$(pwd); (cd /tmp/nx-src && node build2.js design seo static "$REPO/content" /tmp/nx-site)
    python3 -m http.server 8765 -d /tmp/nx-site   # then open http://localhost:8765/blog/<slug>/

To preview a draft, build from a copy of content/ with `draft: true` removed from that one file.

## Scheduled task

The Claude scheduled task "Nexora blog: 3 articles a week" (Mon, Wed, Fri, 3:23 pm Pakistan time) uses this
folder: it writes one article per run following GUIDE.md, generates its images, checks the build, pushes to
main and updates PLAN.md.
