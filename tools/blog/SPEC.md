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
| photo | pixabay_id, alt, focus_y? (0 top – 1 bottom, default 0.5), caption? | Top of every article (a real photo), placed just before the first `##` heading. The credit "Photo: <name> / Pixabay" is added to the caption automatically |
| hero | title, subtitle, eyebrow, center (1–2 words), labels (4–6 short words) | Branded graphic; use only if no suitable photo exists |
| steps | title, eyebrow, steps: [{t, d}] (2–6) | A how-to or numbered list in the article |
| flow | title, eyebrow, nodes: [{t, d?, tag?}] (2–5) | A workflow or call flow (first node is the trigger) |
| compare | title, eyebrow, columns (2–4), rows: [[label, value…]] (up to 6), highlight?, source | Prices, features, options side by side |
| stats | title, eyebrow, items: [{v, l}] (2–4), source | A few key numbers |

Rules:
- Every number in a `compare` or `stats` image must also appear in the article with a linked source, and the
  image's `source` field must name that source and the date it was checked.
- Never put a person's photo, another company's logo or a screenshot of someone else's product in an image.
- 2–3 images per article: always a real photo at the top, plus 1–2 diagrams or data cards where they genuinely help.

## Choosing the photo (Pixabay)

The PIXABAY_KEY environment variable must be set (the key is in the scheduled task, never in this repo).
1. Search: `python3 tools/blog/blog_images.py --search "dentist reception desk" /tmp/sheet.png`, then open the
   contact sheet image and look at it. Try 2–3 searches with concrete, everyday scenes that match the topic
   (a person at work in the kind of business the article is about), not abstract "AI" or robot imagery.
2. Pick a photo that: fits the topic, looks natural and current, is horizontal, has no visible brand logos or
   product names (laptop logos, monitor brands, app names), no famous people, no children, no text overlays,
   and no images that look like a fake "customer" or testimonial.
3. Put its id in the spec as a `photo` image with plain, descriptive alt text that includes the main keyword
   naturally. After generating, open photo.webp and check the crop; adjust focus_y if heads or key details are cut.
4. Do not reuse a photo already used by another article (check tools/blog/specs/).
