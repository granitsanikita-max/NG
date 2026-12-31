## 🧰 Skills to use here (run these — don't do it by hand)

- <b><code>research-doc</code></b> — runs this whole doc for you, start to finish, from real sources. <b>Start here.</b>
  - If you ARE <code>research-doc</code> reading this page, you're already running it — mark it ✅ in §20.
- <b><code>product-pulse</code></b> — what real people say about the exact product (X + Reddit).
- <b><code>agent-reach</code></b> — web / Reddit / forum / TikTok research + fact-checking.
  - First run <code>agent-reach doctor --json</code>. CLI not installed? Use the Firecrawl MCP (<code>firecrawl_search</code> + <code>firecrawl_scrape</code>) for the same jobs and log it as 🔁 in §20.
- <b><code>Firecrawl</code></b> — scrapes competitor sites.
  - = the Firecrawl MCP tools: <code>firecrawl_search</code> (find pages / snippets) + <code>firecrawl_scrape</code> (read a page; <code>formats: ["query"]</code> to pull specific facts).
- <b><code>playwright-skill</code></b> — walks competitor stores and pulls their offer, pages, and upsells.
  - Run it headless (<code>headless: true</code>; <code>npm run setup</code> once). If Playwright fails, use <code>browser-use</code> and say so.
- <b>Amazon trick:</b> paste 5★ reviews into ChatGPT → why people love it (your angles). Paste 1–2★ → their complaints (your objection list).
  - <b>How you (the AI) run this trick:</b> collect the reviews yourself and do the sorting yourself. Amazon review pages often need a login, so: <code>firecrawl_scrape</code> each top listing's /dp/ page (its top reviews + the "Customers say" summary) across 5–10 listings, and get 1–2★ wording via <code>firecrawl_search</code> (<code>site:amazon.com "[product]" "one star"</code>, + Walmart / Trustpilot), tagged SNIPPET. There's no ChatGPT step for you, and never pass reviews through a separate chat that strips the sources. Keep the <b>URL + star rating + date</b> for every review you use, so every quote stays traceable and countable. Log it in §20 as "Amazon trick ✅" (🔁 + why only if the /dp/ pages were walled too).
- <b>Forum tactics:</b> sort threads by <b>replies / views</b> to find the most-engaged ones; steal high-view thread titles as ready-made hooks / email subject lines.
  - How: <code>firecrawl_scrape</code> [old.reddit.com/r/\[sub\]/search?q=\[term\]&restrict\_sr=1&sort=comments](http://old.reddit.com/r/%5Bsub%5D/search?q=%5Bterm%5D&restrict_sr=1&sort=comments) (and forum lists sorted by replies) to find the most-engaged threads. Blocked? <code>firecrawl_search</code> <code>site:reddit.com/r/[sub] [term]</code> (+ <code>product-pulse</code>), rank threads by the comment count shown, tag SNIPPET. List the high-view titles in §14 as "Thread-title hooks".
- <b>SimilarWeb</b> — competitor traffic + audience demographics.
  - No SimilarWeb connector: <code>firecrawl_scrape</code> [similarweb.com/website/\[domain\]](http://similarweb.com/website/%5Bdomain%5D) — gives age + gender split (visits only as a range). Exact monthly visits + history: Winning Hunter <code>get_store_details</code> (no demographics). If SimilarWeb is blocked, mark §3 demographics INFERENCE.
- <b>Audit first:</b> before researching, study your current page (or the control you're modeling) and note what's weak.
- <b>Winning Hunter</b> — <code>search_facebook_ads</code> (<code>sort_by: longestrunning</code> = proven) · <code>get_store_details</code> (traffic, revenue, time in business, installed apps) · <code>get_store_top_ads</code> · <code>find_similar_shops</code> + <code>brief_competitor</code> (expand the competitor list) · <code>search_exploding_topics</code> (§0B fallback only) · <code>search_tiktok_products</code> / <code>get_tiktok_product</code> · <code>search_tiktok_ads</code> · <code>search_google_ads</code>. Big ad-search results often save to a file — read them with <code>jq</code>, not the whole file.
- <b>Facebook Ad Library</b> — catches advertisers Winning Hunter misses and proves which region / language an angle is or isn't run in. Browse [facebook.com/ads/library](http://facebook.com/ads/library) with <code>playwright-skill</code> / <code>browser-use</code> (set the country + "All ads"). A <code>facebook</code> connector / Ad Library API only returns normal product ads for EU / UK — use it for EU / UK only. Library won't render headless? Prove region / language with Winning Hunter <code>search_facebook_ads</code> (<code>keyword</code> + <code>countries: [target]</code> + <code>languages</code>), once for the target region and once for others, and log 🔁.
- <b>TikTok + Google / Amazon / Etsy</b> — the rest of the competitor + white-space sweep: TikTok ads via Winning Hunter <code>search_tiktok_ads</code> (pass <code>countries</code>) · Google ads via <code>search_google_ads</code> (pass <code>country</code> / <code>domain</code>) · Amazon / Etsy via <code>firecrawl_scrape</code>.
- <b>A tool here isn't available?</b> See rule 2 at the top (substitute, name it, never silently skip).

<b>Where each skill is REQUIRED (every run):</b>

| Skill / tool | Must run in |
| --- | --- |
| <code>research-doc</code> | The whole page — it runs this page top to bottom |
| Audit first | Right after Pre-0 (your current page — or, for a new product, the highest-traffic competitor page a quick search turns up; §1 re-checks it). Output in Doc 1, right after Pre-0: the URL audited + what's weak |
| <code>product-pulse</code> | §2C · §10 · §14 · §20 |
| <code>agent-reach</code> | §2C · §5 · §10 · §10B · §12 · §18 · §18B · §20 (research + fact-check) |
| <code>Firecrawl</code> (MCP: <code>firecrawl_search</code> · <code>firecrawl_scrape</code>) | §0B · §1 · §2C · §5 · §10B · §13 · §13B · §15 · §18B (+ every <code>agent-reach</code> job if its CLI isn't installed) |
| <code>playwright-skill</code> | Audit first · §0B (Google Trends) · §1 (funnels + Ad Library) · §2 (Ad Library region check) · §15 (every product page, offer, cart, checkout) — <code>browser-use</code> if it fails |
| Amazon trick | §2C · §10 · §10B · §11 |
| Forum tactics | §2C · §5 · §14 · §18 |
| SimilarWeb | §1 (traffic) · §3 (demographics) |
| Winning Hunter | §0B · §1 · §15 (<code>get_store_details</code> apps → upsell apps) |
| Facebook Ad Library | §0B · §1 · §2 |
| TikTok + Google / Amazon / Etsy | §0B · §1 · §2 · §15 |
| Google Trends | §0B |
| Notion connector | Funnel Map (open the Funnel Selection Board) · §15 (open the Offer Build reference) |
| Google Drive | Delivery: the folder, the 4 Docs, the §2C Sheet |

