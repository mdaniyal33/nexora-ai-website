# tools/seo: recurring SEO monitor

Used by the Claude scheduled task "Nexora SEO monitor" (every second day). Not part of the website.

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
   - Google Search Console (only if browser tools are available in the run): open https://search.google.com/search-console/performance/search-analytics?resource_id=https%3A%2F%2Fai.nexorastudios.me%2F&num_of_days=7&metrics=CLICKS%2CIMPRESSIONS%2CPOSITION , read the Queries table (and Pages tab if useful), append rows as `gsc-7d`. Also check Indexing > Pages for indexed / not-indexed counts.
   - Watch list (each run, in Search Console, until every item is resolved; record the result in history.md and drop an item only once it is resolved):
     1. https://ai.nexorastudios.me/services/ai-receptionist/ : URL Inspection. Indexing was requested on 2027-01-01. Read only (URL Inspection, never click Request indexing). Record "unknown", "crawled - not indexed" or "indexed" (and the date). If still unknown on 2027-01-15, tell Daniyal.
     2. Sitemaps: /sitemap.xml was resubmitted on 2027-01-01 after the invalid-date fix (it had 10 "Invalid date" errors, last read 2026-12-30). Record the last-read date, status and discovered-page count (expected 0 errors and 40 URLs once re-read).
     3. Indexing > Pages > "Crawled - currently not indexed": on 2027-01-01 these 4 pages (last crawled 2026-12-30): /tools/missed-call-calculator/, /tools/ai-receptionist-demo/, /blog/dental-ai-receptionist/, /blog/ai-news-small-business-2026-12-25/. Update 2027-01-01 evening: URL Inspection shows /tools/missed-call-calculator/ and /tools/ai-receptionist-demo/ are now indexed; the 2 blog posts are still to check. Record which are now indexed. Pages still not indexed after 2027-01-15: report them to Daniyal with one suggestion each (more internal links, stronger unique content); do not request indexing or change pages without his approval.
     4. Ubersuggest: "ai phone answering service" (page /services/ai-receptionist/) has been tracked since 2027-01-01, replacing "ai readiness assessment" (swap done, approved by Daniyal). Its first reading comes with Ubersuggest's next weekly refresh (about 2027-01-04): record it in rankings.csv like the others and report it as a new keyword (no previous reading to compare). Do not call add_project_keywords for it or re-add "ai readiness assessment": the project is at 25/25 and the swap is complete.
3. Compare with the previous reading for each keyword: movers of 5+ positions, new keywords entering the top 100 / 50 / 20 / 10, keywords lost.
4. Every 7 days (if the last "full audit" entry in history.md is 7+ days old) also run PageSpeed Insights for the home page and the newest article (mobile), and record the scores.
5. Write a history.md entry, commit rankings.csv + history.md and push.
6. Report to Daniyal.

## Standing preferences (carried over from the Nexora Studios project, 2026-12-21)

- Reports to Daniyal: plain, non-technical words; say what changed and what (if anything) he needs to do.
- Location: when fixing titles, descriptions, schema or page text, never add Daniyal's personal location (city or
  country) or claim a location for Nexora Studios (US or anywhere else) unless he explicitly asks. Leave existing
  wording about who we serve ("small businesses in the US and UK") as it is.
