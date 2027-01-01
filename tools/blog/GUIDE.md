# Nexora blog: writing and publishing guide (for the scheduled article task)

Site: https://ai.nexorastudios.me/blog/ — audience: owners of small and medium US businesses (also UK),
mostly non-technical. Nexora Studios is an AI automation agency. Goal: useful articles that earn search
and AI-answer traffic and lead readers to a service page or a free discovery call.

## The weekly rhythm (3 articles a week)

| Day | Article type |
|---|---|
| Monday | Evergreen article from the backlog in PLAN.md |
| Wednesday | Evergreen article from the backlog in PLAN.md |
| Friday | "This Week in AI for Small Business" news roundup |

## Publishing mode

Read `publishing_mode` at the top of PLAN.md.
- `review`: set `draft: true` in the front matter. The article is saved but NOT shown on the site until
  Daniyal approves it (in Pages CMS he unticks Draft and saves).
- `auto`: no draft field; the article goes live when pushed.
If PLAN.md gives a date after which review ends, and today is after it, use `auto`.

## Duplicate check (required, approved by Daniyal 2027-01-01)

Never publish two articles in one run or on one day, never write over an existing article, never force-push.
This section overrides any older wording that says to push PLAN.md separately (for example "update PLAN.md ... and push that too" in the task prompt): the article and PLAN.md go in one commit.

Before choosing a topic:
1. Get the latest repository state: `git fetch origin main` and `git reset --hard origin/main` on a clean working copy
   (or a fresh clone). Work only from that.
2. Today's date is the date in the Asia/Karachi time zone (`TZ=Asia/Karachi date +%F`).
3. Stop, publish nothing and report "An article was already published today: <title>, nothing new was published" if
   any of these is true:
   - a file in content/blog/ has `date:` equal to today;
   - `git log origin/main --since="<today> 00:00 +05:00" --grep="^Blog:"` shows a commit;
   - PLAN.md "Published" already has a row dated today;
   - Friday: content/blog/ai-news-small-business-<today>.md already exists.
4. For the chosen topic, skip it (take the next one) if its slug already exists in content/blog/, or its main keyword is
   already the main keyword of a row in PLAN.md "Published" or of any article's front matter.

Before pushing:
5. Commit the article, its images, its spec and the PLAN.md update together in ONE commit (message starting "Blog:").
   Linking changes to older articles may go in the same commit.
6. `git fetch origin main` again and repeat checks 3 and 4 against origin/main (ignoring your own unpushed commit).
   If another article for today or the same slug or keyword has appeared, do not push: discard your commit and report.
7. If origin/main moved for other reasons (SEO notes, social files), rebase onto it with `git pull --rebase`, resolve
   nothing by overwriting other people's files (if a conflict touches anything other than PLAN.md, stop and report),
   rebuild, re-run the checks, then push. Never use `git push --force`.
8. If the push is rejected, go back to step 6. Stop after 3 attempts and report.

Interrupted runs and retries:
- A run that starts after an interrupted one begins with the checks above, so a pushed article is never written twice.
- If the article is on origin/main but PLAN.md was not updated (older runs used two commits), only add the missing
  PLAN.md row in a commit "Blog: PLAN.md catch-up", and do not write a new article in that run.
- If nothing was pushed, start over normally.

## Article template (handled by the site, do not add these yourself)

Breadcrumbs, category, author line with photo, published/updated dates, reading time, share buttons, the hero
image, a sticky table of contents (collapsible on phones), the mid-article service suggestion, the "Book your AI
discovery call" section, the author bio and the related-article cards are all added by the site template.
Do not write your own author bio, CTA buttons or "related articles" lists in the article body.

## Every article starts from this week's news

Before writing ANY article (Monday, Wednesday or Friday), search the past 7 days of US tech and AI news
(company announcements, official blogs, government sites, reputable outlets) for developments related to the
article's topic. Then:
- Open the article with a short, sourced news hook in the first 2–3 paragraphs (after the short answer):
  what happened, and why it matters to a small business owner, linked to the original source.
- Add a `## What's new in <Month Year>` section (3–6 sentences) when there is a relevant development,
  so the page stays fresh. Update the `updated` date in front matter when you do this.
- The news is the hook; the main keyword is still a business keyword from PLAN.md (something a business owner
  searches for, such as "ai receptionist for law firms"), used in the title, the first 100 words, one `##`
  heading, the image alt text and the meta description. Never chase a news keyword that has no lasting search demand.
- If nothing relevant happened this week, skip the hook rather than forcing one.

## Evergreen articles

1. Take the first unused topic in the PLAN.md backlog. Check it does not target the same main keyword as a
   published article (no two articles may compete for one keyword). If it does, skip to the next topic.
2. Research before writing: official pages for any product, price, law or statistic, checked today.
   Every number, price or factual claim needs a link to its source. If you cannot verify something, leave it out.
