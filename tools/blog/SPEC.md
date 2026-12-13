# Blog image spec

Run: `python3 tools/blog/blog_images.py tools/blog/specs/<slug>.json .` from the repo root.
It writes the share image to `content/media/og/blog-<slug>.jpg`, each in-article image to
`content/media/blog/<slug>/<file>.webp` (diagrams also get a `<file>-m.webp` phone version, used automatically),
and prints one Markdown image line per in-article image, in order. Paste each line into the article
on its own line with a blank line above and below. The text in quotes becomes the caption.

```json
{
  "slug": "article-slug",
  "og":  {"eyebrow": "Comparison", "title": "Headline for the share image: <em>orange part</em>"},
  "images": [ ... ]
}
```

`<em>…</em>` in a title is shown in orange. Keep titles short. Every image needs `alt` (a plain description
of what the image shows, used by screen readers and Google Images). `caption` is optional.

| type | fields | use it for |
|---|---|---|
| hero | title, subtitle, eyebrow, center (1–2 words), labels (4–6 short words) | Top of every article, placed just before the first `##` heading |
| steps | title, eyebrow, steps: [{t, d}] (2–6) | A how-to or numbered list in the article |
| flow | title, eyebrow, nodes: [{t, d?, tag?}] (2–5) | A workflow or call flow (first node is the trigger) |
| compare | title, eyebrow, columns (2–4), rows: [[label, value…]] (up to 6), highlight?, source | Prices, features, options side by side |
| stats | title, eyebrow, items: [{v, l}] (2–4), source | A few key numbers |

Rules:
- Every number in a `compare` or `stats` image must also appear in the article with a linked source, and the
  image's `source` field must name that source and the date it was checked.
- Never put a person's photo, another company's logo or a screenshot of someone else's product in an image.
- 2–3 images per article: always a hero, plus 1–2 of the other types where they genuinely help.
