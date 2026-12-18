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
- **Graphics:** tools/social/assets/. Photo posts: background photo from Google Flow + text overlay with make_photo_post.py (see "Image guidelines"). Older flat graphics: make_week1_graphics.py.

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
- Tool: the most suitable available image generator. First choice is Google Flow (flow.google.com, Nano Banana model)
  in Daniyal's Chrome: one photo per post, prompt for "photorealistic lifestyle advertising photography, 4:5,
  no text, no logos, no signs with writing". Download the 2K version, then add the overlay with
  tools/social/make_photo_post.py (edit headline/bottom text; it renders 1080x1350 with Playwright).
  Look at every generated photo before using it: reject warped hands/faces, extra fingers, readable fake text or logos.
  Only spend Flow credits on images (and video only when a slot is a video); never buy credits or upgrade.
- If Flow is not available in a run (computer off, Chrome closed), make the best non-photo graphic in the same
  layout (photo area replaced with a brand gradient) and say so in the report, or leave the slot for the next run.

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
- Polls: Buffer cannot post polls. Set the calendar status to "You post", write the poll text in the posts file,
  and tell Daniyal in the weekly report.
- Instagram is not in Buffer. Image and video posts go to Instagram through Meta Business Suite;
  list them in the weekly report for Daniyal (or post via the browser only if he asks).
- After queuing, set the calendar Status to "Queued in Buffer". Once a post's time has passed and list_posts shows it sent, set "Posted".

## Comments and messages

- Meta Business Suite automations handle the first reply to Facebook/Instagram messages.
- Comment replies: the agent drafts replies; Daniyal approves before anything is posted.
  Never post comments or messages on LinkedIn with browser automation.
