# RESULT-C · §20 C Completeness check — Dog Lift Harness, Step 1 (AU first)
Checker C · 2026-11-28 · I walked all 351 ledger rows (live page v2026-11-03) against docs/doc1–doc4_body.md (final). I did not edit the docs. Ledger updated in place: **304 done · 12 blocked · 35 todo**. Of the 35 todo, **26 are orchestrator-planned items** (Top 5, folder link, §20 A/D, Notion delivery, K1). Only **9 are real gaps**.

**Checks run:** every heading and sub-part opened. Python checks: list lengths vs tally.json distinct labels, an [S#] resolve check per doc, a So What count per section, and a §10B per-item quote audit.

- **List lengths:** they all match tally.json. pain 21 · desire 11 · need 13 · objection 18 · failed_solution 20 · trigger 19 · misconception 8 · belief 5 · emotional_state 14 · authority 16.
- **Source tags:** every [S#] resolves to its doc's Sources list (Doc1 53/53 · Doc2 12/12 · Doc3 79/79 · Doc4 60/60), with no orphans.
- **So What:** every section ends with one.

Rating key: **OK** · **THIN** (present, but not the full requirement) · **MISSING** · **BLOCKED** (deferred by Nikita / wall not bypassed) · **PLANNED** (orchestrator writes later — a known run decision, not a gap).

## 1 · Row-by-row table
| Row | Requirement | Rating | Where | What's missing |
|---|---|---|---|---|
| L001 | Learn everything about the customer — better than they know themselves. Every other step is bu… | OK | All 4 docs (method) |  |
| L002 | ⬅️ You start with: a product to sell. | OK | Doc 1 Pre-0 (product = Nikita handoff) |  |
| L003 | ✅ You're done when: all 4 research docs are filled in — every section on this page done, in or… | PLANNED | — | ORCH (planned, not a gap): done-when needs §20 passed; §20 B K1 result pending, §20 A/D not written |
| L004 | Output = 4 Google Docs, not one. | OK | docs/doc1–doc4_body.md (4 docs) | Delivered as Notion pages, not Google Docs (Nikita); upload after §20 = ORCH |
| L005 | One Google Drive folder per product: "\[Product\] — Step 1 Research (date)". | OK | Notion folder placeholder (PROGRESS) | Notion replaces Drive (Nikita) |
| L006 | Work this page top to bottom, in order — but write each section into the doc it belongs to (be… | OK | Sections placed per doc map in all 4 docs |  |
| L007 | Every doc opens with the Drive folder link, then Top 5 takeaways — written after §20 B–C's cor… | PLANNED | — | ORCH (planned, not a gap): no doc has the folder link + Top 5 yet |
| L008 | Every doc ends with its own Sources list (every URL used in that doc). | OK | Doc1 S1–S53 · Doc2 S1–S12 · Doc3 S1–S79 · Doc4 S1–S60 | python check: every [S#] used resolves, none orphaned |
| L009 | 📊 Doc 1 — Market & Competition (is there money + where's the opening?): Pre-0 Economics & KPIs… | OK | Doc 1: Pre-0·Audit·0·0B·1·2·5·7·8 |  |
| L010 | 👤 Doc 2 — The Customer (who she is + what she says): 2C data bank summary · 3 · 3A · 10 · 10B … | OK | Doc 2: 2C·3·3A·10·10A·10B·14·18 |  |
| L011 | 🧠 Doc 3 — Persuasion (what she must believe + how we get her there): 6 · 9 · 9B · 11 · 12 · 13… | OK | Doc 3: 6·9·9B·11·12·13·13B·16·17·18B |  |
| L012 | 🎯 Doc 4 — Brand, Offer & Funnel (what we build + what we say): 2B Compliance · 4 · 4B · 15 · F… | OK | Doc 4: 2B note·4·4B·15·Funnel Map | §20 report = ORCH |
| L013 | Plus: the full §2C customer data bank as a Google Sheet in the same folder. | PLANNED | data/databank.csv (1,099 rows) final | ORCH (planned, not a gap): upload as sheet to Notion folder at delivery |
| L014 | Top of each doc, in this order: Drive folder link → Top 5 takeaways → then Doc 2: the §2C summ… | PLANNED | Doc 2 opens on §2C summary ✓ · Doc 4 opens on §2B removed-note ✓ | ORCH (planned, not a gap): folder link + Top 5 still to add on top of each doc |
| L015 | Format: phone-friendly — a big bold header for every section, smaller headers for sub-parts, s… | OK | # section headers, ## sub-parts, short blocks (all docs) | Notion is the delivery target, so the "offer Notion" step is moot |
| L016 | How to deliver (Drive): (1) create the folder FIRST (create_file, contentMimeType: application… | PLANNED | — | ORCH (planned, not a gap): deliver via Notion (replaces Drive per Nikita) after §20 |
| L017 | These deliverables override anything else — including older instructions inside the research-d… | OK | n/a (precedence note; followed) |  |
| L018 | NON-NEGOTIABLE — read before every run. | OK | n/a (precedence note; followed) |  |
| L019 | 1 · Go in order. | OK | Written in page order (D1→D4 writers after parallel collection; PROGRESS) |  |
| L020 | Every run, every time. | OK | Written in page order (D1→D4 writers after parallel collection; PROGRESS) |  |
| L021 | Start at the top of this page and work down, section by section, line by line: Pre-0 → Audit f… | OK | Written in page order (D1→D4 writers after parallel collection; PROGRESS) |  |
| L022 | There is no §19. | OK | No §19 in any doc |  |
| L023 | Never skip ahead, never skip a section, never skip a line inside a section. (Collecting resear… | OK | Written in page order (D1→D4 writers after parallel collection; PROGRESS) |  |
| L024 | 2 · Run EVERY skill and tool on this page — all of them, every run. | MISSING | tools_P1A/B/C | SimilarWeb never scraped; WH search_tiktok_ads never run (gaps 1–2) |
| L025 | Not "if needed," not "just the main ones." Every skill in 🧰 Skills to use AND every tool named… | MISSING | tools_P1A/B/C | SimilarWeb never scraped; WH search_tiktok_ads never run (gaps 1–2) |
| L026 | The "Where each skill is required" table below says where each one runs. | OK | Table followed; misses itemised L073/L081/L093/L096 |  |
| L027 | A skill is down or needs a key? Use the closest substitute and say which — never silently skip. | OK | Substitutes named in tools_P1A/B/C (Firecrawl for agent-reach, WH + Meta API for Ad Library UI) | SimilarWeb skip had no substitute → L024 |
| L028 | Fallbacks — anything named "if X fails / is blocked / isn't installed," or limited to a region… | OK | Fallbacks run only on condition (Exploding Topics extra, harmless) |  |
| L029 | 3 · Prove it at the end. The §20 hand-off lists EVERY skill / tool on this page with ✅ ran · 🔁… | PLANNED | — | ORCH (planned, not a gap): §20 A tool list not written yet |
| L030 | 4 · Draft → lock. §2, §4, and §4B are DRAFTS when you first reach them (the word "LOCK" inside… | OK | Doc 1 §2 LOCK · Doc 3 §11 lock note · Doc 4 §4B LOCKED · Doc 3 §13 One Belief rewritten |  |
| L031 | ## The one rule | OK | Every quote has URL + solidity; agent-reach → Firecrawl/Arctic Shift 🔁 |  |
| L032 | Every answer must come from a real source — Reddit, Amazon reviews, forums, TikTok, competitor… | OK | Every quote has URL + solidity; agent-reach → Firecrawl/Arctic Shift 🔁 |  |
| L033 | ## 📏 Standards for every section | OK | All sections + sub-parts present (this check) |  |
| L034 | Every line on this page is a requirement (rule 1 at the top) — every heading, bullet, sub-bull… | OK | All sections + sub-parts present (this check) |  |
| L035 | Painkiller in an uncontested market. The wedge must be BOTH a specific, painful, unsolved PROB… | OK | Doc 1 §2 Purple Ocean Gate (PASS, conditional) |  |
| L036 | Sourced or it doesn't ship. Behind every pain, objection, competitor, belief, and mechanism: a… | OK | Verbatim quote + URL behind every pain/objection/competitor/belief/mechanism |  |
| L037 | Source tags: every quote, number, and claim carries a tag pointing to its source — [S1], [S2]…… | OK | [S#] tags + VERBATIM/SNIPPET/DATA/INFERENCE in all 4 docs |  |
| L038 | Count it, don't guess. | OK | Doc 2 §10 lists = tally.json distinct counts (pain 21 · desire 11 · need 13 · objection 18 · misconception 8 · belief 5 · emotion 14 · authority 16) · §10B 20 · §18 19 |  |
| L039 | Every pain, desire, objection, failed solution, trigger, misconception, and belief comes from … | OK | Doc 2 §10 lists = tally.json distinct counts (pain 21 · desire 11 · need 13 · objection 18 · misconception 8 · belief 5 · emotion 14 · authority 16) · §10B 20 · §18 19 |  |
| L040 | No count = no ranking. | OK | Doc 2 §10 lists = tally.json distinct counts (pain 21 · desire 11 · need 13 · objection 18 · misconception 8 · belief 5 · emotion 14 · authority 16) · §10B 20 · §18 19 |  |
| L041 | List every distinct one — exhaustive first, then ranked: pains · desires · needs · objections … | OK | Doc 2 §10 lists = tally.json distinct counts (pain 21 · desire 11 · need 13 · objection 18 · misconception 8 · belief 5 · emotion 14 · authority 16) · §10B 20 · §18 19 |  |
| L042 | A list that comes back with only 1–2 items means you under-collected — go back to the bank. (E… | OK | Doc 2 §10 lists = tally.json distinct counts (pain 21 · desire 11 · need 13 · objection 18 · misconception 8 · belief 5 · emotion 14 · authority 16) · §10B 20 · §18 19 |  |
| L043 | Minimums are targets, not quotas. Fewer real ones exist? Give the real number + why — never pa… | OK | Real numbers stated (e.g. misconceptions "thin: 20 tags") |  |
| L044 | Search snippets: Reddit / Amazon / Facebook often block full-page fetch. Search-result snippet… | OK | SNIPPET flags (50 bank rows + search-only facts) |  |
| L045 | Tight, and every section ends in a decision: the answer + the evidence + a "So What → do this"… | OK | Every section ends in a So What line (counted) |  |
| L046 | List sections give the FULL set, not one example — real customers have a dozen pains, objectio… | OK | Full sets in Doc 2 §10/§10B/§14/§18, Doc 3 §11 |  |
| L047 | Be decisive. Commit to the market / wedge yourself, with evidence — lead with the pick + why, … | OK | Doc 1 §2 COMMIT + runner-up line |  |
| L048 | Run it as a workflow: decide the uncontested painkiller MARKET first (§1–§2 draft). | OK | PROGRESS: §1–§2 draft (DECISION-2) → 8 collect agents + O1 → D1–D4 writers |  |
| L049 | Then fan out one deep agent per area to COLLECT research in parallel (competitors + offers + w… | OK | PROGRESS: §1–§2 draft (DECISION-2) → 8 collect agents + O1 → D1–D4 writers |  |
| L050 | Every agent researches the CHOSEN market, not the generic product, gets the exact text of the … | OK | PROGRESS: §1–§2 draft (DECISION-2) → 8 collect agents + O1 → D1–D4 writers |  |
| L051 | Then YOU write every section in page order from what they return — no section skipped, none wr… | OK | PROGRESS: §1–§2 draft (DECISION-2) → 8 collect agents + O1 → D1–D4 writers |  |
| L052 | "She" = the ICP, whatever the buyer's real gender. Never assume female — follow the data. | OK | "She" = ICP throughout |  |
| L053 | Report corrections honestly. If verification kills an earlier conclusion, say it was wrong and… | OK | Corrections stated: Doc 1 §2 handoff correction, Doc 3 §13 60/40 TAKEN, K2/K3 fixes applied |  |
| L054 | Research + write only. Never touch live ad accounts or spend. Never place an order or enter pa… | OK | No orders/payments (O1 stopped at checkout) |  |
| L055 | ## 🧰 Skills to use here (run these — don't do it by hand) | OK | n/a heading |  |
| L056 | research-doc — runs this whole doc for you, start to finish, from real sources. Start here. | OK | This run = research-doc |  |
| L057 | If you ARE research-doc reading this page, you're already running it — mark it ✅ in §20. | PLANNED | — | ORCH (planned, not a gap): mark research-doc ✅ in §20 |
| L058 | product-pulse — what real people say about the exact product (X + Reddit). | OK | V3: product-pulse X pass (5 x.com rows in bank) | log in §20 |
| L059 | agent-reach — web / Reddit / forum / TikTok research + fact-checking. | OK | 🔁 Firecrawl + Arctic Shift (CLI not installed) |  |
| L060 | First run agent-reach doctor --json. CLI not installed? Use the Firecrawl MCP (firecrawl_searc… | OK | 🔁 Firecrawl + Arctic Shift (CLI not installed) |  |
| L061 | Firecrawl — scrapes competitor sites. | OK | Doc 1 S4–S12, S50–S52; Doc 4 §15 (PDPs, policies, listicles scraped) |  |
| L062 | = the Firecrawl MCP tools: firecrawl_search (find pages / snippets) + firecrawl_scrape (read a… | OK | Doc 1 S4–S12, S50–S52; Doc 4 §15 (PDPs, policies, listicles scraped) |  |
| L063 | playwright-skill — walks competitor stores and pulls their offer, pages, and upsells. | OK | O1 headless Playwright, 36 URLs (Doc 4 §15); P1C Trends |  |
| L064 | Run it headless (headless: true; npm run setup once). If Playwright fails, use browser-use and… | OK | O1 headless Playwright, 36 URLs (Doc 4 §15); P1C Trends |  |
| L065 | Amazon trick: paste 5★ reviews into ChatGPT → why people love it (your angles). Paste 1–2★ → t… | OK | data/amazon_trick_V2.md: 16 US + 6 UK + 6 AU /dp/ listings; 1–2★ via HEU Judge.me/Walmart/Chewy/Trustpilot; URL + stars + date per row |  |
| L066 | How you (the AI) run this trick: collect the reviews yourself and do the sorting yourself. | OK | data/amazon_trick_V2.md: 16 US + 6 UK + 6 AU /dp/ listings; 1–2★ via HEU Judge.me/Walmart/Chewy/Trustpilot; URL + stars + date per row |  |
| L067 | Amazon review pages often need a login, so: firecrawl_scrape each top listing's /dp/ page (its… | OK | data/amazon_trick_V2.md: 16 US + 6 UK + 6 AU /dp/ listings; 1–2★ via HEU Judge.me/Walmart/Chewy/Trustpilot; URL + stars + date per row |  |
| L068 | There's no ChatGPT step for you, and never pass reviews through a separate chat that strips th… | OK | data/amazon_trick_V2.md: 16 US + 6 UK + 6 AU /dp/ listings; 1–2★ via HEU Judge.me/Walmart/Chewy/Trustpilot; URL + stars + date per row |  |
| L069 | Keep the URL + star rating + date for every review you use, so every quote stays traceable and… | OK | data/amazon_trick_V2.md: 16 US + 6 UK + 6 AU /dp/ listings; 1–2★ via HEU Judge.me/Walmart/Chewy/Trustpilot; URL + stars + date per row |  |
| L070 | Log it in §20 as "Amazon trick ✅" (🔁 + why only if the /dp/ pages were walled too). | PLANNED | — | ORCH (planned, not a gap): log "Amazon trick ✅ (1★ filter walled → 🔁 HEU/Walmart/Chewy 1–2★)" in §20 |
| L071 | Forum tactics: sort threads by replies / views to find the most-engaged ones; steal high-view … | THIN | Doc 2 §14 thread-title hooks (12, by comments) · Doc 1 §5 | Only Reddit ranked by replies; non-Reddit forum lists (germanshepherds.com, dogforum.com) not ranked |
| L072 | How: firecrawl_scrape [old.reddit.com/r/\[sub\]/search?q=\[term\]&restrict\_sr=1&sort=comments… | THIN | Doc 2 §14 thread-title hooks (12, by comments) · Doc 1 §5 | Only Reddit ranked by replies; non-Reddit forum lists (germanshepherds.com, dogforum.com) not ranked |
| L073 | SimilarWeb — competitor traffic + audience demographics. | MISSING | — | SimilarWeb never scraped: Pawwie / Canine Assist / Viroku traffic unknown; §3 demographics INFERENCE without a block |
| L074 | No SimilarWeb connector: firecrawl_scrape [similarweb.com/website/\[domain\]](http://similarwe… | MISSING | — | SimilarWeb never scraped: Pawwie / Canine Assist / Viroku traffic unknown; §3 demographics INFERENCE without a block |
| L075 | Audit first: before researching, study your current page (or the control you're modeling) and … | OK | Doc 1 Audit first |  |
| L076 | Winning Hunter — search_facebook_ads (sort_by: longestrunning = proven) · get_store_details (t… | THIN | Doc 1 §0B/§1, Doc 4 §15 | find_similar_shops + brief_competitor only on helpemup.com; search_tiktok_ads → L081 |
| L077 | Facebook Ad Library — catches advertisers Winning Hunter misses and proves which region / lang… | BLOCKED | Doc 1 §0B | Ad Library UI login wall (P1C, not bypassed) → WH + Meta API 🔁 |
| L078 | Browse [facebook.com/ads/library](http://facebook.com/ads/library) with playwright-skill / bro… | BLOCKED | Doc 1 §0B | Ad Library UI login wall (P1C, not bypassed) → WH + Meta API 🔁 |
| L079 | A facebook connector / Ad Library API only returns normal product ads for EU / UK — use it for… | OK | Meta API used page-scoped only (Doc 1 S17) |  |
| L080 | Library won't render headless? Prove region / language with Winning Hunter search_facebook_ads… | OK | WH region proof AU + NZ/GB/US (Doc 1 §0B, S29) |  |
| L081 | TikTok + Google / Amazon / Etsy — the rest of the competitor + white-space sweep: TikTok ads v… | MISSING | Amazon/Etsy ✅ (Doc 4 §15 S48) | WH search_tiktok_ads never run (only get_store_top_ads tiktok for HEU = 0); search_google_ads only for helpemup.com, no AU keyword sweep |
| L082 | A tool here isn't available? See rule 2 at the top (substitute, name it, never silently skip). | OK | Substitutes named |  |
| L083 | Where each skill is REQUIRED (every run): | OK | n/a table rows |  |
| L084 | / Skill / tool / Must run in / | OK | n/a table rows |  |
| L085 | / research-doc / The whole page — it runs this page top to bottom / | OK | n/a table rows |  |
| L086 | / Audit first / Right after Pre-0 (your current page — or, for a new product, the highest-traf… | OK | Doc 1 Audit first (helpemup PDP + §1 re-check) |  |
| L087 | / product-pulse / §2C · §10 · §14 · §20 / | OK | §2C (V3 X rows); §20 use = ORCH |  |
| L088 | / agent-reach / §2C · §5 · §10 · §10B · §12 · §18 · §18B · §20 (research + fact-check) / | OK | 🔁 Firecrawl/Arctic Shift in §2C·§5·§10·§10B·§12·§18·§18B |  |
| L089 | / Firecrawl (MCP: firecrawl_search · firecrawl_scrape) / §0B · §1 · §2C · §5 · §10B · §13 · §1… | OK | Firecrawl used in every listed section |  |
| L090 | / playwright-skill / Audit first · §0B (Google Trends) · §1 (funnels + Ad Library) · §2 (Ad Li… | THIN | Trends ✅ · §15 carts ✅ | Audit first + §1 funnels via Firecrawl, not Playwright (P1A 🔁); §2 Ad Library render = login wall |
| L091 | / Amazon trick / §2C · §10 · §10B · §11 / | OK | §2C/§10/§10B/§11 built on V2 Amazon trick |  |
| L092 | / Forum tactics / §2C · §5 · §14 · §18 / | THIN | §2C/§5/§14/§18 | Reddit-only ranking (see L071) |
| L093 | / SimilarWeb / §1 (traffic) · §3 (demographics) / | MISSING | — | SimilarWeb §1 traffic + §3 demographics not run (gap 1) |
| L094 | / Winning Hunter / §0B · §1 · §15 (get_store_details apps → upsell apps) / | OK | WH in §0B, §1, §15 (apps → upsells) |  |
| L095 | / Facebook Ad Library / §0B · §1 · §2 / | BLOCKED | Doc 1 §0B/§1/§2 | UI login wall → WH + Meta API 🔁 |
| L096 | / TikTok + Google / Amazon / Etsy / §0B · §1 · §2 · §15 / | MISSING | Google (HEU only) · Amazon · Etsy ✅ | TikTok ads sweep missing (L081) |
| L097 | / Google Trends / §0B / | OK | Doc 1 §0B (Playwright, 5 markets) |  |
| L098 | / Notion connector / Funnel Map (open the Funnel Selection Board) · §15 (open the Offer Build … | OK | refs/funnel-board.md (Doc 4 S53) + refs/offer-build.md (Doc 4 S52) |  |
| L099 | / Google Drive / Delivery: the folder, the 4 Docs, the §2C Sheet / | PLANNED | — | ORCH (planned, not a gap): deliver via Notion (Drive replaced per Nikita) |
| L100 | ## Fill these out, in order | OK | n/a heading |  |
| L101 | Pre-0 · Economics & KPIs (ask Nikita FIRST, before any research) — Get: target country / regio… | OK | Doc 1 Pre-0 Inputs (AU / English from handoff) |  |
| L102 | Then show a KPI table (real math, show the formulas) for each offer variant — metrics as rows,… | BLOCKED | Doc 1 Pre-0 KPI table (shape only) | (deferred by Nikita 2026-11-28) |
| L103 | Nikita = the person running this. Wait for his answers. Can't ask in this run? Use what the re… | OK | Doc 1 Pre-0 (request used; region given) |  |
| L104 | Contribution margin \$ = Price − landed − processing − other (the most you can pay per order a… | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L105 | Spelled out: CM \$ = Price − (landed per unit × units in the order) − (processing % × Price) −… | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L106 | Contribution margin % = CM \$ ÷ Price. | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L107 | Break-even ROAS = 1 ÷ CM% (= Price ÷ CM \$). Break-even CPA = CM \$. | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L108 | Target ROAS / CPA at \~20% and \~30% net — the "scale" line and the "kill" line. | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L109 | Formulas: Target CPA at n% net = CM \$ − (n × Price). Target ROAS = Price ÷ Target CPA. "Price… | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L110 | Scale line = the \~30% net CPA (at or under it → scale). Kill line = the \~20% net CPA (consis… | BLOCKED | Doc 1 Pre-0 formulas listed, no math | (deferred by Nikita 2026-11-28) |
| L111 | No costs yet? Flag it, keep going, and add a reminder just above Doc 1's Sources list to send … | OK | Doc 1 reminder above Sources |  |
| L112 | 0 · Product & core problem — One line: what it is, the ONE problem it solves, who for. Everyth… | OK | Doc 1 §0 (one line, need-not-want, Schwartz table) |  |
| L113 | Mass desire test (Schwartz): you can't create desire — only channel one that already exists. S… | OK | Doc 1 §0 (one line, need-not-want, Schwartz table) |  |
| L114 | 0B · Demand & Seasonality (real numbers, not vibes) — Prove there's money here, and WHEN. | OK | Doc 1 §0B |  |
| L115 | Search trend: Google Trends for the problem + the product (5 years, target country) via playwr… | OK | Doc 1 §0B Search trend (Playwright Trends, 5 yrs, AU + 4 markets) |  |
| L116 | Marketplace demand: Amazon — top listings' review counts + "bought in past month" badges (fire… | OK | Doc 1 §0B Marketplace demand (Amazon AU/CA/US, TikTok Shop = 0) |  |
| L117 | Ad demand: how many advertisers are running this product / problem right now (Winning Hunter s… | OK | Doc 1 §0B Ad demand (5 AU keywords, paged, de-duped) |  |
| L118 | Verdict: growing / stable / declining · peak months · launch-timing call. Every number gets it… | OK | Doc 1 §0B Verdict |  |
| L119 | 1 · Competitor scan (do this first) — Reverse-engineer what's already working; never copy it. … | OK | Doc 1 §1 |  |
| L120 | Long-list first: before picking, list EVERY advertiser / store selling this found across all s… | THIN | Doc 1 §1 Long-list (51 sellers) | find_similar_shops/brief_competitor not run per competitor (only HEU) |
| L121 | Pick 3 direct competitors (same/similar product, same market, actively running paid ads). For … | OK | Doc 1 §1 The 3 direct picks |  |
| L122 | Shop signals: monthly traffic · how long in business · # active ads · longest-running ad (= pr… | THIN | Doc 1 §1 Picks 1–3 | Monthly traffic n/a for Pawwie + Canine Assist |
| L123 | Most-duplicated: Winning Hunter search_facebook_ads with keyword: [domain], searchkeyword: "la… | OK | Doc 1 §1 most-duplicated per pick |  |
| L124 | Traffic: get_store_details covers Shopify stores only — not Shopify / not found → the SimilarW… | MISSING | — | WH not_found for Pawwie/Canine Assist/Viroku → SimilarWeb range never fetched |
| L125 | Ads: the pain (or desire) they lead with · their mechanism · the avatar · the creative format … | OK | Doc 1 §1 Ads blocks |  |
| L126 | Log at least their top 10 ads (get_store_top_ads with their domain — platform meta, then tikto… | THIN | Doc 1 §1 Top 10 per pick + data/adlog_au/us.csv | TikTok/Google top ads only run for HEU |
| L127 | Funnel: where the click goes (PDP / advertorial / listicle / quiz) and the one job that page d… | OK | Doc 1 §1 Funnel + Offer per pick |  |
| L128 | Offer: price · guarantee · bonus · bundle · upsell — and where it's weak / missing (that's you… | OK | Doc 1 §1 Funnel + Offer per pick |  |
| L129 | Then 3 indirect competitors — take the dominant pain/desire/avatar you found and search the PA… | OK | Doc 1 §1 indirect (7) |  |
| L130 | Map competitors thoroughly — Winning Hunter (longest-running ads + store details + top ads) + … | OK | Doc 1 §1 + Audit re-check | TikTok sweep missing (L081) |
| L131 | 2 · Your gap (Purple Ocean) — The one angle nobody else is hitting, built on Section 1 (change… | OK | Doc 1 §2 |  |
| L132 | 1. Creative-format gap — a format competitors are barely using (native when all are polished; … | OK | Doc 1 §2 Check all three gaps + Pick |  |
| L133 | 2. Mechanism gap — a faster / easier / better "how" (e.g. "clears it in 30 minutes"). Speed or… | OK | Doc 1 §2 Check all three gaps + Pick |  |
| L134 | 3. Avatar gap — a buyer no one targets (mouth spray → cigar smokers, not students). Rebuild th… | OK | Doc 1 §2 Check all three gaps + Pick |  |
| L135 | Pick the first gap you can genuinely win. | OK | Doc 1 §2 Check all three gaps + Pick |  |
| L136 | A format or mechanism gap is HOW you attack — the wedge you commit must still name the MARKET … | OK | Doc 1 §2 Check all three gaps + Pick |  |
| L137 | Check all three first: one line per gap with the §1 evidence for or against it (which competit… | OK | Doc 1 §2 Check all three gaps + Pick |  |
| L138 | The Purple Ocean Gate — the gap must pass ALL of this before you commit: | OK | Doc 1 §2 Purple Ocean Gate |  |
| L139 | PAINKILLER — a specific, desperate, under-served PROBLEM (not a "nicer \[product\] for \[broad… | OK | Doc 1 §2 Purple Ocean Gate |  |
| L140 | UNCONTESTED — no major competitor already runs this market / angle in the target region. An an… | OK | Doc 1 §2 Purple Ocean Gate |  |
| L141 | A MARKET, not an ANGLE — a market = a large group bound by one massive painful problem they'll… | OK | Doc 1 §2 Purple Ocean Gate |  |
| L142 | 3 automatic fails: (1) vitamin ("a nicer \[product\]") · (2) red ocean (your biggest competito… | OK | Doc 1 §2 Purple Ocean Gate |  |
| L143 | Before you commit the draft, answer in writing: "Which competitor is already running this exac… | OK | Doc 1 §2 Written answer |  |
| L144 | Commit — lead with your pick + the evidence; note the runner-up in one line. | OK | Doc 1 §2 COMMIT + runner-up |  |
| L145 | 2B · (removed) — compliance/claims guideline section deleted per operator request, 2026-11-03. | OK | Doc 4 §2B removed-note (operator 2026-11-03) |  |
| L146 | 2C · Customer data bank (build it BEFORE §3 — every customer section from §3 to §18 is pulled … | OK | Doc 2 §2C (bank built before §3) |  |
| L147 | How much: at least 100 snippets, aim for 150+, from at least 4 source types: Reddit · Amazon 1… | OK | Doc 2 §2C: 1,099 rows, 9 source types |  |
| L148 | Every snippet: the verbatim quote · URL · platform · date · star rating (if it's a review) · t… | OK | data/databank.csv (all tag columns incl. stars, burned, authority, great_phrase) |  |
| L149 | Keep it as a file from the first snippet: one local CSV, one row per snippet (quote · URL · pl… | OK | data/databank.csv (all tag columns incl. stars, burned, authority, great_phrase) |  |
| L150 | Count: tally every tag. Every customer list from §3 to §18 (pains, desires, needs, objections,… | OK | data/tally.json → every list |  |
| L151 | Save it: the full bank becomes the Google Sheet in the product's Drive folder (one row per sni… | OK | Doc 2 §2C summary (top 10 per tag, no quotes) | Sheet upload at delivery = ORCH |
| L152 | 3 · Ideal customer (ICP) — Exactly who she is: demographics + mindset + situation. One real pe… | OK | Doc 2 §3 (Jo, labelled composite INFERENCE) |  |
| L153 | Worldview (write as one of them): capture her religious · political · social · economic attitu… | OK | Doc 2 §3 Worldview (all 5 attitudes + who gets it + life/love/family) |  |
| L154 | Required fields: age range · life stage · household · income band · job type · country / urban… | THIN | Doc 2 §3 Required fields | No SimilarWeb figure: age field INFERENCE (SimilarWeb not tried, not blocked) |
| L155 | 3A · Sub-avatars (the scale targets) — §3 is who you launch to. | OK | Doc 2 §3A (5 groups, all fields, ranked) |  |
| L156 | Now list the 3–5 OTHER real buyer groups the §2C data bank shows (different ages, jobs, situat… | OK | Doc 2 §3A (5 groups, all fields, ranked) |  |
| L157 | For each: who they are · their #1 pain in their own words (quoted + sourced) · how big the gro… | OK | Doc 2 §3A (5 groups, all fields, ranked) |  |
| L158 | Rank them. | OK | Doc 2 §3A (5 groups, all fields, ranked) |  |
| L159 | Every sub-avatar must come from real data — no invented personas. | OK | Doc 2 §3A (5 groups, all fields, ranked) |  |
| L160 | 4 · Contrast — Do the opposite of the market. Stand out like black letters on white paper. Nam… | OK | Doc 4 §4 (5 contrasts + table) |  |
| L161 | How: take the 5 things nearly all §1 competitors do the same way (visual style · tone · claim … | OK | Doc 4 §4 (5 contrasts + table) |  |
| L162 | 4B · Brand Positioning System (how to actually stand out — run this for every product) — A dif… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L163 | When you can't outspend the incumbents, you win by owning a whole-brand IDENTITY they structur… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L164 | Don't sell the product's benefit — build a brand people JOIN. | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L165 | Model: Liquid Death — a zero-differentiation commodity (canned water) that beat billion-dollar… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L166 | Research and LOCK these for the product before you build anything: | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L167 | The Enemy — what/who is the brand against? Usually the dishonest / lazy / corrupt way the whol… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L168 | What we stand FOR — the belief / truth we'll tell that the category won't (even when it costs … | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L169 | The Attitude — the personality + tone NO incumbent occupies (if they're all warm / soft / poli… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L170 | The Uncopyable Test — ask: "if the #1 competitor tried to adopt this positioning tomorrow, wou… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L171 | Whole-store thread — the position must live on EVERY surface, not one ad: the name, the About-… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L172 | Weakness-as-weapon — being small / new / broke is an ASSET here: underdog vs. rich incumbents … | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L173 | Guardrails: (1) you must actually BE what you claim — a hypocritical position detonates harder… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L174 | Output (lock one line): "We are the \[attitude\] brand that stands FOR \[truth\] and AGAINST \… | OK | Doc 4 §4B (Enemy, FOR, Attitude, Uncopyable, Thread, Weakness, Guardrails, locked line) |  |
| L175 | 5 · Awareness level — Where is she: Unaware → Problem → Solution → Product → Most aware? Each … | OK | Doc 1 §5 + Funnel type |  |
| L176 | Here, name the funnel type her stage needs; the final pick is made once, in the Funnel Map. | OK | Doc 1 §5 + Funnel type |  |
| L177 | Measure it, don't guess (two ways): (1) Discourse-volume proxy — search "\[problem\] + Reddit"… | OK | Doc 1 §5 (1) discourse proxy + (2) bank split, % across 5 stages, unaware INFERENCE |  |
| L178 | Pages and pages of threads = she clearly knows the problem (at least problem-aware); barely an… | OK | Doc 1 §5 (1) discourse proxy + (2) bank split, % across 5 stages, unaware INFERENCE |  |
| L179 | How burned / skeptical she is gets measured in §8, not here. (2) Real-data split — sort the §2… | OK | Doc 1 §5 (1) discourse proxy + (2) bank split, % across 5 stages, unaware INFERENCE |  |
| L180 | Report the counts as a % split across the 5 stages, so you enter where the MAJORITY actually s… | OK | Doc 1 §5 (1) discourse proxy + (2) bank split, % across 5 stages, unaware INFERENCE |  |
| L181 | Unaware people don't post — that slice can only be estimated, so label it INFERENCE. | OK | Doc 1 §5 (1) discourse proxy + (2) bank split, % across 5 stages, unaware INFERENCE |  |
| L182 | Low awareness? Bridge a symptom → the problem. | OK | Doc 1 §5 Symptom → problem bridge |  |
| L183 | When the market doesn't know the problem exists, don't sell the problem cold. | OK | Doc 1 §5 Symptom → problem bridge |  |
| L184 | Find a symptom she already notices and already wants gone (or one that becomes urgent once she… | OK | Doc 1 §5 Symptom → problem bridge |  |
| L185 | Hunt symptoms in the research (Google AI-overview for "signs of \[problem\]", then "\[symptom\… | THIN | Doc 1 §5 bridge | Used vet papers + bank counts; no logged "signs of [problem]" search → expert pages → symptom + Reddit |
| L186 | No AI-overview tool: firecrawl_search "signs of \[problem\]" → read the top medical / expert p… | THIN | Doc 1 §5 bridge | Used vet papers + bank counts; no logged "signs of [problem]" search → expert pages → symptom + Reddit |
| L187 | 6 · Consciousness level — Her emotional state: where she sits on the [Map](https://substackcdn… | OK | Doc 3 §6 (map names only, 14 tags + counts, quotes) |  |
| L188 | Use the emotion names only — ignore the numbers on the map (they aren't real science and never… | OK | Doc 3 §6 (map names only, 14 tags + counts, quotes) |  |
| L189 | Back her current state with real quotes + the §2C emotional-state tag counts (e.g. | OK | Doc 3 §6 (map names only, 14 tags + counts, quotes) |  |
| L190 | Fear 38 · Shame 21 · Apathy 9). (Awareness = how much she knows. | OK | Doc 3 §6 (map names only, 14 tags + counts, quotes) |  |
| L191 | Consciousness = how she feels about it.) | OK | Doc 3 §6 (map names only, 14 tags + counts, quotes) |  |
| L192 | 7 · Funnel level — Top, middle, or bottom — where this traffic sits. | OK | Doc 1 §7 |  |
| L193 | "This traffic" = the cold traffic your launch ads will reach (the §3 ICP at her §5 stage). Sta… | OK | Doc 1 §7 |  |
| L194 | 8 · Sophistication stage — How tired the MARKET is ([map](https://swipefile.com/wp-content/upl… | OK | Doc 1 §8 The level |  |
| L195 | Level 1 — Birth of the market: just make the claim. | OK | Doc 1 §8 The level |  |
| L196 | Level 2: make the claim BIGGER than the competition's. | OK | Doc 1 §8 The level |  |
| L197 | Level 3: introduce a mechanism — a logical reason WHY your claim is achievable (Section 13). | OK | Doc 1 §8 The level |  |
| L198 | Level 4: create a BETTER mechanism, or an upgraded version of the previous one. | OK | Doc 1 §8 The level |  |
| L199 | Level 5: skepticism is at the max — she no longer believes in ANY mechanism. New advanced stra… | OK | Doc 1 §8 The level |  |
| L200 | Prove the level, don't pick it by feel: classify every §1 competitor ad you captured by what i… | OK | Doc 1 §8 Ad classification (349 ads) + burned 163 |  |
| L201 | 9 · Beliefs: now → needed — What she believes now vs. what she must believe to buy. Map how to… | OK | Doc 3 §9 now → needed table |  |
| L202 | The One Belief (Evaldo Albuquerque): sum the whole sale in one line before you write §9B — "Th… | THIN | Doc 3 §9 draft + §13 Step 7 rewrite | Core = CONNECTION 90 (Doc 3 own count) vs Doc 2 §10A LOVE & BELONGING 168; #3 core differs; Doc 3 asks ORCH to align — not done |
| L203 | 9B · The Belief Chain (North Star) — the ≤6 beliefs she MUST hold before she'll buy, written a… | OK | Doc 3 §9B (6 beliefs, counts, proof, re-checked) |  |
| L204 | Each belief: what she believes now (quote + §2C count) → the belief she needs → the proof that… | OK | Doc 3 §9B (6 beliefs, counts, proof, re-checked) |  |
| L205 | 10 · Everything about the ICP — Pains · objections · needs · core desires / dream outcome · mi… | OK | Doc 2 §10 (all items, counts, launch/post-op/DM splits) |  |
| L206 | Pulled from the §2C data bank — list every distinct one, then rank — every pain, desire, objec… | OK | Doc 2 §10 (all items, counts, launch/post-op/DM splits) |  |
| L207 | Past victories + failures: where she's WON before (what worked, even briefly — shows what she … | OK | Doc 2 §10 Past victories / failures (non-product) |  |
| L208 | Product failures → refer to §10B items by name. Only add here the failures that weren't a prod… | OK | Doc 2 §10 Past victories / failures (non-product) |  |
| L209 | Goals — near + far: her short-term wins (what she wants this week/month) AND her long-term dre… | OK | Doc 2 §10 Goals |  |
| L210 | The 4 forces (Jobs-to-be-Done — she only switches when Push + Pull beat Anxiety + Habit): Push… | OK | Doc 2 §10 4 forces |  |
| L211 | 10A · Desire Ladder (surface → core) — run on ALL desires, every time — Ranking desires by raw… | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L212 | For each surface desire from the §10 list (all of them, not a top handful), ask "why does she … | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L213 | Stop a ladder when the next "why" just repeats the last answer — that's the root. | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L214 | Ladder them ALL, extract every core — run the ladder on every surface desire you can get from … | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L215 | Then rank the cores — once every desire is laddered, tally how many surface desires + §2C snip… | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L216 | Anchor every rung in data — each "why" = a §2C snippet (quote + count) or marked INFERENCE. Ne… | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L217 | Output: (1) the full map — surface desire (n) → why → why → CORE DRIVER for every desire; (2) … | OK | Doc 2 §10A (11 ladders + ranked cores) |  |
| L218 | Wire it in — the surface desire = what the hook/ad says (she recognizes it); the top cores = w… | THIN | Doc 2 §10A wire-in; Doc 3 §9; Doc 4 §4B | Doc 3 One Belief pointed at its own core count, not §10A ranking (see L202) |
| L219 | Mirror of §13: §13 ladders the problem to its root cause ("why is this happening?"); this ladd… | OK | Doc 2 §10A + Doc 3 §13 |  |
| L220 | 10B · Existing Solutions Teardown — tear apart every alternative she already uses: | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L221 | What she uses now — all of it (competitors, DIY, home remedies, doing nothing). | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L222 | What she LIKES about it — keep this in your offer too. | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L223 | What she DISLIKES about it — this is your differentiation. | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L224 | Horror stories — the worst experiences people had with those solutions (grab the real quotes —… | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L225 | Do they even believe these solutions work? — if YES, you've got more convincing to do; if NO, … | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L226 | Source: Amazon 1★ + 5★, forums, Reddit. | OK | Doc 2 §10B (20 alternatives + doing nothing) |  |
| L227 | Rank the alternatives by §2C failed-solution count; at least 1 sourced horror-story quote + 1 … | THIN | Doc 2 §10B ranked | Items 17–20 (1–4 rows) have no horror quote and no "none in bank" line; item 16 no like |
| L228 | 11 · Objections → answers (2 columns) — Every worry you don't answer, she answers for herself,… | OK | Doc 3 §11 (18 rows, checklist, power move, HAVE/CAN/DON'T) |  |
| L229 | For each: say the worry in her own words → kill it with proof (guarantee, a number/study, a te… | OK | Doc 3 §11 (18 rows, checklist, power move, HAVE/CAN/DON'T) |  |
| L230 | Run this checklist so none slip through: price · "will it work" · "for someone like me" · trus… | OK | Doc 3 §11 (18 rows, checklist, power move, HAVE/CAN/DON'T) |  |
| L231 | Power move: raise the product's most obvious flaw first, then flip it — it reads as honesty. (… | OK | Doc 3 §11 (18 rows, checklist, power move, HAVE/CAN/DON'T) |  |
| L232 | Rank + reality-check: list objections highest §2C count first. Tag every proof HAVE NOW · CAN … | OK | Doc 3 §11 (18 rows, checklist, power move, HAVE/CAN/DON'T) |  |
| L233 | Now LOCK §2, §4, and §4B: go back and update them with what §10–§11 found (the enemy and the r… | OK | Doc 3 §11 lock note + Doc 1 §2 LOCK |  |
| L234 | 12 · Authority figure — Who SHE actually trusts in this niche (don't assume a doctor). Borrow … | OK | Doc 3 §12 |  |
| L235 | List the top 3–5 by §2C count. For each: name · type (doctor / creator / community figure / fe… | THIN | Doc 3 §12 Top 5 | "Reach" not quantified (e.g. creator follower counts, AU physio group size) |
| L236 | 13 · Unique mechanism (UMP → UMS) — The logical reason this product works when everything she … | OK | Doc 3 §13 intro + UMP/UMS |  |
| L237 | What a mechanism IS: an explanation that answers 4 questions, in order: | OK | Doc 3 §13 intro + UMP/UMS |  |
| L238 | Why does her problem exist (the hidden root cause)? | OK | Doc 3 §13 intro + UMP/UMS |  |
| L239 | Why did everything she tried fail? | OK | Doc 3 §13 intro + UMP/UMS |  |
| L240 | What actually needs to happen instead? | OK | Doc 3 §13 intro + UMP/UMS |  |
| L241 | How does this product make that happen? | OK | Doc 3 §13 intro + UMP/UMS |  |
| L242 | What it is NOT: a feature, an ingredient list, a benefit, an outcome, a product name, a slogan… | OK | Doc 3 §13 intro + UMP/UMS |  |
| L243 | 🐱 UMP vs UMS (research both fully — you can't define either until the research surfaces them): | OK | Doc 3 §13 intro + UMP/UMS |  |
| L244 | UMP = mechanism of the PROBLEM — the hidden root cause behind her symptom. A strong UMP takes … | OK | Doc 3 §13 intro + UMP/UMS |  |
| L245 | UMS = mechanism of the SOLUTION — what this product does that gets around that exact cause. It… | OK | Doc 3 §13 intro + UMP/UMS |  |
| L246 | Step 1 — Gather the raw material. | OK | Doc 3 §13 Step 1 |  |
| L247 | Start with what's already here: §10B (existing solutions) + the §2C failed-solution / misconce… | OK | Doc 3 §13 Step 1 |  |
| L248 | Then go get more. | OK | Doc 3 §13 Step 1 |  |
| L249 | The research so far was collected for other sections and is almost never enough for the mechan… | OK | Doc 3 §13 Step 1 |  |
| L250 | Run dedicated research for this step — her side (reviews, Reddit, forums, comments, competitor… | OK | Doc 3 §13 Step 1 |  |
| L251 | Keep going until every link in Step 2 is backed by real sources; if something truly can't be f… | OK | Doc 3 §13 Step 1 |  |
| L252 | Capture everything — don't filter yet: everything she tried that didn't work (+ her own explan… | OK | Doc 3 §13 Step 1 |  |
| L253 | Step 2 — Map the problem as a 4-link chain (every link fully documented, with sources): | OK | Doc 3 §13 Step 2 (4-link chain) |  |
| L254 | Trigger — what starts it. | OK | Doc 3 §13 Step 2 (4-link chain) |  |
| L255 | Hidden process — what happens that she can't see. This is the core of the UMP; research it dee… | OK | Doc 3 §13 Step 2 (4-link chain) |  |
| L256 | Visible symptom — what she actually notices. | OK | Doc 3 §13 Step 2 (4-link chain) |  |
| L257 | Why the failed solutions missed it — show, solution by solution, that they act on the symptom … | OK | Doc 3 §13 Step 2 (4-link chain) |  |
| L258 | Step 3 — Map the solution. For the product, document: exactly which link of the chain it acts … | OK | Doc 3 §13 Step 3 (incl. does NOT do) |  |
| L259 | Step 4 — Draft at least 3 UMP → UMS candidate pairs. | OK | Doc 3 §13 Step 4 (5 pairs) |  |
| L260 | Every pair must come from THIS market's research. | OK | Doc 3 §13 Step 4 (5 pairs) |  |
| L261 | There's no fixed sentence pattern to follow — for each pair, find the framing that fits what t… | OK | Doc 3 §13 Step 4 (5 pairs) |  |
| L262 | Study how the strongest competitors and adjacent markets explain their mechanisms for inspirat… | OK | Doc 3 §13 Step 4 (5 pairs) |  |
| L263 | Step 5 — Run every candidate pair through these checks. Record the result; don't delete a cand… | OK | Doc 3 §13 Step 5 (honesty check uses AU regulatory facts; §2B removed) |  |
| L264 | 90% familiar, 10% new: write down what part she already believes, and the ONE new piece the me… | OK | Doc 3 §13 Step 5 (honesty check uses AU regulatory facts; §2B removed) |  |
| L265 | Clarity test: could an 11-year-old repeat it back after hearing it once? If it needs a long ex… | OK | Doc 3 §13 Step 5 (honesty check uses AU regulatory facts; §2B removed) |  |
| L266 | Plain-words test for any term we might use: say just the term with no explanation — could a st… | OK | Doc 3 §13 Step 5 (honesty check uses AU regulatory facts; §2B removed) |  |
| L267 | Honesty check (§2B): does the product actually own this mechanism, and is every claim sayable?… | OK | Doc 3 §13 Step 5 (honesty check uses AU regulatory facts; §2B removed) |  |
| L268 | Step 6 — Score and pick a lead. | OK | Doc 3 §13 Step 6 (scores + TAKEN quotes + lead) |  |
| L269 | For each pair score: proof available now (Y/N) · already used by a §1 competitor (check the TA… | OK | Doc 3 §13 Step 6 (scores + TAKEN quotes + lead) |  |
| L270 | Pick a lead pair and show every score. | OK | Doc 3 §13 Step 6 (scores + TAKEN quotes + lead) |  |
| L271 | Keep all 3 pairs and all research in the doc — runners-up become angles and backups. | OK | Doc 3 §13 Step 6 (scores + TAKEN quotes + lead) |  |
| L272 | Step 7 — Finish. | OK | Doc 3 §13 Step 7 (metaphor, proof list, summaries, One Belief rewrite, lifespan) |  |
| L273 | Core metaphor: one simple picture that makes the lead mechanism instantly graspable — research… | OK | Doc 3 §13 Step 7 (metaphor, proof list, summaries, One Belief rewrite, lifespan) |  |
| L274 | Proof list: match every mechanism claim to proof — a study (with link), a demo you can film, a… | OK | Doc 3 §13 Step 7 (metaphor, proof list, summaries, One Belief rewrite, lifespan) |  |
| L275 | One-sentence summary of each: "UMP: …" and "UMS: …" in her words, at a 5th–8th grade level. | OK | Doc 3 §13 Step 7 (metaphor, proof list, summaries, One Belief rewrite, lifespan) |  |
| L276 | Now rewrite the §9 One Belief with this lead mechanism, and re-check §9B against it. Write wha… | OK | Doc 3 §13 Step 7 (metaphor, proof list, summaries, One Belief rewrite, lifespan) |  |
| L277 | Lifespan: the lead mechanism becomes the brand's mechanism — lock it after the first ad test c… | OK | Doc 3 §13 Step 7 (metaphor, proof list, summaries, One Belief rewrite, lifespan) |  |
| L278 | 13B · Discovery Story — the origin story of the mechanism/product: the struggle before it, how… | OK | Doc 3 §13B (built from §18B A3+A2+A1) |  |
| L279 | This is the spine of the advertorial. | OK | Doc 3 §13B (built from §18B A3+A2+A1) |  |
| L280 | Even for a sourced product, build it from real, verifiable history — the true history of the p… | OK | Doc 3 §13B (built from §18B A3+A2+A1) |  |
| L281 | Every fact gets a source (§20 B fact-checks it); never invent a founder, an expert, or an even… | OK | Doc 3 §13B (built from §18B A3+A2+A1) |  |
| L282 | Then pull real emotional beats from customer stories in the research. | OK | Doc 3 §13B (built from §18B A3+A2+A1) |  |
| L283 | Collect the §18B history candidates before writing this section (the features / triggers / his… | OK | Doc 3 §13B (built from §18B A3+A2+A1) |  |
| L284 | 14 · Voice — Exactly how she talks. Save a swipe of her real phrases to drop into hooks and co… | OK | Doc 2 §14 (journey, 66-phrase swipe 42★, 5 buckets not in §10) |  |
| L285 | Emotional Journey: map the arc — Awareness → Frustration → Desperation / seeking a fix → Relie… | OK | Doc 2 §14 (journey, 66-phrase swipe 42★, 5 buckets not in §10) |  |
| L286 | Swipe size: at least 50 short, vivid phrases (her metaphors, exaggerations, her own labels — e… | OK | Doc 2 §14 (journey, 66-phrase swipe 42★, 5 buckets not in §10) |  |
| L287 | Quote buckets: as you scrape, sort real quotes into pain/frustration · mindset · deep fears · … | OK | Doc 2 §14 (journey, 66-phrase swipe 42★, 5 buckets not in §10) |  |
| L288 | "As you scrape" = sort the §2C quotes; use quotes not already shown in §10. | OK | Doc 2 §14 (journey, 66-phrase swipe 42★, 5 buckets not in §10) |  |
| L289 | Words to USE vs. words to AVOID: USE = her exact words from the §2C data bank (the swipe) — th… | OK | Doc 2 §14 Words to USE / AVOID |  |
| L290 | AVOID = words she never uses: clinical / technical terms, marketer-speak, and the hype words t… | OK | Doc 2 §14 Words to USE / AVOID |  |
| L291 | List each avoid-word with the plain word she'd say instead (e.g. "hallux valgus" → "bunion"). | OK | Doc 2 §14 Words to USE / AVOID |  |
| L292 | An avoid-word may appear ONLY on the product page or FAQ when it's needed for accuracy or educ… | OK | Doc 2 §14 Words to USE / AVOID |  |
| L293 | 15 · Competitor Offers + Price Ladder — Go through EVERY competitor named earlier on this page… | MISSING | Doc 4 §15 (31 blocks) | 13 §1 sellers have no offer block and no "cart not walked — why": Rabbitgoo, Quirkycrates, Beautidollee, KildePet, Canbloom, Dog Years, Pawprint Lab, Dog Friendly Co., Selene Pets, Furorra, OrthoLift/Elevano, Wheels4Dogs, Rehab Fur Your Pet |
| L294 | To keep it fast: for Shopify stores, first firecrawl_scrape [domain]/products/[handle].js (eve… | OK | Doc 4 §15 Method (.js + one Playwright loop) |  |
| L295 | A store the script can't get through → write "cart not walked — why" in its block. | THIN | Doc 4 §15 | "Cart not walked — why" given for walled stores, but not for the 13 skipped names (L293) |
| L296 | From those files (and the .js data), capture everything they sell with. | OK | Doc 4 §15 (stopped at checkout) |  |
| L297 | Go as far as the checkout page and stop at the payment step — never enter payment details, nev… | OK | Doc 4 §15 (stopped at checkout) |  |
| L298 | One-time purchase: the single-unit price · the compare-at / "was" price. | OK | Doc 4 §15 blocks |  |
| L299 | Bundles + tiers: every quantity tier (1 / 2 / 3-pack…) + price per unit · BOGO · subscription … | OK | Doc 4 §15 blocks |  |
| L300 | Free gifts + bonuses: what's thrown in, at which tier, and the "value" they claim. | OK | Doc 4 §15 blocks |  |
| L301 | Upsells + cross-sells: order bumps · cart add-ons · shipping protection · warranties — each wi… | OK | Doc 4 §15 blocks |  |
| L302 | Guarantee + returns: length · conditions · who pays return shipping · where returns go. | OK | Doc 4 §15 blocks |  |
| L303 | Shipping: free-shipping threshold · stated delivery times. | OK | Doc 4 §15 blocks |  |
| L304 | Discount mechanics: pop-up offers (what they give for email / SMS) · countdowns · coupon codes… | THIN | Doc 4 §15 blocks | Pop-up email/SMS offers mostly not captured (headless; pop-ups did not fire) |
| L305 | Where it's weak / missing — the gap you can beat. | OK | Doc 4 §15 gaps + summary table + 3 lines |  |
| L306 | Output: one short block per competitor (bold name, one line per item above, the page URL as th… | OK | Doc 4 §15 gaps + summary table + 3 lines |  |
| L307 | Price ladder: the same (or closest) product's REAL price at every level — AliExpress / CJ (not… | OK | Doc 4 §15 Price ladder (Alibaba/CJ/AliExpress → Amazon → TikTok Shop none → rivals) |  |
| L308 | Offer inputs for Step 2: the problems your offer stack must solve (top of §10 + §11) · the gua… | OK | Doc 4 §15 Offer inputs (Offer Build ref opened) | KPI re-run at test price (deferred by Nikita 2026-11-28) |
| L309 | 16 · Psychological solution — Not just the logical fix (the product) — the emotional fix under… | OK | Doc 3 §16 |  |
| L310 | 17 · Features → benefits — Every feature → its benefit → the desire it hits → the struggle it … | OK | Doc 3 §17 (11 features + weak-claim list) |  |
| L311 | 18 · Trigger events — What makes her start looking for a fix. Use these in your ad hooks later. | OK | Doc 2 §18 (19 triggers, ranked, quotes + URLs) |  |
| L312 | At least 8, ranked by §2C trigger count. Each = a concrete moment (what just happened + where … | OK | Doc 2 §18 (19 triggers, ranked, quotes + URLs) |  |
| L313 | 18B · Curiosity & Corruption Angles (hook fuel) — mine the market's history: | OK | Doc 3 §18B (5 lost + 5 corruption, URLs, searches listed) |  |
| L314 | Lost / forgotten / suppressed solution — did someone try to fix this before in a unique way (e… | OK | Doc 3 §18B (5 lost + 5 corruption, URLs, searches listed) |  |
| L315 | Corruption / "Fall from Eden" — did this pain used to not exist, or be smaller? What outside f… | OK | Doc 3 §18B (5 lost + 5 corruption, URLs, searches listed) |  |
| L316 | At least 2 candidates per type, each with a URL — none real? write "none found" + the searches… | OK | Doc 3 §18B (5 lost + 5 corruption, URLs, searches listed) |  |
| L317 | Source: Google ("history of \[problem\]", "popular \[category\] of the 1900s", "where \[proble… | OK | Doc 3 §18B (5 lost + 5 corruption, URLs, searches listed) |  |
| L318 | The Funnel Map (do this before building any page) | OK | Doc 4 Funnel Map (Discovery Stack, every stage, post-op cell) |  |
| L319 | Fill out the exact full funnel structure you're going to build for THIS product. First pick th… | OK | Doc 4 Funnel Map (Discovery Stack, every stage, post-op cell) |  |
| L320 | Each page continues the conversation — it never repeats what the last touchpoint already said. | OK | Doc 4 Funnel Map (Discovery Stack, every stage, post-op cell) |  |
| L321 | Ad (does x) → Pre-sell page (Does X, gives the mechanism + proof) → Product page (sells THIS p… | OK | Doc 4 Funnel Map (Discovery Stack, every stage, post-op cell) |  |
| L322 | Fill in every stage for THIS product — replace every "x": what the ad does · which mechanism +… | OK | Doc 4 Funnel Map (Discovery Stack, every stage, post-op cell) |  |
| L323 | 20 · Verify — Run agent-reach + product-pulse to fact-check the whole doc. Nothing ships unver… | PLANNED | verify/RESULT-K2.md, RESULT-K3.md | ORCH (planned, not a gap): K1 result not in verify/ yet; product-pulse fact-check pass to log |
| L324 | A) Run every skill / tool this page names — in "Skills to use" AND inline in any section (incl… | PLANNED | — | ORCH (planned, not a gap): §20 A tool list (Doc 4 + final message) |
| L325 | B) Adversarial fact-check — skeptics told to REFUTE, not confirm: the wedge, "the market is re… | PLANNED | K2 ✅ · K3 ✅ | ORCH (planned, not a gap): K1 (wedge / market / uncontested) still running |
| L326 | C) Completeness check — re-open THIS page and check every heading, bullet, and sub-bullet agai… | OK | verify/RESULT-C.md (this check) |  |
| L327 | D) Self-approval — every box true, or (after a real attempt) the reason it can't be, written i… | PLANNED | — | ORCH (planned, not a gap): §20 D self-approval |
| L328 | [ ] Every line on this page is covered in the 4 docs, thorough, and sourced (or flagged infere… | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L329 | [ ] Every skill / tool this page names was run, substituted (named), or marked ➖ (fallbacks on… | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L330 | [ ] The §2C data bank has 100+ snippets from 4+ source types (or the real number + why), and e… | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L331 | [ ] Every historical / medical / stat claim that could enter ad copy is verified with a URL (o… | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L332 | [ ] The wedge passes the Purple Ocean Gate (§2): painkiller + uncontested + a real MARKET. | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L333 | [ ] The §2B compliance table matches the product's actual category. | OK | n/a: §2B removed 2026-11-03; Doc 4 note applies AU facts |  |
| L334 | [ ] Economics use the REAL price (no fake welcome-deal teaser). | BLOCKED | Doc 1 Pre-0 / Doc 4 §15 (real prices shown, no teaser) | Economics (deferred by Nikita 2026-11-28) |
| L335 | [ ] Product / mechanism gaps are flagged honestly. | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L336 | [ ] The Funnel Map is filled — every stage, for THIS product. | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L337 | [ ] §2, §4, §4B were LOCKED after §11 and the §9 One Belief rewritten after §13 — what changed… | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L338 | [ ] The target region came from Pre-0 (not guessed), and Audit first is done. | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L339 | [ ] Each of the 4 docs has the folder link + Top 5 takeaways at the top and its own Sources li… | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L340 | [ ] Corrections from verification are reported, not hidden. | PLANNED | evidence in this check | ORCH (planned, not a gap): tick in §20 D |
| L341 | Only then upload (How to deliver, steps 3–4), open every link to confirm it works, say "verifi… | PLANNED | — | ORCH (planned, not a gap): upload + open links + "verified & self-approved" |
| L342 | ➡️ Feeds: Step 2 (offer/store/funnel), Step 3 (ad angles), Step 4 (scripts). | OK | n/a |  |
| L343 |  | OK | n/a |  |
| L344 | AFTER You have gotten ai to do this research you need to now sit down analyse everything and h… | PLANNED | — | ORCH (planned, not a gap): tell Nikita in final message |
| L345 | Changelog | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |
| L346 | 2026-10-18 — Customer-research depth upgrade — stop desires / pains / beliefs coming back surf… | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |
| L347 | Global "Count it, don't guess" rule — every customer list (pains · desires · needs · objection… | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |
| L348 | §10 (Everything about the ICP) — the "pulled from §2C" bullet now reads list every distinct on… | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |
| L349 | §10A · Desire Ladder (NEW) — ladder every surface desire ("why does she want that?" ×3–5) down… | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |
| L350 | Left unchanged on purpose: the §9B belief chain stays ≤6 — that's the persuasion sequence, not… | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |
| L351 | Heads-up: this fixes the method only. Research already run under the old version (e.g. Women's… | OK | n/a changelog (method applied: Doc 2 §10 + §10A) |  |

## 2 · Gaps to fill (most important first)
1. **SimilarWeb was never run** (L073/L074/L093/L124, L154 thin). The page makes it mandatory for §1 traffic and §3 demographics. Its fallback ("if SimilarWeb is blocked, mark INFERENCE") doesn't apply, because nobody tried it.
   - Fill: `firecrawl_scrape` similarweb.com/website/helpemup.com (age + gender → Doc 2 §3 age field), plus pawwie.store, getcanineassist.com and viroku.com (visit ranges → Doc 1 §1 Picks 2–3 traffic). Label the results DATA.
2. **No TikTok ad sweep** (L081/L096, L126 thin). The page requires WH `search_tiktok_ads` with countries for §0B·§1·§2·§15. Only `get_store_top_ads` tiktok ran, and only for HEU (0 ads). Google ads were pulled only for the helpemup.com domain. There was no AU keyword or country sweep, and no TikTok/Google top ads for Pawwie or Canine Assist.
   - Fill: `search_tiktok_ads` ("lift harness", "dog sling", "senior dog back legs") for AU, then US/GB; `search_google_ads` with country AU; `get_store_top_ads` tiktok + google for pawwie.store and getcanineassist.com. Add one line each to Doc 1 §0B/§1/§2 (white-space proof) and Doc 4 §15.
3. **§15 isn't every competitor** (L293, L295 thin). Doc 4 lists 13 §1 sellers under "no offer captured" with no offer block and no "cart not walked — why":
   - Rabbitgoo, Quirkycrates, Beautidollee, KildePet, Canbloom, Dog Years, Pawprint Lab, Dog Friendly Co., Selene Pets, Furorra, OrthoLift/Elevano, Wheels4Dogs, Rehab Fur Your Pet.
   - GingerLead has no product URL.
   - Fill: add a /products/*.js pull plus one line per seller, or a per-name "not walked — why" (e.g. substitute or closed store).
4. **§20 B is incomplete.** K2 and K3 results are in verify/. **K1 (wedge / "market is real" / "uncontested in AU") has no RESULT yet**, so §20 D can't tick L325/L332 until it lands.
5. **The core desire is out of sync between docs** (L202/L218 thin):
   - Doc 3 §9 draft + §13 rewrite: #1 CONNECTION 90 rows, then SECURITY 78, CONTROL 44, DIGNITY 29, TIME 8 (its own compute).
   - Doc 2 §10A: LOVE & BELONGING 168, SECURITY 94, SELF-WORTH 57, FREEDOM 53, CONTROL 44, TIME 38.
   - Doc 3 says "Orchestrator: swap in §10A's ranking if it differs". That swap wasn't done, and Doc 4 cites both. The #1 core agrees in meaning, so this is an edit only: restate Doc 3 §9/§13 with the §10A counts.
6. **Long-list expansion was run on HEU only** (L120/L076 thin). `find_similar_shops` + `brief_competitor` ran on helpemup.com only, and the page says "each competitor". Run `find_similar_shops` on pawwie.store, getcanineassist.com and viroku.com, then add any new AU sellers to the Doc 1 §1 long-list.
7. **§10B small items are missing quotes** (L227 thin). Items 17–20 (Ruffwear, OneTigris, Stroller, Coodeo; 1–4 rows each) have no horror quote, and item 16 has no "like". Add "none in bank (n rows)" where true, as item 15 already does.
8. **Minor items:**
   - **§12 (L235):** "reach" isn't quantified. Add follower counts for mybrownnewfies and the AU physio group size.
   - **§5 (L185/L186):** no logged "signs of [problem]" search → expert page → symptom + Reddit trail. The bridge uses vet papers instead (acceptable, but note it).
   - **§14 forum tactics (L071/L092):** only Reddit is ranked by replies. germanshepherds.com and dogforum.com thread lists weren't ranked.
   - **§15 pop-ups (L304):** email/SMS pop-up offers are mostly uncaptured (headless).
   - **Audit first / §1 funnels (L090):** used Firecrawl, not Playwright (🔁 logged in P1A). Fine, but list it in §20 A.

**Not gaps (known run decisions, recorded as blocked/planned):**
- Pre-0 KPI math + L102–L110, L308 re-run, L334: deferred by Nikita 2026-11-28.
- §2B removed by the operator 2026-11-03.
- Ad Library UI login wall: WH + Meta API used instead 🔁.
- agent-reach CLI absent: Firecrawl/Arctic Shift used instead 🔁.
- Gethookd disconnected: WH used instead.
- Whirlpool returned 403; ProductReview AU had 0 results.
- Top 5 + folder link + §20 A/D, written by the orchestrator.
- Notion replaces Drive (L004/L005/L016/L099/L013).

## 3 · Source types mined (with evidence)
| Source type | Mined? | Evidence |
|---|---|---|
| **Reddit** | ✅ | 444 bank rows (Arctic Shift + Firecrawl). 62 thread titles by comment count (data/thread_titles_V1.md). Discourse counts in data/discourse_V1.md. AU subs checked (near-silent). Doc 1 §5, Doc 2 §14. |
| **Amazon 4–5★** | ✅ | 119 rows (100 × 5★, 19 × 4★). 16 US /dp/ listings via the Firecrawl Amazon provider, 6 UK + 6 AU /dp/ scrapes (data/amazon_trick_V2.md). |
| **Amazon 1–2★** | ✅ thin | 14 rows (9 × 1★, 5 × 2★) + 9 × 3★. Amazon's 1★ filter sits behind sign-in (not bypassed). 1–2★ wording came from HEU Judge.me (67 low reviews), Walmart (rating-ascending, 44), Chewy (44) and Trustpilot (1) instead: **114 low-star rows total** across sources. |
| **Forums** | ✅ | 83 rows (germanshepherds.com, dogforum.com, labradorforums.co.uk, Facebook-group snippets 38 + 10). Whirlpool 403 · ProductReview.com.au 0 (logged). |
| **TikTok** | ✅ comments / ❌ ads | 51 TikTok comment rows (+151 YouTube). TikTok Shop: WH `search_tiktok_products` AU = 0 (not covered), US = 1 irrelevant (Doc 1 §0B S28). **TikTok ads: not swept** (gap 2). |
| **Facebook Ad Library** | 🔁 | UI = login shell (P1C Playwright, not bypassed). Meta API page-scoped counts were used instead (HEU 0 AU ever, PawLift 442 AU, Pawwie 131 AU; Doc 1 S17), plus WH `search_facebook_ads`: 349 unique ads logged (adlog_au 209 + adlog_us 159). |
| **Competitor pages** | ✅ | Firecrawl PDP/listicle/policy scrapes (HEU, Pawwie, Canine Assist, Viroku, Hollogoods, PawLift, AU stockists). O1 headless Playwright walked 36 URLs: **25 carts to checkout**, stopped at payment (Doc 4 §15, data/offers_raw/). |
| Also | ✅ | X 5 rows (product-pulse pass) · news comments 5 · YouTube 151 · Walmart / Chewy / Waggle AU / Dogs in Motion reviews · Google Trends 5 markets · Google Ads (HEU domain) · Etsy (firecrawl query) · patents + vet literature (Doc 3 S2–S81). |
