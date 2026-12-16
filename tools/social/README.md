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
- **Graphics:** tools/social/assets/ (made with HTML + Playwright in the site's brand, see make_week1_graphics.py).

## Brand and voice

- Colors: deep green/near-black background, mint #8EF0C5 accent, orange #FF7A3D highlight. Fonts Inter Tight / Inter.
- Graphics 1080x1350 (portrait), logo top-left, footer "AI automation for small businesses" and "ai.nexorastudios.me".
- Plain American English, friendly and practical. Short paragraphs. One question at the end to invite comments.
- Page posts speak as "we". Daniyal's profile posts are first person, founder voice, different wording from the page post.
- Never invent statistics, clients, results, testimonials, prices or partnerships. No "we've helped X businesses".
- Do not claim to be a US company or name a location.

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
