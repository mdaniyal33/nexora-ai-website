# Nexora social media playbook

The procedure the weekly social agent follows. Daniyal (founder) approved the plan on 2026-12-17.

## Where things are

- **Calendar (source of truth):** Claude Sheet "Nexora social media calendar: Dec 18 to Jan 16",
  https://claude.ai/artifact/P3pCnTSjYZUbQre3LzRpBj (sheet "Calendar": Date, Format, Topic and hook,
  Status, Posts at (PKT), US time, Channels, Asset, Notes; sheet "Mix and rules").
  Read and write it only with the Claude Docs connector (guide topic.sheets first).
- **Buffer:** organization "My organization" (id 6b2304f536ed0718f46e6638), free plan: 3 channels,
  10 scheduled posts per channel at a time. Channels: Facebook page "Nexora Studios",
  LinkedIn page "Nexora Studios", LinkedIn profile "Muhammad Daniyal". Get channel ids with list_channels.
- **Post copy:** tools/social/posts/YYYY-MM-DD.md, one file per calendar day, with the text for each channel.
- **Graphics:** tools/social/assets/. Photo posts: background photo from Google Flow + text overlay with make_photo_post.py (see "Image guidelines"). Carousels: make_carousel.py (see "Carousel guidelines"). Older flat graphics: make_week1_graphics.py.

## Brand and voice

- Colors: deep green/near-black background, mint #8EF0C5 accent, orange #FF7A3D highlight. Fonts Inter Tight / Inter.
- Plain American English, friendly and practical. Short paragraphs.
- Page posts speak as "we". Daniyal's profile posts are first person, founder voice, different wording from the page post.
- Never invent statistics, clients, results, testimonials, prices or partnerships. No "we've helped X businesses".
- Do not claim to be a US company or name a location.

## Image guidelines (approved by Daniyal 2026-12-19; apply to every image post)

- Premium, human-centric, photorealistic lifestyle photography: real people in relatable small-business scenes
  (owners serving customers, clinics, salons, cafes, trades, offices, shops, also buildings and nature where it fits).
- Cinematic warm lighting, natural expressions, professional composition, shallow depth of field. Leave calm, darker
  space at the top for the headline.
- Full-background photo + subtle dark-green gradient overlay (top and bottom) for readability.
- Official Nexora logo + "Nexora Studios" top-left. Bold, modern, left-aligned headline: 2 short lines max,
  benefit-driven (line 1 white, line 2 mint #8EF0C5, one key word may be orange #FF7A3D).
- Bottom line: 2-4 short benefits separated by " · " (orange dots) on the left, "ai.nexorastudios.me" in mint on the right.
- Default size 1080x1350 (4:5) unless the format needs otherwise (e.g. 9:16 for vertical video).
- Avoid: cluttered layouts, chat bubbles, grid backgrounds, interface mockups, technical diagrams, robots,
  generic "AI brain/circuit" illustrations, text-only graphics.
- Inspiration: Enterprise 47's social creatives (visual hierarchy, photography, composition). Never copy their designs or wording.
- Variety: change the business type, setting, people, time of day and composition from post to post so the feed
  never repeats, while the logo, colors, typography and layout stay consistent.
- Photo source for the weekly task (runs in the cloud): Pixabay (free, commercial use, no attribution needed).
  The API key is in the scheduled task's prompt as the environment variable PIXABAY_KEY; never write it into any file,
  commit or message. Search https://pixabay.com/api/?key=$PIXABAY_KEY&q=<terms>&image_type=photo&orientation=vertical
  &safesearch=true&per_page=30&min_width=1600 (also try orientation=all and crop), run 3-5 different searches per slot,
  build a contact sheet of the candidates and LOOK at it before choosing. Download the full-size version
  (largeImageURL, or webformatURL only if nothing larger exists).
- Photo selection rules (reject anything that fails one): sharp and well exposed (no heavy grain, blur or dark muddy
  frames); warm, natural light; people clearly adults (never anyone who might be under 18); real small-business or
  office/clinic/shop/trades setting that fits the topic; natural expressions, ideally owner + customer interaction;
  no visible brand logos, readable signs, famous people, or AI-looking artifacts; calm space at the top for the headline;
  not used in an earlier post (check tools/social/assets/ and the posts files, which record each photo's Pixabay id).
  Record the Pixabay id and page URL in the posts file.
- Overlay: tools/social/make_photo_post.py <photo> <out.jpg> "<line 1>" "<line 2>" "<benefit · benefit · benefit>"
  --orange "<word>" (fix any "text too wide" warning). Open the result and check it before using it.
- Source priority (Daniyal, 2026-12-19): quality, authenticity, relevance, originality and brand consistency matter
  more than the source. 1) Pixabay when a photo passes every selection rule and truly fits the topic (no generic,
  posed-looking stock). 2) Otherwise an AI image generator, if one is available in the run (check your tools for an
  image-generation tool or connector; Google Flow needs Daniyal's Chrome, which the cloud task does not have).
  Prompt it for photorealistic 4:5 lifestyle photography, no text/logos, then check it like a photo (hands, faces,
  fake text). 3) If neither gives a good image, do not post a weak one: keep the slot "Planned", tell Daniyal in the
  report, and he will have it made in Google Flow via chat. Every final creative uses make_photo_post.py and follows
  these guidelines.

