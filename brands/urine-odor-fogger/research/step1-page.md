<i>Learn everything about the customer — better than they know themselves. Every other step is built on what you find here. Do this first, every time.</i>

<b>⬅️ You start with:</b> a product to sell.

<b>✅ You're done when:</b> all 4 research docs are filled in — every section on this page done, in order, from real data — AND §20 Verify has passed (self-approved). Not before.

<callout icon="📂" color="blue_bg">
<b>Output = 4 Google Docs, not one.</b> One Google Drive folder per product: "\[Product\] — Step 1 Research (date)". Work this page top to bottom, in order — but write each section into the doc it belongs to (below), so nothing gets buried. Every doc opens with the Drive folder link, then <b>Top 5 takeaways</b> — written after §20 B–C's corrections and before §20 D, each one = a specific finding + its number or quote + the decision it forces (e.g. "71% of snippets are solution-aware → lead with the mechanism"); never a section summary. Every doc ends with its own <b>Sources</b> list (every URL used in that doc).

<b>📊 Doc 1 — Market & Competition</b> (is there money + where's the opening?): Pre-0 Economics & KPIs · Audit first · 0 · 0B · 1 · 2 · 5 · 7 · 8

<b>👤 Doc 2 — The Customer</b> (who she is + what she says): 2C data bank summary · 3 · 3A · 10 · 10B · 14 · 18

<b>🧠 Doc 3 — Persuasion</b> (what she must believe + how we get her there): 6 · 9 · 9B · 11 · 12 · 13 · 13B · 16 · 17 · 18B

<b>🎯 Doc 4 — Brand, Offer & Funnel</b> (what we build + what we say): 2B Compliance · 4 · 4B · 15 · Funnel Map · 20 Verify report

<b>Plus:</b> the full §2C customer data bank as a Google Sheet in the same folder.

<b>Top of each doc, in this order:</b> Drive folder link → Top 5 takeaways → then Doc 2: the §2C summary · Doc 4: the shaded 2B SAY / DON'T SAY table.

<b>Format:</b> phone-friendly — a big bold header for every section, smaller headers for sub-parts, short blocks over wide tables. Then <i>offer</i> (don't force) to write the 4 docs back into Notion as 4 sub-pages under one product page.

<b>How to deliver (Drive):</b> (1) create the folder FIRST (<code>create_file</code>, <code>contentMimeType: application/vnd.google-apps.folder</code>) and keep its link for the top of each doc · (2) write all 4 docs locally as .md as you go — Drive files can't be edited after upload · (3) only after §20, convert each .md to HTML (<code>pandoc</code>, or Python <code>markdown</code> with the tables extension) and upload that HTML once (<code>parentId</code> = folder, <code>contentMimeType: text/html</code> → Google Doc) and the §2C CSV (<code>text/csv</code> → Google Sheet) · (4) save each doc as a .md file too (<code>contentMimeType: text/markdown</code> + <code>disableConversionToGoogleType: true</code>) and send them with your final message, with all the links.

<b>These deliverables override anything else</b> — including older instructions inside the <code>research-doc</code> skill file.
</callout>

<callout icon="⚠️" color="red_bg">
<b>NON-NEGOTIABLE — read before every run.</b>

<b>1 · Go in order. Every run, every time.</b> Start at the top of this page and work down, section by section, line by line: Pre-0 → Audit first → 0 → 0B → 1 → 2 → 2B → 2C → 3 → 3A → 4 → 4B → 5 → 6 → 7 → 8 → 9 → 9B → 10 → 10B → 11 → 12 → 13 → 13B → 14 → 15 → 16 → 17 → 18 → 18B → Funnel Map → 20 (Verify always runs LAST, over everything). There is no §19. Never skip ahead, never skip a section, never skip a line inside a section. (Collecting research in parallel per "Run it as a workflow" is allowed — the WRITING stays in order.) ("Do this first" on §1 means: before every customer / strategy section below it.)

<b>2 · Run EVERY skill and tool on this page — all of them, every run.</b> Not "if needed," not "just the main ones." Every skill in 🧰 Skills to use AND every tool named inside a section (Google Trends, Winning Hunter tools, <code>jq</code>, the Notion connector…) is mandatory. The "Where each skill is required" table below says where each one runs. A skill is down or needs a key? Use the closest substitute and say which — never silently skip. Fallbacks — anything named "if X fails / is blocked / isn't installed," or limited to a region — run only when that condition is true.

<b>3 · Prove it at the end.</b> The §20 hand-off lists EVERY skill / tool on this page with ✅ ran · 🔁 substitute (which one) · ➖ not needed (why — fallbacks only) · ❌ couldn't (why). A skill missing from that list = the run is NOT done.

<b>4 · Draft → lock.</b> §2, §4, and §4B are DRAFTS when you first reach them (the word "LOCK" inside §4B means this lock). You LOCK them at the end of §11, once the 1★ reviews and objections are mined. The §9 One Belief is a draft too — rewrite it at the end of §13, once the mechanism is set.
</callout>

## The one rule

Every answer must come from a real source — Reddit, Amazon reviews, forums, TikTok, competitor pages. No guessing. Not sure? Check it with <code>agent-reach</code> before you trust it.

## 📏 Standards for every section

- <b>Every line on this page is a requirement</b> (rule 1 at the top) — every heading, bullet, sub-bullet, and instruction gets done; nothing dropped or merged.
- <b>Painkiller in a proven market.</b> The wedge must be a specific, painful PROBLEM for a large, desperate group that already pays to fix it.
- <b>Sourced or it doesn't ship.</b> Behind every pain, objection, competitor, belief, and mechanism: a <b>verbatim quote + the source URL</b>. Never invent a quote, stat, competitor, or run length. Can't verify it? Say so — don't pad.
- <b>Source tags:</b> every quote, number, and claim carries a tag pointing to its source — <code>[S1]</code>, <code>[S2]</code>… — matching the numbered Sources list at the end of that doc (URL · platform · date). Also mark how solid it is: <b>VERBATIM</b> (page opened, wording confirmed) · <b>SNIPPET</b> (search-result text — confirm before live creative) · <b>DATA</b> (a tool's estimate, e.g. Winning Hunter revenue) · <b>INFERENCE</b> (your reasoning, no source — keep these rare and always labelled).
- <b>Count it, don't guess.</b> Every pain, desire, objection, failed solution, trigger, misconception, and belief comes from the §2C customer data bank and is <b>ranked by how many real snippets mention it</b> (e.g. "31 of 142"). No count = no ranking. <b>List every distinct one — exhaustive first, then ranked:</b> pains · desires · needs · objections · failed solutions · triggers · misconceptions · beliefs she holds · emotional states → capture EVERY distinct item the data shows, each with its count, highest-first; never a tidy one or two. A list that comes back with only 1–2 items means you under-collected — go back to the bank. (Exception: the §9B chain keeps persuasion order — show each belief's count next to it.)
- <b>Minimums are targets, not quotas.</b> Fewer real ones exist? Give the real number + why — never pad with invented or weak items.
- <b>Search snippets:</b> Reddit / Amazon / Facebook often block full-page fetch. Search-result snippets are real text — quote them, but flag them so the exact wording gets confirmed at the URL before it goes into live creative.
- <b>Tight, and every section ends in a decision:</b> the answer + the evidence + a <b>"So What → do this"</b> line. No essays.
- <b>List sections give the FULL set, not one example</b> — real customers have a dozen pains, objections, failed solutions. List them all (with quotes), tightly.
- <b>Be decisive.</b> Commit to the market / wedge yourself, with evidence — lead with the pick + why, runner-up in one line. Never hand back a "which one?" menu. If Nikita hands you a market, pressure-test it honestly. If no big painkiller market exists, say so plainly instead of forcing a weak wedge.
- <b>Run it as a workflow:</b> decide the painkiller MARKET first (§1–§2 draft). Then fan out one deep agent per area to COLLECT research in parallel (competitors + offers + white-space sweep · customer data bank / voice / beliefs / worldview / failed solutions · authority + science + compliance + mechanism · features / triggers / history). Every agent researches the CHOSEN market, not the generic product, gets the exact text of the sections it collects for (never a summary), and returns findings with quotes + URLs. Then YOU write every section in page order from what they return — no section skipped, none written out of order — then run §20 last.
- <b>"She" = the ICP,</b> whatever the buyer's real gender. Never assume female — follow the data.
- <b>Report corrections honestly.</b> If verification kills an earlier conclusion, say it was wrong and what replaced it — never quietly drop it.
- <b>Research + write only.</b> Never touch live ad accounts or spend. Never place an order or enter payment details on any site.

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

## Fill these out, in order

<p>
<b>Pre-0 · Economics & KPIs (ask Nikita FIRST, before any research)</b> — Get: <b>target country / region + language</b> (every "target region" check below uses this — never guess it) · <b>your current product page / store URL</b> (if any) · <b>supplier product link</b> (real price + full spec / feature list — §17 needs it) · <b>landed cost per unit</b> (product + shipping + fulfilment) · <b>planned selling price</b> + offer shape (single / BOGO / bundle) · <b>processing %</b> (default 3%). ⚠️ Use the REAL supplier price — never the fake AliExpress "welcome deal" first-order teaser. Then show a <b>KPI table</b> (real math, show the formulas) for each offer variant — metrics as rows, offer variants as columns (max 4), formulas under the table:

- <b>Nikita = the person running this.</b> Wait for his answers. Can't ask in this run? Use what the request already gives. Missing costs are fine (see below) — a missing target region is NOT: stop and ask.
- <b>Contribution margin \$</b> = Price − landed − processing − other (the most you can pay per order and break even).
  - Spelled out: CM \$ = Price − (landed per unit × units in the order) − (processing % × Price) − other per-order costs (packaging etc.; 0 if none).
- <b>Contribution margin %</b> = CM \$ ÷ Price.
- <b>Break-even ROAS</b> = 1 ÷ CM% (= Price ÷ CM \$). <b>Break-even CPA</b> = CM \$.
- <b>Target ROAS / CPA at \~20% and \~30% net</b> — the "scale" line and the "kill" line.
  - Formulas: <b>Target CPA at n% net</b> = CM \$ − (n × Price). <b>Target ROAS</b> = Price ÷ Target CPA. "Price" = the full order value of that offer variant (a bundle = the whole order). If CM% ≤ n, that target is impossible — say so.
  - <b>Scale line</b> = the \~30% net CPA (at or under it → scale). <b>Kill line</b> = the \~20% net CPA (consistently above it → fix or kill). Show break-even next to both.
- No costs yet? Flag it, keep going, and add a reminder just above Doc 1's Sources list to send COGS to finish the table.
</p>

<p>
<b>0 · Product & core problem</b> — One line: what it is, the ONE problem it solves, who for. Everything hangs off this. Make sure the market that you are going to sell to is really needing a solution to there problem not just a want this will make the market actually passionate since they have a real big problem that they are needing help for. not just bringing it to a market that might want it.

- <b>Mass desire test (Schwartz):</b> you can't create desire — only channel one that already exists. Score the desire behind this problem 1–5 on <b>urgency</b> (how badly she wants it fixed now) · <b>staying power</b> (does it keep nagging her, or fade?) · <b>scope</b> (how many people feel it). Give real evidence for each score. Low scores = a weak market — say so.
</p>

<p>
<b>0B · Demand & Seasonality (real numbers, not vibes)</b> — Prove there's money here, and WHEN.

- <b>Search trend:</b> Google Trends for the problem + the product (5 years, target country) via <code>playwright-skill</code> / <code>browser-use</code> (Firecrawl gets blocked) — rising / flat / dying + the peak months. Blocked? Use Winning Hunter <code>search_exploding_topics</code> (volume + monthly history + growth), label it "not country-filtered", and log it in §20.
- <b>Marketplace demand:</b> Amazon — top listings' review counts + "bought in past month" badges (<code>firecrawl_scrape</code> the Amazon search-results page with <code>formats: ["query"]</code>). TikTok Shop — units / sales via Winning Hunter (<code>search_tiktok_products</code> with <code>country: [target]</code> → <code>get_tiktok_product</code> slices "metrics" + "history"; target country not covered? say so).
- <b>Ad demand:</b> how many advertisers are running this product / problem right now (Winning Hunter <code>search_facebook_ads</code>: 3–5 keywords — product, problem, 2 synonyms — with <code>countries: [target]</code>; page with the <code>scroll</code> cursor until no new advertisers appear, max 5 pages per keyword; de-dupe advertisers with <code>jq</code>; report the count + the queries used — plus the Facebook Ad Library) and how long the longest have run.
- <b>Verdict:</b> growing / stable / declining · peak months · launch-timing call. Every number gets its source + date.
</p>

<p>
<b>1 · Competitor scan (do this first)</b> — Reverse-engineer what's already working; never copy it. Confirm real demand exists (winning ads / scaled stores are out there).

- <b>Long-list first:</b> before picking, list EVERY advertiser / store selling this found across all sources (name · URL · # active ads · longest-running ad · region). Expand it with Winning Hunter <code>find_similar_shops</code> (each competitor's domain) + <code>brief_competitor</code>. Aim for 10+, or give the real number and why. The 3 direct picks below = the 3 with the most proven spend (longest-running + most active ads).
- <b>Pick 3 direct competitors</b> (same/similar product, same market, actively running paid ads). For each, capture:
  - <b>Shop signals:</b> monthly traffic · how long in business · # active ads · <b>longest-running ad</b> (= proven) · <b>most-duplicated ad</b> (= their real winner) · other pages running ads to the same domain (= whitelisting / creator angle).
    - Most-duplicated: Winning Hunter <code>search_facebook_ads</code> with <code>keyword: [domain]</code>, <code>searchkeyword: "landingurl"</code>, <code>min_duplicates: 2</code>, <code>sort_by: longestrunning</code> — the creative with the most duplicates = their winner.
    - Traffic: <code>get_store_details</code> covers Shopify stores only — not Shopify / not found → the SimilarWeb range, labelled.
  - <b>Ads:</b> the pain (or desire) they lead with · their mechanism · the avatar · the creative format (UGC / native / static / animation) · the hooks/ideas that repeat across ads.
    - Log at least their top 10 ads (<code>get_store_top_ads</code> with their domain — <code>platform</code> meta, then tiktok / google — + <code>search_facebook_ads</code> <code>sort_by: longestrunning</code>). One row each: ad URL · start date · days running · format · what it leads with (plain claim / bigger claim / mechanism / upgraded mechanism / identity) · hook (first line). Keep it as one ad-log file — §8's counts and the TAKEN map come from it.
  - <b>Funnel:</b> where the click goes (PDP / advertorial / listicle / quiz) and the one job that page does.
  - <b>Offer:</b> price · guarantee · bonus · bundle · upsell — and where it's <b>weak / missing</b> (that's your opening).
- <b>Then 3 indirect competitors</b> — take the dominant pain/desire/avatar you found and search the <b>PAIN, not the product</b> (magnesium → search "inflammation") to find bigger brands selling to that same pain. Steal what's working there; it's less saturated in your category.
- <b>Map competitors thoroughly</b> — Winning Hunter (longest-running ads + store details + top ads) + Facebook Ad Library + TikTok + Google / Amazon / Etsy. <b>Re-check Audit first:</b> if the highest-traffic competitor isn't the page you audited, audit it too and update Doc 1. Then write a <b>TAKEN map</b> covering the whole long-list, one line per incumbent: owned angle + region + active / abandoned.
</p>

<p>
<b>2 · Your gap (Purple Ocean)</b> — The one angle nobody else is hitting, built on Section 1 (change the angle on demand that's already proven — don't invent a market no one buys). Find your edge from three gaps, in this order:

- <b>1. Creative-format gap</b> — a format competitors are barely using (native when all are polished; UGC / animation when all are static). Take a proven message, express it in a fresher format.
- <b>2. Mechanism gap</b> — a faster / easier / better "how" (e.g. "clears it in 30 minutes"). Speed or ease becomes the differentiator.
- <b>3. Avatar gap</b> — a buyer no one targets (mouth spray → cigar smokers, not students). Rebuild the creative + page around that avatar.

Pick the first gap you can genuinely win.

- A format or mechanism gap is HOW you attack — the wedge you commit must still name the MARKET (who + their painful problem) that passes the gate below.
- <b>Check all three first:</b> one line per gap with the §1 evidence for or against it (which competitor ads prove it's open or closed) — then pick.
- <b>The Purple Ocean Gate — the gap must pass ALL of this before you commit:</b>
  - <b>PAINKILLER</b> — a specific, desperate, under-served PROBLEM (not a "nicer \[product\] for \[broad audience\]" want). The market must genuinely NEED a fix (§0).
  - <b>A MARKET, not an ANGLE</b> — a market = a large group bound by one massive painful problem they'll pay to solve (a whole brand + 20 ads). An angle = one entry scenario (one ad). If you wrote a single occasion, zoom out to the market behind it.
  - <b>2 automatic fails:</b> (1) vitamin ("a nicer \[product\]") · (2) angle-as-market (a single scenario).
  - <b>Before you commit the draft, answer in writing:</b> "Which competitor is already running this exact angle, and where?" If one does, that is not a fail — write down how ours will be different.
  - <b>Commit</b> — lead with your pick + the evidence; note the runner-up in one line.
</p>

<b>2B · (removed)</b> — compliance/claims guideline section deleted per operator request, 2026-11-03.

<p>
<b>2C · Customer data bank (build it BEFORE §3 — every customer section from §3 to §18 is pulled from it)</b> — Collect what real people actually say about this problem, this product, and the alternatives they've tried.

- <b>How much:</b> at least <b>100 snippets, aim for 150+</b>, from at least <b>4 source types</b>: Reddit · Amazon 1–2★ AND 4–5★ reviews · TikTok / YouTube comments · forums / Trustpilot / Facebook groups · X (via <code>product-pulse</code>). Use the forum tactics + Amazon trick above to collect it. TikTok / YouTube comments: <code>playwright-skill</code> on the video URL, scroll to load the comments, save the text — won't load? say so and use the other source types. Can't reach 100? Report the real number and why — never pad.
- <b>Every snippet:</b> the verbatim quote · URL · platform · date · star rating (if it's a review) · tags: pain · desire · need · objection · failed solution · trigger · misconception · belief · emotional state · awareness stage · burned / skeptical · authority they trust · buyer group (who's posting) · great phrase.
- <b>Keep it as a file from the first snippet:</b> one local CSV, one row per snippet (quote · URL · platform · date · stars · one column per tag). Every parallel agent writes the same columns. Merge + remove duplicates (same URL + quote) before counting. Every count on this page is a script / <code>jq</code> tally of that file — never an estimate. Paste the tally into Doc 2 as the summary below (top 10 per tag) — the full counts stay reproducible from the CSV. This same file is uploaded as the §2C Sheet.
- <b>Count:</b> tally every tag. Every customer list from §3 to §18 (pains, desires, needs, objections, failed solutions, triggers, misconceptions, beliefs, emotional states, authorities, sub-avatars) is ranked by these counts.
- <b>Save it:</b> the full bank becomes the Google Sheet in the product's Drive folder (one row per snippet — uploaded at delivery, after §20). Doc 2 opens with the summary: snippets per source type + the top 10 of each tag — one line per tag (<code>Pain: item (n) · item (n) · …</code>), no quotes there (the quotes live in their sections).
</p>

<p>
<b>3 · Ideal customer (ICP)</b> — Exactly who she is: demographics + mindset + situation. One real person, not "everyone."

- <b>Worldview (write as one of them):</b> capture her <b>religious · political · social · economic</b> attitudes + <b>prejudices / stereotypes</b> (what she rolls her eyes at, who she thinks "gets it"). Mirror these so the copy reads like a familiar voice, not an outsider. Sum her core view of <b>life, love & family</b> in 1–3 sentences.
- <b>Required fields:</b> age range · life stage · household · income band · job type · country / urban-rural · a typical day when the problem hits. Next to each field: the §2C snippet count or SimilarWeb figure behind it. Any field with no data = INFERENCE. Every worldview line quotes at least one §2C snippet or is marked INFERENCE.
</p>

<b>3A · Sub-avatars (the scale targets)</b> — §3 is who you launch to. Now list the <b>3–5 OTHER real buyer groups</b> the §2C data bank shows (different ages, jobs, situations, gift-buyers…) — the ones you'll target once the store gets its first buyers and you start scaling. For each: who they are · their #1 pain in their own words (quoted + sourced) · how big the group looks (how many §2C snippets come from them) · where they gather (subreddits, groups, interests) · the angle that would open them. Rank them. Every sub-avatar must come from real data — no invented personas.

<p>
<b>4 · Contrast</b> — Do the opposite of the market. Stand out like black letters on white paper. Name the exact contrast.

- <b>How:</b> take the 5 things nearly all §1 competitors do the same way (visual style · tone · claim type · offer shape · page format). For each: the evidence + your exact opposite. §4 = execution contrast; §4B = identity — don't repeat §4B here.
</p>

<p>
<b>4B · Brand Positioning System (how to actually stand out — run this for every product)</b> — A different <i>ad angle</i> is not enough in a saturated market. When you can't outspend the incumbents, you win by owning a whole-brand IDENTITY they structurally can't copy. Don't sell the product's benefit — build a brand people JOIN. Model: Liquid Death — a zero-differentiation commodity (canned water) that beat billion-dollar giants on identity + attitude alone, not on product. Research and LOCK these for the product before you build anything:

- <b>The Enemy</b> — what/who is the brand against? Usually the dishonest / lazy / corrupt way the whole category currently operates (fake experts, hidden fees, overclaiming, the thing that quietly screws the customer). A brand with an enemy is a brand people rally to. Find the enemy inside the category's own 1★ reviews and repeated complaint patterns.
- <b>What we stand FOR</b> — the belief / truth we'll tell that the category won't (even when it costs us a sale). This is the identity the customer <i>adopts</i> by buying from us.
- <b>The Attitude</b> — the personality + tone NO incumbent occupies (if they're all warm / soft / polished → be blunt / funny / raw; if all clinical → be human). Attitude is the moat: a big corporate operation can't authentically switch into it.
- <b>The Uncopyable Test</b> — ask: "if the #1 competitor tried to adopt this positioning tomorrow, would it INDICT them or make them look insane?" If yes → real moat. If they could just bolt it on (a discount, a feature, a nicer photo) → it's not positioning, keep digging.
- <b>Whole-store thread</b> — the position must live on EVERY surface, not one ad: the name, the About-page manifesto, the product-page proof, the offer / guarantee, which reviews you show, the voice. If it only lives in the ad, it's an angle, not a brand.
- <b>Weakness-as-weapon</b> — being small / new / broke is an ASSET here: underdog vs. rich incumbents = David vs. Goliath, and people root for David. Name how the brand's limitation becomes its story.
- <i>Guardrails:</i> (1) you must actually BE what you claim — a hypocritical position detonates harder than none; (2) attack the category PATTERN, never name-and-shame a specific competitor (defamation risk).
- <b>Output (lock one line):</b> "We are the \[attitude\] brand that stands FOR \[truth\] and AGAINST \[enemy\] — the \[category\] for people who \[identity\]." Everything downstream (§13B story, §14 voice, the offer, the store) executes this one line.
</p>

<p>
<b>5 · Awareness level</b> — Where is she: Unaware → Problem → Solution → Product → Most aware? Each level is spoken to differently. Then pick the funnel that moves her to buy.

- Here, name the funnel type her stage needs; the final pick is made once, in the Funnel Map.
- <b>Measure it, don't guess (two ways):</b> (1) <b>Discourse-volume proxy</b> — search "\[problem\] + Reddit" (and forums). Pages and pages of threads = she clearly knows the problem (at least problem-aware); barely any threads = low awareness (unaware/problem-aware) → you'll have to build the problem before you sell. <i>How burned / skeptical she is gets measured in §8, not here.</i> (2) <b>Real-data split</b> — sort the §2C snippets by stage and count them: "what is this / why does this happen" = problem-aware · "does \[solution type\] work? / what actually helps?" = solution-aware · "\[brand\] review / is \[brand\] legit?" = product-aware · "best deal / discount code for \[brand\]" = most aware. Report the counts as a <b>% split across the 5 stages</b>, so you enter where the MAJORITY actually sits (most-aware is almost always the smallest slice). Unaware people don't post — that slice can only be estimated, so label it INFERENCE.
- <b>Low awareness? Bridge a symptom → the problem.</b> When the market doesn't know the problem exists, don't sell the problem cold. Find a <b>symptom she already notices and already wants gone</b> (or one that becomes urgent once she learns what it means), then walk her: symptom → hidden problem → your product. Hunt symptoms in the research (Google AI-overview for "signs of \[problem\]", then "\[symptom\]" + Reddit) and pick the ones that (a) she'd act on anyway, or (b) turn scary once tied to the real cause.
  - No AI-overview tool: <code>firecrawl_search</code> "signs of \[problem\]" → read the top medical / expert pages (e.g. Mayo Clinic, Cleveland Clinic, NHS), then search each symptom + Reddit.
</p>

<b>6 · Consciousness level</b> — Her <b>emotional state</b>: where she sits on the [Map](https://substackcdn.com/image/fetch/f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fbucketeer-e05bbc84-baa3-437e-9518-adb32be77984.s3.amazonaws.com%2Fpublic%2Fimages%2F6869b8ab-b480-4897-854f-6525d7b26cc9_3573x3195.jpeg) ladder right now (Shame · Guilt · Apathy · Grief · Fear · Desire · Anger · Pride) and where the copy moves her (Courage → Neutrality → Willingness → Acceptance). Use the emotion names only — <b>ignore the numbers on the map</b> (they aren't real science and never go in copy). Back her current state with real quotes + the §2C emotional-state tag counts (e.g. Fear 38 · Shame 21 · Apathy 9). (Awareness = how much she knows. Consciousness = how she feels about it.)

<p>
<b>7 · Funnel level</b> — Top, middle, or bottom — where this traffic sits.

- "This traffic" = the cold traffic your launch ads will reach (the §3 ICP at her §5 stage). State the level and what it means for the ad's job and the first page (pre-sell vs. straight to the product page).
</p>

<p>
<b>8 · Sophistication stage</b> — How tired the MARKET is ([map](https://swipefile.com/wp-content/uploads/2020/07/stages-of-market-sophistication.png)). Skepticism rises with every level (more time + more buying experiences = more burned). Match your marketing to the level:

- <b>Level 1 — Birth of the market:</b> just make the claim.
- <b>Level 2:</b> make the claim BIGGER than the competition's.
- <b>Level 3:</b> introduce a <b>mechanism</b> — a logical reason WHY your claim is achievable (Section 13).
- <b>Level 4:</b> create a BETTER mechanism, or an upgraded version of the previous one.
- <b>Level 5:</b> skepticism is at the max — she no longer believes in ANY mechanism. New advanced strategies must be activated: sell <b>identification</b> (who she is + what the brand stands for, §4B), not another mechanism.
- <b>Prove the level, don't pick it by feel:</b> classify every §1 competitor ad you captured by what it leads with (plain claim · bigger claim · mechanism · upgraded mechanism · identity) and count them (e.g. "14 of 22 lead with a mechanism"). Add the §2C count of burned snippets ("tried everything" · "scam" · "nothing works"). State the level + the evidence.
</p>

<p>
<b>9 · Beliefs: now → needed</b> — What she believes now vs. what she must believe to buy. Map how to change it. Pull from real reviews/forums/Reddit.

- <b>The One Belief (Evaldo Albuquerque):</b> sum the whole sale in one line before you write §9B — "This new opportunity — \[name the opportunity\] — is the key to \[her #1 desire by §2C count\], and it's only attainable through \[your mechanism — working name now\]." Every belief in §9B leads to this one. It's a DRAFT here: rewrite it at the end of §13 with the final mechanism.
</p>

<p>
<b>9B · The Belief Chain (North Star)</b> — the <b>≤6 beliefs</b> she MUST hold before she'll buy, written as <b>"I believe that…"</b> statements, in order. This is the destination you lead her to <i>before</i> you mention the offer — every line of copy walks her one step closer. Marketing = changing what she believes now into these. Build it from the research (believe now → the gap → the belief that unlocks the buy).

- Each belief: what she believes now (quote + §2C count) → the belief she needs → the proof that moves her (§11 / §13 proof list — fill from §11 / §13 when written; §13's last bullet re-checks §9B).
</p>

<p>
<b>10 · Everything about the ICP</b> — Pains · objections · needs · core desires / dream outcome · misconceptions · mindset (psychographics) · key experiences & moments · and what she's already tried and failed (failed solutions). All from real reviews / forums / Reddit / Amazon — no assumptions.

- <b>Pulled from the §2C data bank — list every distinct one, then rank</b> — every pain, desire, objection, need, and misconception in the data gets listed (all of them, not a top handful), each showing how many snippets mention it, highest first, with its 1–2 best quotes + sources. §10B (failed solutions) and §11 (objections) go deeper and refer back to these items by name — never re-paste the same quote.
- <b>Past victories + failures:</b> where she's WON before (what worked, even briefly — shows what she already believes works + gives you aspirational proof) AND where she's FAILED (the let-downs that made her cynical).
  - Product failures → refer to §10B items by name. Only add here the failures that weren't a product (a diet, a doctor visit, a habit change).
- <b>Goals — near + far:</b> her short-term wins (what she wants this week/month) AND her long-term dream outcome. Hit both — the near-term win earns the click, the long-term dream sells the identity.
- <b>The 4 forces (Jobs-to-be-Done — she only switches when Push + Pull beat Anxiety + Habit):</b> <b>Push</b> — the pain pushing her away from what she does now · <b>Pull</b> — the dream pulling her toward something new · <b>Anxiety</b> — her fears about the NEW thing (will it work, is it a scam, will it fit, is it a hassle) · <b>Habit</b> — what keeps her stuck with the old way (comfort, sunk cost, "it's fine for now"). Anxiety + habit are why people DON'T buy — each one gets answered in §11.
</p>

<p>
<b>10A · Desire Ladder (surface → core) — run on ALL desires, every time</b> — Ranking desires by raw §2C count tells you the desire she <i>says</i> most, not the one that actually drives the buy — so ladder every one. For <b>each</b> surface desire from the §10 list (all of them, not a top handful), ask <b>"why does she want that?"</b> → answer in her words → ask again → 3–5 times, until you hit a <b>core human driver</b> (status · belonging/connection · security · freedom/autonomy · control/certainty · identity/self-image · significance · love · self-worth · time — plus any the data shows). Stop a ladder when the next "why" just repeats the last answer — that's the root.

- <b>Ladder them ALL, extract every core</b> — run the ladder on every surface desire you can get from §2C and pull out <b>every distinct core desire</b> that surfaces. Don't force them down to one or two; multiple real core drivers is the point — capture all of them.
- <b>Then rank the cores</b> — once every desire is laddered, tally how many surface desires + §2C snippets roll up into each core driver and rank the cores highest-first. This ranked core list is what actually drives her — stronger than the surface ranking.
- <b>Anchor every rung in data</b> — each "why" = a §2C snippet (quote + count) or marked INFERENCE. Never invent a deeper motive the data doesn't show.
- <b>Output:</b> (1) the full map — <code>surface desire (n) → why → why → CORE DRIVER</code> for every desire; (2) the <b>ranked core-desire list</b>, each core with its rolled-up count + the surface desires feeding it.
- <b>Wire it in</b> — the surface desire = what the hook/ad says (she recognizes it); the <b>top cores</b> = what §4B identity, §9 One Belief and §13B story resonate on (why she buys). Repoint the §9 One Belief at the <b>#1 core</b> desire, not the top surface one.
- Mirror of §13: §13 ladders the <i>problem</i> to its root cause ("why is this happening?"); this ladders the <i>desire</i> to its root ("why does she want this?"). A launch needs both.
</p>

<p>
<b>10B · Existing Solutions Teardown</b> — tear apart every alternative she already uses:

- <b>What she uses now</b> — all of it (competitors, DIY, home remedies, doing nothing).
- <b>What she LIKES about it</b> — keep this in your offer too.
- <b>What she DISLIKES about it</b> — this is your differentiation.
- <b>Horror stories</b> — the worst experiences people had with those solutions (grab the real quotes — they go straight into copy).
- <b>Do they even believe these solutions work?</b> — if YES, you've got more convincing to do; if NO, capture exactly why they gave up.
- <i>Source: Amazon 1★ + 5★, forums, Reddit.</i>
- Rank the alternatives by §2C failed-solution count; at least 1 sourced horror-story quote + 1 like / dislike quote for each.
</p>

<p>
<b>11 · Objections → answers (2 columns)</b> — Every worry you don't answer, she answers for herself, then leaves. For each: say the worry in her own words → kill it with proof (guarantee, a number/study, a testimonial from someone like her, a demo, or an honest trade-off). Run this checklist so none slip through: price · "will it work" · "for someone like me" · trust/scam · ease of use · upkeep/cost · time to results · returns/guarantee · looks. <b>Power move:</b> raise the product's most obvious flaw first, then flip it — it reads as honesty. <i>(Amazon 1–2★ mining fills this fast.)</i>

- <b>Rank + reality-check:</b> list objections highest §2C count first. Tag every proof <b>HAVE NOW</b> · <b>CAN CREATE before launch</b> (a demo to film, a guarantee, a spec photo) · <b>DON'T HAVE</b> (e.g. reviews for a new store). An objection whose only answer is DON'T HAVE is flagged OPEN, not answered. The count + proof tag go inside the answer cell, so it stays 2 columns.
- <b>Now LOCK §2, §4, and §4B:</b> go back and update them with what §10–§11 found (the enemy and the real gap live in the 1★ reviews and objections). Write what changed from the draft — and if the MARKET itself changed (not just the angle), redo §0–§11 for the new market (re-run the §2 gate) and say so.
</p>

<p>
<b>12 · Authority figure</b> — Who SHE actually trusts in this niche (don't assume a doctor). Borrow that trust in your store + copy.

- List the top 3–5 by §2C count. For each: name · type (doctor / creator / community figure / fellow sufferer) · reach · a quote showing she trusts them + URL · how the store can borrow that trust without implying they endorse you.
</p>

<p>
<b>13 · Unique mechanism (UMP → UMS)</b> — The logical reason this product works when everything she tried didn't. It becomes the spine of the ad + advertorial later. <b>This step is RESEARCH:</b> find, document and prove the mechanism in full — don't write final copy here. The more crowded the market (§8), the more this matters, and in a crowded market the <b>clearest</b> mechanism wins, not the cleverest.

- <b>What a mechanism IS:</b> an explanation that answers 4 questions, in order:
  - Why does her problem exist (the hidden root cause)?
  - Why did everything she tried fail?
  - What actually needs to happen instead?
  - How does this product make that happen?
- <b>What it is NOT:</b> a feature, an ingredient list, a benefit, an outcome, a product name, a slogan, or science words on their own. Ingredients, specs and design are <b>evidence for</b> the mechanism, never the mechanism itself — research them fully anyway, they're the proof.
- 🐱 <b>UMP vs UMS (research both fully — you can't define either until the research surfaces them):</b>
  - <b>UMP = mechanism of the PROBLEM</b> — the hidden root cause behind her symptom. A strong UMP takes the blame off her: it wasn't that she didn't try hard enough, it's that everything she tried treated the symptom, not the cause.
  - <b>UMS = mechanism of the SOLUTION</b> — what this product does that gets around that exact cause. It must feel <b>inevitable</b> after the UMP: if the UMP says "X is broken," the UMS acts on X. Research exactly how this product does that — the spec / ingredient / dose / process / design that lets us claim it, and what separates it from the category + cheaper lookalikes.
- <b>Step 1 — Gather the raw material.</b>
  - Start with what's already here: §10B (existing solutions) + the §2C failed-solution / misconception / belief tags.
  - <b>Then go get more.</b> The research so far was collected for other sections and is almost never enough for the mechanism. Run dedicated research for this step — her side (reviews, Reddit, forums, comments, competitors' 1★ reviews: why fixes failed + what she thinks causes it), the science side (studies, medical / expert sources, how the underlying problem actually works), the competitor side (their mechanism claims, so we know what's taken) and the product side (spec / ingredient data). Keep going until every link in Step 2 is backed by real sources; if something truly can't be found, say so and log it as a gap.
  - <b>Capture everything — don't filter yet:</b> everything she tried that <b>didn't work</b> (+ her own explanation why) · everything that worked <b>only temporarily</b> (+ why it came back) · everything she <b>blames herself</b> for · what she currently <b>believes causes</b> it (right and wrong) · what experts / sources say the <b>real</b> cause is (with link). Quote the source for every point.
- <b>Step 2 — Map the problem as a 4-link chain</b> (every link fully documented, with sources):
  - <b>Trigger</b> — what starts it.
  - <b>Hidden process</b> — what happens that she can't see. This is the core of the UMP; research it deepest.
  - <b>Visible symptom</b> — what she actually notices.
  - <b>Why the failed solutions missed it</b> — show, solution by solution, that they act on the symptom and never on the hidden process.
- <b>Step 3 — Map the solution.</b> For the product, document: exactly which link of the chain it acts on and how · every spec / ingredient / dose / process / design detail that supports that (with proof for each) · what the product does NOT do, so we never claim it.
- <b>Step 4 — Draft at least 3 UMP → UMS candidate pairs.</b> Every pair must come from THIS market's research. There's no fixed sentence pattern to follow — for each pair, find the framing that fits what the research actually shows, and explore different ways of explaining the cause and the fix until each one reads clearly and naturally to her. Study how the strongest competitors and adjacent markets explain their mechanisms for inspiration on structure, but never copy their wording or their mechanism.
- <b>Step 5 — Run every candidate pair through these checks.</b> Record the result; don't delete a candidate for failing — note why.
  - <b>90% familiar, 10% new:</b> write down what part she already believes, and the ONE new piece the mechanism adds. All new = she won't believe it. Nothing new = not a mechanism yet — keep researching.
  - <b>Clarity test:</b> could an 11-year-old repeat it back after hearing it once? If it needs a long explanation, note the simplest plain-English version you can write, in her words, at a 5th–8th grade level.
  - <b>Plain-words test</b> for any term we might use: say just the term with no explanation — could a stranger guess what it means? Record which terms pass and which don't. AI-generated terms usually fail; check every one.
  - <b>Honesty check (§2B):</b> does the product actually own this mechanism, and is every claim sayable? If the product and the mechanism don't match, flag the gap plainly.
- <b>Step 6 — Score and pick a lead.</b> For each pair score: proof available now (Y/N) · already used by a §1 competitor (check the TAKEN map — quote the ad if yes) · sayable under §2B (Y/N) · passes the clarity test (Y/N) · 90/10 split (the familiar part / the new part) · how strongly the research supports it (# sourced quotes + studies) · <b>fit with the §8 sophistication stage:</b> Stage 2–3 → a clear mechanism alone can win · Stage 4 → it must be an <b>upgraded</b> mechanism that explains why the mechanisms already in the market fall short · Stage 5 → the mechanism carries the identity rather than leading. Pick a lead pair and show every score. <b>Keep all 3 pairs and all research in the doc</b> — runners-up become angles and backups.
- <b>Step 7 — Finish.</b>
  - <b>Core metaphor:</b> one simple picture that makes the lead mechanism instantly graspable — research what she already compares it to in her own words.
  - <b>Proof list:</b> match every mechanism claim to proof — a study (with link), a demo you can film, a spec / material fact, or a real customer result (quoted + sourced). No proof yet → go research it; still can't find it → flag it as a gap. Never drop it silently.
  - <b>One-sentence summary of each:</b> "UMP: …" and "UMS: …" in her words, at a 5th–8th grade level.
  - <b>Now rewrite the §9 One Belief</b> with this lead mechanism, and re-check §9B against it. Write what changed.
- <b>Lifespan:</b> the lead mechanism becomes the <b>brand's</b> mechanism — lock it after the first ad test confirms it. Ads, angles and sub-avatars can each open from a different link in the chain, but they all lead to the same UMS. Only revisit the core mechanism if: tests show it doesn't land · the market saturates on it (raise it a level rather than replacing it) · it's a new product with a different root cause · compliance forces it.
</p>

<b>13B · Discovery Story</b> — the origin story of the mechanism/product: the struggle before it, how it was "discovered," the turning point. This is the spine of the advertorial. Even for a sourced product, build it from <b>real, verifiable history</b> — the true history of the product, its ingredients / materials / design, or the mechanism (who first found or used it, when, how, what happened to it). Every fact gets a source (§20 B fact-checks it); never invent a founder, an expert, or an event. Then pull real emotional beats from customer stories in the research. Collect the §18B history candidates before writing this section (the features / triggers / history agent gathers them) and name the one you build from — don't run a separate history search.

<p>
<b>14 · Voice</b> — Exactly how she talks. Save a swipe of her real phrases to drop into hooks and copy. 5th–8th grade reading level, never higher.

- <b>Emotional Journey:</b> map the arc — <b>Awareness → Frustration → Desperation / seeking a fix → Relief / commitment</b> — and know where your traffic enters it.
- <b>Swipe size:</b> at least 50 short, vivid phrases (her metaphors, exaggerations, her own labels — e.g. "walking on marbles"), not full pain sentences. Mark ★ the ones that appear in 3+ snippets.
- <b>Quote buckets:</b> as you scrape, sort real quotes into pain/frustration · mindset · deep fears · motivation & urgency · emotional response to struggle. These drop into hooks and body copy verbatim.
  - "As you scrape" = sort the §2C quotes; use quotes not already shown in §10.
- <b>Words to USE vs. words to AVOID:</b> <b>USE</b> = her exact words from the §2C data bank (the swipe) — these go into hooks, headlines, and body copy. <b>AVOID</b> = words she never uses: clinical / technical terms, marketer-speak, and the hype words the category's ads overuse. List each avoid-word with the plain word she'd say instead (e.g. "hallux valgus" → "bunion"). An avoid-word may appear ONLY on the product page or FAQ when it's needed for accuracy or education (e.g. naming the condition) — never in ads, hooks, or headlines.
</p>

<p>
<b>15 · Competitor Offers + Price Ladder</b> — Go through <b>EVERY competitor named earlier on this page that sells online</b> (the whole §1 long-list incl. direct + indirect, plus any others found in §0B and §10B — skip DIY / doing nothing) — not a sample. To keep it fast: for Shopify stores, first <code>firecrawl_scrape</code> <code>[domain]/products/[handle].js</code> (every variant, tier price, compare-at price in one call); then ONE <code>playwright-skill</code> script loops the whole URL list (product page → add to cart → cart → checkout, stop) and saves each step's text + screenshot to files. A store the script can't get through → write "cart not walked — why" in its block. From those files (and the <code>.js</code> data), capture <b>everything</b> they sell with. Go as far as the checkout page and stop at the payment step — never enter payment details, never place an order, never use real personal data.

- <b>One-time purchase:</b> the single-unit price · the compare-at / "was" price.
- <b>Bundles + tiers:</b> every quantity tier (1 / 2 / 3-pack…) + price per unit · BOGO · subscription price + terms.
- <b>Free gifts + bonuses:</b> what's thrown in, at which tier, and the "value" they claim.
- <b>Upsells + cross-sells:</b> order bumps · cart add-ons · shipping protection · warranties — each with its price. Post-purchase one-click upsells only show after paying — so infer them from the store's installed apps (Winning Hunter <code>get_store_details</code>, e.g. Zipify OCU / ReConvert / Rebuy) and label INFERENCE.
- <b>Guarantee + returns:</b> length · conditions · who pays return shipping · where returns go.
- <b>Shipping:</b> free-shipping threshold · stated delivery times.
- <b>Discount mechanics:</b> pop-up offers (what they give for email / SMS) · countdowns · coupon codes · the "reason for the discount."
- <b>Where it's weak / missing</b> — the gap you can beat.
- <b>Output:</b> one short block per competitor (bold name, one line per item above, the page URL as the source for every number) + a 4-column summary table: competitor · price · best offer · gap. Under it, 3 lines: <b>Table stakes</b> (what at least half of them do — you must match it) · <b>Best-in-class</b> (the strongest offer + who runs it) · <b>Nobody offers</b> (the open slots → Offer inputs).
- <b>Price ladder:</b> the same (or closest) product's REAL price at every level — AliExpress / CJ (not the welcome-deal teaser) → Amazon → TikTok Shop → each competitor above. Shows the price floor, the price ceiling, and how much brand + offer you need to justify your price.
- <b>Offer inputs for Step 2:</b> the problems your offer stack must solve (top of §10 + §11) · the guarantee gap · the natural bundles (e.g. both feet, day + night) · the price point to test (then re-run the Pre-0 KPI table at this price in Doc 1). Open and match the input list of the offer reference; Step 2 builds the offer (<mention url="https://app.notion.com/p/3d9d53123cd681dabc18f09e90184c44">Reference — Offer Build (Grand Slam Offer)</mention>); this section hands it the raw material.
</p>

<b>16 · Psychological solution</b> — Not just the logical fix (the product) — the emotional fix underneath (Hormozi).

<b>17 · Features → benefits</b> — Every feature → its benefit → the desire it hits → the struggle it removes → the objection it raises → how you handle it. Gives you endless things to talk about. <b>Mark</b> every weak claim or product / mechanism mismatch.

<p>
<b>18 · Trigger events</b> — What makes her start looking for a fix. Use these in your ad hooks later.

- At least 8, ranked by §2C trigger count. Each = a concrete moment (what just happened + where + who was there — e.g. "couldn't keep up on the walk with the grandkids") + a quote + URL. Vague states ("pain getting worse") don't count.
</p>

<p>
<b>18B · Curiosity & Corruption Angles (hook fuel)</b> — mine the market's history:

- <b>Lost / forgotten / suppressed solution</b> — did someone try to fix this before in a unique way (especially pre-1960)? A discovery that got buried, "ancient wisdom," "what's old is new again." What happened to it? (e.g. the WW2 foot-fungus cure.)
- <b>Corruption / "Fall from Eden"</b> — did this pain used to not exist, or be smaller? What outside force made it worse (an industry, a person, a policy)? Is there a group/era/tribe that doesn't have this problem — and why? → your <b>common-enemy origin story</b>.
- At least 2 candidates per type, each with a URL — none real? write "none found" + the searches you ran; never invent one. Run this history search once: §13B picks one candidate from here by name instead of re-researching it.
- <i>Source: Google ("history of \[problem\]", "popular \[category\] of the 1900s", "where \[problem\] doesn't exist"), forums, old articles.</i>
</p>

<b>The Funnel Map (do this before building any page)</b>

Fill out the exact full funnel structure you're going to build for THIS product. First pick the funnel from the <mention url="https://app.notion.com/p/3e0d53123cd681bda4d6fbc54fd7b296">Funnel Selection Board</mention> — match it to her awareness level (§5) and what the product needs; for a single-hero product the default is the Discovery Stack (Advertorial → Offer Page). Say which funnel and why.

Each page continues the conversation — it never repeats what the last touchpoint already said.

<p>
Ad (does x) → Pre-sell page (Does X, gives the mechanism + proof) → Product page (sells THIS product + offer) → Cart (raise order value) → After purchase (kill regret, upsell, get repeat buys)

- Fill in every stage for THIS product — replace every "x": what the ad does · which mechanism + which proof the pre-sell page uses · the offer inputs the product page will sell (§15 → the full offer is built in Step 2) · how the cart raises order value · what happens after purchase. If the chosen funnel has no pre-sell page, write "none — why".
</p>

<p>
<b>20 · Verify</b> — Run <code>agent-reach</code> + <code>product-pulse</code> to fact-check the whole doc. Nothing ships unverified.

- <b>A) Run every skill / tool this page names</b> — in "Skills to use" AND inline in any section (including anything added later). Tool down or needs a key? Use the closest substitute and say so — never silently skip. In the hand-off (the §20 Verify report in Doc 4 AND your final message), list EVERY skill / tool on this page with ✅ ran · 🔁 substitute (which one) · ➖ not needed (why — fallbacks only) · ❌ couldn't (why).
- <b>B) Adversarial fact-check</b> — skeptics told to REFUTE, not confirm: the wedge, "the market is real", the authority, the mechanism / science, the economics, AND every historical / heritage / medical / statistical fact that could go into ad copy (a made-up "history" fact in a live ad is a credibility + compliance problem). Each → <b>CONFIRMED</b> (with URL) or <b>CORRECTED</b> (right fact + URL). Fix the docs and report every correction.
- <b>C) Completeness check</b> — re-open THIS page and check every heading, bullet, and sub-bullet against the 4 docs: present? thorough (full lists, not one example)? sourced or flagged as inference? Name which source types were mined (Reddit · Amazon 1–2★ + 4–5★ · forums · TikTok / TikTok Shop · Facebook Ad Library · competitor pages) and fill any gap.
- <b>D) Self-approval — every box true, or (after a real attempt) the reason it can't be, written in the hand-off:</b>
  - [ ] Every line on this page is covered in the 4 docs, thorough, and sourced (or flagged inference).
  - [ ] Every skill / tool this page names was run, substituted (named), or marked ➖ (fallbacks only) — and all of them are listed in the hand-off.
  - [ ] The §2C data bank has 100+ snippets from 4+ source types (or the real number + why), and every customer list (§3–§18) is ranked by a real tally of that file.
  - [ ] Every historical / medical / stat claim that could enter ad copy is verified with a URL (or removed).
  - [ ] The wedge passes the Purple Ocean Gate (§2): painkiller + a real MARKET.
  - [ ] The §2B compliance table matches the product's actual category.
  - [ ] Economics use the REAL price (no fake welcome-deal teaser).
  - [ ] Product / mechanism gaps are flagged honestly.
  - [ ] The Funnel Map is filled — every stage, for THIS product.
  - [ ] §2, §4, §4B were LOCKED after §11 and the §9 One Belief rewritten after §13 — what changed is written down.
  - [ ] The target region came from Pre-0 (not guessed), and Audit first is done.
  - [ ] Each of the 4 docs has the folder link + Top 5 takeaways at the top and its own Sources list at the end; the §2C CSV is final and ready to upload as the Sheet.
  - [ ] Corrections from verification are reported, not hidden.
- <b>Only then</b> upload (How to deliver, steps 3–4), open every link to confirm it works, say "verified & self-approved" and deliver. Can't tick a box? Say so plainly in the hand-off.
</p>

<b>➡️ Feeds:</b> Step 2 (offer/store/funnel), Step 3 (ad angles), Step 4 (scripts).

<p color="blue">
AFTER You have gotten ai to do this research you need to now <b>sit down analyse everything and highlight and add notes to certain things and just really get to know ur consumer better than they know themselves . CLAUDE MAKE SURE YOU TELL NIKITA THIS AFTER RUNNING THE FULL SKILL.</b>
</p>

<image />

Changelog

<b>2026-10-18 — Customer-research depth upgrade</b> — stop desires / pains / beliefs coming back surface-level, and ladder desires to their root.

<b>Global "Count it, don't guess" rule</b> — every customer list (pains · desires · needs · objections · failed solutions · triggers · misconceptions · beliefs she holds · emotional states) must now list EVERY distinct item + count, ranked — never a tidy top 1–2. Only 1–2 = under-collected.

<b>§10 (Everything about the ICP)</b> — the "pulled from §2C" bullet now reads <i>list every distinct one, then rank</i> (all of them, not a top handful).

<b>§10A · Desire Ladder (NEW)</b> — ladder every surface desire ("why does she want that?" ×3–5) down to a core human driver, extract every distinct core desire, then rank the cores by rolled-up count; repoint the §9 One Belief at the #1 core. Mirrors §13, which already ladders the problem to its root.

<i>Left unchanged on purpose:</i> the §9B belief chain stays ≤6 — that's the persuasion sequence, not the full belief inventory.

<i>Heads-up:</i> this fixes the method only. Research already run under the old version (e.g. Women's Cardholder — Step 1) has surface-level desires and should be re-run to get the laddered cores.

---
