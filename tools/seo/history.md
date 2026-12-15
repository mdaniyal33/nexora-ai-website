# SEO monitor history (ai.nexorastudios.me)

Newest first. One entry per run: date, what changed, issues found or fixed. Keep entries short.

## 2026-12-15: monitor run
- Rankings: no new data. Ubersuggest still holds the 2026-12-14 reading (next refresh 2026-12-21), so no rows were added to rankings.csv. In the top 100: nexora studios 39, claude for business pricing 69, claude ai for business 74, claude ai for small business 74. No movers.
- Baseline clarification: the other 21 keywords are 19 confirmed "not in the top 100" plus 2 with no reading (marked unstable): ai automation for small business, ai readiness assessment. Their blank 2026-12-14 rows in rankings.csv mean "not measured", not "not ranking". The 2 keywords that were pending (dental ai receptionist, custom ai chatbot for business) now read "not in the top 100" for 2026-12-14.
- Search Console: not read (no browser tools in this run), so no impressions, clicks or indexing counts.
- Site check (local build of main): 24 pages, 0 problems flagged, no new issues. Confirmed fixed: skip-link target present on every page, no third-party font requests. All 6 published articles are in sitemap.xml and llms.txt; the 2 drafts are correctly left out.
- PageSpeed: not due (measured earlier today; next on or after 2026-12-22).
- Recommendations: (1) Daniyal to review the 2 waiting drafts: chatgpt-for-small-business (2,400 searches/month, difficulty 20) and best-ai-receptionist-for-small-business (260/month, difficulty 10); add their pending links from tools/blog/PLAN.md once live. (2) Check in Search Console whether the 2 not-indexed articles are now indexed. (3) Add relevant internal links to the Claude article (linked from 5 pages, ranks 74 for two keywords worth about 1,600 searches/month).
- Open issues: indexing status of /blog/ai-for-small-business/ and /blog/what-claude-can-do-for-a-small-business/ unconfirmed since the re-request (needs Search Console); no outside mentions or backlinks yet (needs Daniyal: LinkedIn company page, Clutch, Google Business Profile, directories); small tap targets still present on every page (about 19 to 24 links or buttons under 24 px, mainly a footer/breadcrumb issue in the baseline; low priority); no HSTS header (GitHub Pages limitation, optional Cloudflare). Closed: home page mobile LCP re-measured at 2.2 s after the font fix.

## 2026-12-15: fixes applied (after the baseline audit)
- Fixed: Google Fonts merged into one request per page; skip-link target now built into every page design (0 pages missing it); article photos get an 800 px version via srcset and card thumbnails use it; grey label colour #6F7D77 raised to #7D8B85 for contrast (axe: no WCAG A/AA violations on 8 sampled pages); About page scroll table keyboard-focusable; /solutions/ and /services/ai-business-automation/ titles shortened to 60 and 56 characters.
- Added: "Guides on <service>" section with 3 article cards on every service page (built automatically from each article's topic); founder section and Person schema (with LinkedIn sameAs, alumniOf) on About; Organization founder now points to the About Person by @id.
- Internal links to articles after the change: main guide 14 (was 7), chatbot 13, receptionist 11, pricing 7, Claude article 5 (was 4), Zapier 4 (was 3).
- Open issues: indexing requested again for /blog/ai-for-small-business/ and /blog/what-claude-can-do-for-a-small-business/ (check status); no outside mentions or backlinks yet (needs Daniyal: LinkedIn company page, Clutch, Google Business Profile, directories); home page mobile LCP to re-measure after the font fix; no HSTS header (GitHub Pages limitation, optional Cloudflare).

## 2026-12-15: baseline full audit
- SEO health score: 82/100 (see audit doc in the Nexora Studios project).
- Google Search Console (last 3 months): 33 impressions, 0 clicks, average position 36.2. 18 pages indexed, 2 "crawled, currently not indexed": /blog/ai-for-small-business/ and /blog/what-claude-can-do-for-a-small-business/.
- PageSpeed mobile: home 93 (LCP 3.2 s), receptionist article 95 (LCP 2.6 s, CLS 0.071). SEO 100, Best Practices 100.
- Open issues: Google Fonts stylesheet loaded 3 times (render-blocking, ~620 ms); skip-link target lost after hydration on 6 pages; service pages do not link to related articles; hero images not resized for phones; footer/breadcrumb tap targets under 24 px; About page has no founder/Person information; Organization schema has no sameAs; brand query "nexora studios" averages position 37.5 for this subdomain.
- Ubersuggest project "Nexora Studios AI" created with 25 tracked keywords (US, desktop, weekly refresh; next refresh 2026-12-21). First reading (2026-12-14): 4 of 25 in the top 100: nexora studios 39 (/about/), claude for business pricing 69, claude ai for small business 74, claude ai for business 74; 21 not in the top 100 (2 still pending, 2 marked unstable by Ubersuggest).

## 2026-12-15: self-hosted fonts
- GSC "page resources couldn't be loaded" on indexed articles were all Google Fonts files (fonts.gstatic.com, "Other error"), which Googlebot often skips. Harmless for indexing, but PageSpeed also flagged the Google Fonts CSS as render-blocking (~750 ms).
- Fix: fonts now self-hosted under /assets/fonts (latin, variable weight, OFL), two preloaded, Google Fonts links and CSP hosts removed (incl. 404 page).
- PageSpeed home (mobile) before: 93 / 100 / 100 / 100, FCP 1.7 s, LCP 3.2 s. After (commit 50c1089): 98 / 100 / 100 / 100, FCP 1.3 s, LCP 2.2 s, TBT 0 ms, CLS 0.
- Scheduled task "Nexora SEO fixer (every 4th day)" created; runs ~1 hour after the monitor on the same day.
