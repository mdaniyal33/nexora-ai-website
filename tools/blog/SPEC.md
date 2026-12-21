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
| photo | pixabay_id, alt, focus_y? (0 top – 1 bottom, default 0.5), caption? | Top image (a real photo), placed just before the first `##` heading. The credit "Photo: <name> / Pixabay" is added to the caption automatically |
| cover | alt, and ONE of: pixabay_id / bg_file (+credit) / nothing (brand gradient); eyebrow?, title? (`<em>` = orange), chips? (up to 5 short words), focus_y?, text_width?, copy_bottom? (px from the bottom, default 96; use about 340 so the site's hero badge, bottom-left, does not cover the text on phones) | Branded 16:9 top image (1600x900 + 800x450 card version). With a photo and no title it is a clean photo; with a title it adds a left gradient and minimal text. Without a photo it is a typographic brand cover (use for AI news, pricing, tool comparisons, technical topics) |
| hero | title, subtitle, eyebrow, center (1–2 words), labels (4–6 short words) | Old network-style graphic. Do not use for new articles (use `cover`) |
| steps | title, eyebrow, steps: [{t, d}] (2–6) | A how-to or numbered list in the article |
| flow | title, eyebrow, nodes: [{t, d?, tag?}] (2–5) | A workflow or call flow (first node is the trigger) |
| compare | title, eyebrow, columns (2–4), rows: [[label, value…]] (up to 6), highlight?, source | Prices, features, options side by side |
| stats | title, eyebrow, items: [{v, l}] (2–4), source | A few key numbers |

Rules:
- Every number in a `compare` or `stats` image must also appear in the article with a linked source, and the
  image's `source` field must name that source and the date it was checked.
- Never put a person's photo, another company's logo or a screenshot of someone else's product in an image.
- 2–3 images per article: one top image (`photo` or `cover`, see "Visual guidelines"), plus 1–2 diagrams or data cards where they genuinely help.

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

## Visual guidelines (approved by Daniyal 2026-12-19; apply to every article)

Goal: blog images with the quality, topic relevance and consistency of premium consultancy blogs
(Enterprise 47's insights page is the reference for the standard; never copy their designs or images),
in Nexora's own brand.

1. Choose the top image by topic:
   - Practical or industry topics (AI receptionist for dentists, chatbots for salons, automation for plumbers...):
     premium, authentic lifestyle photography of the specific scenario in the title (the right kind of business,
     a real moment such as an owner on a call with a customer, a clinic front desk, a tradesperson at a job),
     cinematic or warm natural light, professional composition, natural colors. Use `photo` (or `cover` with
     pixabay_id/bg_file if a short overlay helps).
   - AI news roundups, pricing, plan or tool comparisons, and technical topics: a custom branded `cover`
     (brand gradient, eyebrow, short title with one orange phrase, optional chips such as plan or tool names).
     No logos of other companies; tool names as plain text are fine.
2. Pixabay only when the photo meets this bar: sharp, well exposed, natural and current-looking, the scene matches
   the article's specific topic (not general "business activity"), clearly adults only, no visible brand logos or
   readable product names, no famous people, no fake testimonial look, not used by another article.
   Run 3-5 concrete searches and look at the contact sheets. If nothing passes, use a branded `cover` without a photo
   (or an AI-generated photo as `bg_file` if an image generator is available in the run; check hands, faces and
   fake text, and credit it e.g. "Image: AI-generated").
3. Avoid: generic stock photography, people typing on laptops, laptops/screens as the subject, calculators and
   paperwork, whiteboards, handshake clichés, robots, glowing brains, circuit patterns, cluttered graphics,
   network diagrams.
4. Brand: dark green, mint #8EF0C5, orange #FF7A3D and white; subtle gradients; text overlays only when they help
   (short, minimal). The logo appears on branded covers; photo covers may omit text entirely.
5. Format: top images are landscape 16:9 (1600x900 WebP plus the automatic 800x450 card version), so blog cards
   crop consistently. Check the card crop (800x450) and the article hero; set focus_y so faces and the key detail
   stay in frame. Keep files small (WebP, top image under ~200 KB).
6. Alt text: describe what is actually in the image, specific to the article topic, with the main keyword only
   where it reads naturally (never keyword stuffing).
7. Variety: different business types, people, settings and compositions across articles; the branded covers keep
   the same layout so the blog looks consistent.
