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
3. Compare with the previous reading for each keyword: movers of 5+ positions, new keywords entering the top 100 / 50 / 20 / 10, keywords lost.
4. Every 7 days (if the last "full audit" entry in history.md is 7+ days old) also run PageSpeed Insights for the home page and the newest article (mobile), and record the scores.
5. Write a history.md entry, commit rankings.csv + history.md and push.
6. Report to Daniyal.

## Standing preferences (carried over from the Nexora Studios project, 2026-12-21)

- Reports to Daniyal: plain, non-technical words; say what changed and what (if anything) he needs to do.
- Location: when fixing titles, descriptions, schema or page text, never add Daniyal's personal location (city or
  country) or claim a location for Nexora Studios (US or anywhere else) unless he explicitly asks. Leave existing
  wording about who we serve ("small businesses in the US and UK") as it is.