3. Structure:
   - Front matter: title, seo_title (under 60 characters; add it when the title is long), date (today),
     category (one of: Claude, AI Automation, AI for Business, Tools & Workflows), excerpt (1–2 sentences),
     seo_description (140–158 characters), cover_label (1–2 words), and draft: true in review mode.
   - Open with `**The short answer:**` and 2–3 sentences that directly answer the search. The site shows this
     in a highlighted "The short answer" box at the top (good for AI answers and featured snippets).
   - Directly after it, add `## Key takeaways` followed by a list of 3–5 one-sentence takeaways. Each must restate
     something the article itself says (no new facts). The site shows these in a "Key takeaways" box and leaves
     them out of the table of contents.
   - Put the top photo next (before the first other `##` heading). The site moves it into the branded hero
     image slot under the author line automatically.
   - Optional front matter `service:` (ai-consulting, ai-business-automation, ai-chatbots, ai-integration-services,
     ai-marketing-automation, ai-dashboards, ai-creative-studio) picks the service suggested in the middle and at the
     end of the article; leave it out to let the site choose from the title.
   - Question-style `##` headings, at least one Markdown table where it helps, numbered steps for how-tos.
   - `## Frequently asked questions` with 3–5 `###` questions (the site turns these into FAQ schema).
   - End with `## Getting started`: link to the main guide (/blog/ai-for-small-business/), one service page and /contact/.
   - 1,200–2,000 words. American English. Plain, friendly, practical; no hype.
4. Links: the main guide, 1–2 related published articles, one service page. Then add a link TO the new
   article from the most related existing article (one sentence, natural wording).
5. First-hand experience where honest: Nexora runs its own AI receptionist (Ava, on Retell AI, about 12–13
   cents a minute), a website assistant, Cal.com booking and automatic call alerts. Never invent clients,
   results, testimonials or statistics.

Service pages: /services/ai-business-automation/, /services/ai-chatbots/, /services/ai-marketing-automation/,
/services/ai-creative-studio/, /services/ai-dashboards/, /services/ai-consulting/, /services/ai-integration-services/.
Check the list against content/ and the live site before linking; only link to pages that exist.

## Friday news roundup

- Title: `This Week in AI for Small Business: <Month Day, Year>`; slug `ai-news-small-business-YYYY-MM-DD`;
  category "AI for Business"; cover_label "AI news".
- Find 4–6 developments from the past 7 days that matter to US small businesses: new features or prices from
  major AI tools (Claude, ChatGPT, Gemini, Microsoft Copilot, Zapier, Make, n8n, HubSpot and similar), US
  regulation or government guidance on AI, notable research or survey data about AI and small business.
  Use original sources (company blogs, official announcements, government sites, reputable news outlets).
- For each item: a `##` heading, 2–4 sentences in your own words saying what happened, then
  "**What it means for your business:**" with one practical takeaway. Link the source. Never copy sentences
  from articles; quote at most one short phrase per source.
- Open with a 2–3 sentence summary of the week. End with FAQ (2–3 questions) and Getting started.
- Images: a branded `cover` as the top image (eyebrow "This week in AI", short title, chips = the week's topics) and, if a development has clear numbers, one stats or compare card.
- If fewer than 3 relevant developments can be verified, write an evergreen article instead and say so in the report.

## Images (required)

Write a spec at tools/blog/specs/<slug>.json following SPEC.md and its "Visual guidelines" (a topic-specific top image:
an authentic photo for practical/industry topics or a branded cover for news, pricing, comparisons and technical topics;
an og share image; and 1–2 diagrams or data cards), run the generator, look at every output image to check that nothing is cut off or
overlapping, and paste the Markdown lines it prints into the article.

## Checks before pushing

- Build locally (see README.md in this folder) and confirm: the build succeeds, the article page renders,
  all internal links return 200, images load, no text spills off the page at 390px wide.
- The title is unique, the main keyword is new, every external link was opened today.
- Update PLAN.md: move the topic to Published (with date, slug, keyword and status: draft or live) BEFORE committing,
  so the article and PLAN.md go out in one commit.
- Then follow "Duplicate check" steps 5-8 and push to `main`. The site deploys itself through GitHub Actions in about a minute.

## Reporting

At the end, send Daniyal a short message: the title, the link (or "saved as a draft" with the approval steps),
the main keyword, and anything that needs his attention. In review mode, also send a PDF preview of the article.

## Standing preferences (carried over from the Nexora Studios project, 2026-12-21)

These come from Daniyal's earlier instructions and add to the rules above.

- Writing: natural, human and plain, like a knowledgeable person explaining something to a busy owner. In reports to
  Daniyal, explain anything technical in simple, non-technical words.
- Location: keep Daniyal's personal location (city or country) out of articles, author text, images and page copy unless
  he explicitly asks for it. Don't make up a location either: never say or suggest that Nexora Studios is based in the US
  or anywhere else. Saying who we serve ("small businesses in the US and UK") is fine.
- Google Flow: when you write a Google Flow prompt for Daniyal, or Flow is used, it is done in his paid Google account,
  not his older free one. If it's unclear which account to use, ask him; never put account emails in this repo.