## Video guidelines (approved by Daniyal 2026-12-19; apply to every video post)

Quality reference: tools/social/assets/Nexora AI receptionist reel.mp4 (24 s, 9:16). Match its look and polish; adapt
the story, footage, people, setting and messaging to each topic, and never repeat the same story or setting twice in a row.

- Premium, cinematic, human-centric, photorealistic footage: real-looking people with natural movement and expressions in
  relatable small-business scenarios (shops, clinics, salons, trades, offices, home). Cinematic warm lighting, professional
  angles, close-ups, smooth camera moves, natural crossfades. Full-screen video footage only: no static slides,
  animated presentations, grid backgrounds, animated phone icons, chat bubbles, robots or text-heavy screens.
- Story: a real business problem -> the practical AI solution -> the relief/result -> CTA. 3-4 shots of 5-8 s.
  Keep the same main character consistent across shots (same person, hair, clothes); describe them identically in
  every prompt, or reuse the first shot as an ingredient/reference.
- Text: short two-line captions at the lower left (line 1 white, line 2 mint, one orange word), changing every 2-4 s;
  official logo + "Nexora Studios" top-left; subtle dark gradient top and bottom; end card with logo, two-line headline,
  a CTA (e.g. "Try our AI receptionist:" + "+1 (332) 220-1890" pill, or "Book a free AI call") and ai.nexorastudios.me.
- Audio: the footage's natural sound (room tone, effects, short dialogue) plus subtle background music with commercial
  rights. make_reel.py's "music": "auto" generates an original ambient bed (no licensing issues); a licensed track
  (e.g. Pixabay Music) may be used instead, recorded with its source in the posts file.
- Specs: 20-30 s by default, 1080x1920, 9:16, MP4 (H.264 + AAC, faststart), for Facebook/Instagram Reels and LinkedIn.

