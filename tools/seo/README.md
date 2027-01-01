# tools/seo: recurring SEO monitor

Used by the Claude scheduled tasks "Nexora SEO monitor" and "Nexora SEO fixer". Not part of the website.

## Weekly schedule (approved by Daniyal, 2027-01-01)

| Karachi time | Task | What it does |
|---|---|---|
| Monday 15:05 | Search Console + Analytics readout (runs on Daniyal's computer, in his Chrome) | Reads Search Console and Analytics (read only) and writes the "## Search Console and Analytics" section of the SEO report doc |
| Monday 16:41 | SEO monitor | Rankings, site check, history.md entry |
| Monday 17:45 | SEO progress report | Updates the report doc and emails Daniyal, using that day's monitor run; lists completed and pending fixes separately |
| Tuesday 17:37 | SEO fixer | Fixes only genuine issues found (see "SEO fixer: when to act") |

These replace the old "every second day" and "every fourth day" schedules. One run of each per week.

### Where Search Console data comes from

The cloud runs of the monitor and fixer have no browser. They take Search Console data from the
"## Search Console and Analytics" section of the Claude Doc "Nexora Studios AI site: SEO audit, December 2026"
(doc id 913e6938-ca3e-46ed-916b-f8ea0e1f208b, tab "SEO progress", tab id bc0ad3e1-579e; read it with the Claude Docs
connector, read only). Its first line says "Fresh reading. Read on <date>".
- If that date is today (or within the last 2 days for the fixer): use it and call it a fresh reading.
- Otherwise: call it a historical reading and always give its date ("last successful reading: <date>, Daniyal's computer
  was probably off on Monday"). Never present an old reading as new, and never append old values to rankings.csv twice
  (append `gsc-7d` rows only for a reading date that is not in rankings.csv yet).
- If browser tools are available in a run, reading Search Console directly is still allowed (read only).
- Search Console and Analytics are read only in every task. Nothing is ever submitted, requested or changed there
  without Daniyal's explicit approval.

### SEO fixer: when to act

- Start from the latest monitor entry in history.md (Monday) and the open issues, then run the fixer's checks.
- If no genuine issue is found: make no site change, add a one-line "## YYYY-MM-DD: fixer run" entry to history.md
  ("no issues, nothing changed"), push only that, and send the short two-line report.
- Permitted without asking (small, safe, no visible design or copy change): titles and meta descriptions, alt text
  and image dimensions, broken internal links, missing internal links between related pages, schema, sitemap and
  llms.txt gaps, accessibility fixes that do not change the look, oversized assets. Each fix must pass the checks with
  no regressions before it is pushed.
- Needs Daniyal's approval first (report it, do not do it): anything that changes page copy, design, layout or
  branding; new pages or articles; publishing drafts; anything in Search Console, Analytics, Cloudflare, DNS, email
  or any account; anything with a cost; the eBook site nexorastudios.me.

- `rankings.csv`: every ranking reading ever taken (append only). Columns: date, source, keyword, position, impressions, clicks, url.
  - source `gsc-7d`: Google Search Console, last 7 days (real Google data, all queries with impressions).
  - source `gsc-3m`: Google Search Console, last 3 months (baseline only).
  - source `ubersuggest`: Ubersuggest rank tracking for the 25 tracked keywords (US, desktop). Ubersuggest refreshes weekly on this plan, so repeat values between refreshes are expected. Position empty = not in the top 100.
- `history.md`: one short entry per run (newest first).
- `site_check.py`: technical/on-page check of a local build: `python3 tools/seo/site_check.py <built-site-dir> <out.json>`.
- `keywords.md`: the tracked keywords and the page meant to rank for each.

## What each run does

1. Build the site from the repo (see tools/blog/README.md) and run site_check.py. Compare with the open issues in the latest history entry: note anything new or fixed.
2. Rankings:
   - Ubersuggest: `project_position_info` for project "Nexora Studios AI" (id in keywords.md), language en, locId 2840, desktop, last 30 days. Append one row per keyword.
   - Google Search Console: use the doc section described in "Where Search Console data comes from" above. Only if browser tools are available in the run, you may instead open https://search.google.com/search-console/performance/search-analytics?resource_id=https%3A%2F%2Fai.nexorastudios.me%2F&num_of_days=7&metrics=CLICKS%2CIMPRESSIONS%2CPOSITION , read the Queries table (and Pages tab if useful), append rows as `gsc-7d`. Also check Indexing > Pages for indexed / not-indexed counts.
   - Watch list (each run, from the readout's watch-list results in the doc section, or in Search Console if browser tools are available, until every item is resolved; record the result in history.md and drop an item only once it is resolved):
     1. https://ai.nexorastudios.me/services/ai-receptionist/ : URL Inspection. Indexing was requested on 2027-01-01. Read only (URL Inspection, never click Request indexing). Record "unknown", "crawled - not indexed" or "indexed" (and the date). If still unknown on 2027-01-15, tell Daniyal.
     2. Sitemaps: /sitemap.xml was resubmitted on 2027-01-01 after the invalid-date fix (it had 10 "Invalid date" errors, last read 2026-12-30). Record the last-read date, status and discovered-page count (expected 0 errors and 40 URLs once re-read).
     3. Indexing > Pages > "Crawled - currently not indexed": on 2027-01-01 these 4 pages (last crawled 2026-12-30): /tools/missed-call-calculator/, /tools/ai-receptionist-demo/, /blog/dental-ai-receptionist/, /blog/ai-news-small-business-2026-12-25/. Update 2027-01-01 evening: URL Inspection shows /tools/missed-call-calculator/ and /tools/ai-receptionist-demo/ are now indexed; the 2 blog posts are still to check. Record which are now indexed. Pages still not indexed after 2027-01-15: report them to Daniyal with one suggestion each (more internal links, stronger unique content); do not request indexing or change pages without his approval.
     4. Ubersuggest: "ai phone answering service" (page /services/ai-receptionist/) has been tracked since 2027-01-01, replacing "ai readiness assessment" (swap done, approved by Daniyal). Its first reading comes with Ubersuggest's next weekly refresh (about 2027-01-04): record it in rankings.csv like the others and report it as a new keyword (no previous reading to compare). Do not call add_project_keywords for it or re-add "ai readiness assessment": the project is at 25/25 and the swap is complete.
3. Compare with the previous reading for each keyword: movers of 5+ positions, new keywords entering the top 100 / 50 / 20 / 10, keywords lost.
4. Each weekly run, if possible, also run PageSpeed Insights for the home page and the newest article (mobile), and record the scores.
5. Write a history.md entry, commit rankings.csv + history.md and push.
6. Report to Daniyal.

## Standing preferences (carried over from the Nexora Studios project, 2026-12-21)

- Reports to Daniyal: plain, non-technical words; say what changed and what (if anything) he needs to do.
- Location: when fixing titles, descriptions, schema or page text, never add Daniyal's personal location (city or
  country) or claim a location for Nexora Studios (US or anywhere else) unless he explicitly asks. Leave existing
  wording about who we serve ("small businesses in the US and UK") as it is.