Production workflow
1. Footage source, in this order: Google Flow (Veo, in Daniyal's Chrome; 9:16, 1080p download) or another available
   AI video generator; or high-quality, commercially licensed stock video (Pixabay videos API: same key as photos,
   https://pixabay.com/api/videos/?key=$PIXABAY_KEY&q=...; use the "large" 1080x1920+ files or crop landscape 4K/1080p
   to 9:16; same selection rules as photos: adults only, no logos/readable text, sharp, cinematic, on-topic).
2. Check every clip frame by frame before using it: reject warped faces/hands, inconsistent characters, and burned-in
   subtitles or fake text (AI video sometimes adds them near the bottom; crop them out or reject the clip).
3. Build with: python3 tools/social/reel/make_reel.py spec.json out.mp4 (see reel/example-ai-receptionist.json),
   then look at frames across the whole video (captions readable, nothing cut off, end card clean).
4. If no source gives footage that meets this standard, do not publish a weaker video: hold the slot ("Planned") and
   put a ready-to-use Google Flow prompt (one per shot, plus captions and end card text) in the weekly report.
   Never compromise video quality just to complete a scheduled post.
5. In Buffer, post videos as reels where supported (Facebook metadata.facebook.type "reel"); LinkedIn as a native video.

## Carousel guidelines (approved by Daniyal 2026-12-19; apply to every carousel post)

- Visual benchmark: the approved "Where small businesses quietly lose leads" carousel
  (tools/social/assets/carousel-lead-leaks/, spec tools/social/carousel/example-lead-leaks.json). Every new carousel
  should match its quality and feel. Enterprise 47's carousels are inspiration only; never copy them.
- Keep its look: minimalist and premium, lots of empty space, dark green gradient backgrounds with a very faint grid,
  bold Inter Tight headlines (white, mint, one orange accent), large outlined mint numbers for numbered topics,
  realistic cinematic photography on the cover and closing slide, consistent Nexora branding on every slide
  (logo + name top-left, "02 / 07" counter, progress bar, "Swipe" on all but the last slide), and one clear CTA.
- Use carousels for content that needs steps or a list: how-tos, problem -> fix breakdowns, "5 signs / 5 tasks",
  myth vs fact, before/after, comparisons, simple checklists. One idea per slide. 5-7 slides.
- Adapt the content and layout to each topic instead of repeating the same template. make_carousel.py has these
  content slide kinds; choose and mix what fits the story:
  - fix: numbered problem (white) -> orange "THE FIX" label -> fix (mint) -> one sentence (the benchmark's layout)
  - step: numbered step, tip or sign with one sentence (how-tos, checklists)
  - point: an unnumbered key idea with a small label (myth vs fact, opinions, key takeaways)
  - compare: before/after or option A vs option B
  - photo: one cinematic photo slide mid-carousel (a result or a human moment); at most one per carousel
  Vary the cover and closing photos, the eyebrow labels, the hooks and the CTA wording too.
- Slides: 1080x1350 (4:5).
  1. Cover: a cinematic lifestyle photo that follows every "Image guidelines" photo rule (same sources, same checks),
     a small orange eyebrow label, a two-line hook headline (white / mint, one orange word) and a "Swipe for ..." pill.
  2. Content slides (3-5): headlines about 5 words, supporting text about 15 words at most. No content boxes,
     icons, robots, chat bubbles, interface mockups, long lists or paragraphs. Big type that reads on a phone.
  3. Closing slide: a second cinematic photo with a dark overlay, eyebrow, two-line summary headline, one sentence on
     what Nexora Studios builds and an orange call-to-action button (book a free consultation, ai.nexorastudios.me).
- Build: python3 tools/social/make_carousel.py spec.json OUT_DIR. It exports every slide as a high-quality JPG
  (slide-01.jpg ...; 1080x1350, the full resolution Facebook and Instagram show for 4:5 posts) and carousel.pdf for
  LinkedIn. Spec keys and slide kinds are listed at the top of the script. Look at every slide; fix any warning by
  shortening the text. Record photo sources (Pixabay ids and URLs) in the spec "_source" field.
- Practical, accurate content only: no invented statistics, results or claims.
- Captions follow the "Caption guidelines"; tell readers to swipe. Facebook/Instagram captions can name the points
  briefly; the LinkedIn caption teases the slides without repeating them all.
  Reference captions: tools/social/posts/carousel-example-lead-leaks.md.
- Posting: LinkedIn page and profile as a PDF document post (upload carousel.pdf, assets [{document: {id, title}}],
  a short title such as "5 places small businesses lose leads"). Facebook as one post with all slide images
  in order (assets: one image per slide, alt text on each). Instagram: the slide images as a carousel via
  Meta Business Suite (list it in the weekly report).
- If no cover photo meets the image standard, hold the slot ("Planned") and put a Google Flow cover prompt in the report.
  Never publish a weaker carousel just to fill a slot.

## Caption guidelines (approved 2026-12-19; apply to every post)

- Start with a short, relatable hook about a real business problem (one line).
- Natural, human, professional tone. Practical business outcomes, not technical explanations.
- Where it fits, 3-4 benefits as ✅ bullet points.
- One short paragraph connecting the topic to what Nexora Studios builds and how it helps.
- A clear call to action (book a free discovery call at https://ai.nexorastudios.me/contact/ on Facebook;
  "message us" on LinkedIn; "link in bio" on Instagram). Where relevant, include the AI receptionist demo
  number +1 (332) 220-1890 ("call to hear it").
- Emojis sparingly (1-3). 3-5 relevant hashtags at the end.
- Concise and easy to scan. No unnecessary storytelling, generic AI phrases ("in today's fast-paced world",
  "unlock", "game-changer", "revolutionize"), exaggerated claims or pushy sales language.
- Inspiration: Enterprise 47's caption structure (hook → ✅ benefits → what we build → CTA → hashtags).
  Never copy their wording.
- Adapt each caption to the topic, audience, platform and goal; vary hooks and CTAs so posts don't repeat.
  Daniyal's LinkedIn profile version stays first person, founder voice.
- Reference example: tools/social/posts/2026-12-19-example.md.

## Links

- Facebook: may link https://ai.nexorastudios.me/ pages (contact: /contact/).
- LinkedIn: LinkedIn shows a "possible malicious content" warning for ai.nexorastudios.me (reported to LinkedIn).
  Until a check shows the plain "You're leaving LinkedIn" page for it, do not put ai.nexorastudios.me links in LinkedIn posts.
  Use "Message us" or "link on our page" instead.

## Posting

- Mon, Wed, Fri at 7:00 PM PKT (9:00 AM US Eastern). Daniyal's profile post 30 minutes later (7:30 PM PKT).
- Buffer: create_post with mode customScheduled, dueAt with +05:00 offset, schedulingType automatic.
  Facebook needs metadata.facebook.type "post" (or "reel" for vertical video).
- Carousels: LinkedIn as a PDF document post, Facebook as a multi-image post (see "Carousel guidelines").
- Polls: Buffer cannot post polls. Set the calendar status to "You post", write the poll text in the posts file,
  and tell Daniyal in the weekly report.
- Instagram is not in Buffer. Image and video posts go to Instagram through Meta Business Suite;
  list them in the weekly report for Daniyal (or post via the browser only if he asks).
- After queuing, set the calendar Status to "Queued in Buffer". Once a post's time has passed and list_posts shows it sent, set "Posted".

## Comments and messages

- Meta Business Suite automations handle the first reply to Facebook/Instagram messages.
- Comment replies: the agent drafts replies; Daniyal approves before anything is posted.
  Never post comments or messages on LinkedIn with browser automation.
