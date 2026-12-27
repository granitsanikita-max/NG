# AUDIT — completeness check of the four Step 1 docs (playbook §20 C)

Audit date: 27 Dec 2026. Checked: `docs/Doc1.md` … `docs/Doc4.md` against `step1-page.md`, row by row through `step1-ledger.md` (350 rows). Row-by-row result: `LEDGER-final.md`. Nothing in the docs was edited and no new evidence was collected. Counts of the bank and the ad log below were re-run by script on `DATABANK.csv` and `P2A-ad-log.csv`.

Scope reminder: US women in perimenopause who are exhausted. No product chosen, by the owner's instruction.

**Two things changed in the folder while this audit ran.** (1) Two fact-check files appeared: `FC2-science.md` (10:58, on Doc 3) and `FC1-market.md` (11:01, on Doc 1 and SPINE: 62 claims, 34 confirmed, 20 corrected, 8 not verifiable). They are not audited here. The four docs were last changed at 10:36–10:43, so none of those corrections is in them. (2) Another session's commit (`ae7634d`) swept an earlier save of `LEDGER-final.md` into git. This auditor made no commit; the file on disk is newer than the committed copy by five rows (L003, L323, L325, L331, L340), and `AUDIT.md` is uncommitted.

---

## 1 · Counts by status

| Status | Rows | Share |
|---|---|---|
| done | 230 | 66% |
| partly | 56 | 16% |
| blocked | 64 | 18% |
| missing | 0 | 0% |

- **No whole row is missing.** Six sub-steps inside `partly` rows were skipped with no reason on file; they are listed at the end of §2.
- **Blocked, by reason:** product not chosen 31 · lead's step after verification 31 · source blocked and not worked around 2.
- **Partly, by kind of row:** tool rows 31 · do rows 17 · standards 6 · output rows 2.
- The ledger has no row L140. Ids run L001–L351. No page line appears to be lost.

| Kind | done | partly | blocked |
|---|---|---|---|
| STANDARD (34) | 23 | 6 | 5 |
| OUTPUT (8) | 2 | 2 | 4 |
| DO (233) | 175 | 17 | 41 |
| TOOL (67) | 30 | 31 | 6 |
| GATE (8) | 0 | 0 | 8 |

---

## 2 · Every `partly` row, most important first, with the fix

All 56 partly rows appear once below. Rows with the same gap share a line.

| # | Rows | What is missing | What would fix it |
|---|---|---|---|
| 1 | L200 | §8 level rests on a hand classification of 209 of the 650 logged ads. The other 441 (all 40 Haima and 37 SPNutrition rows among them) carry a loose tag the doc itself calls unreliable. Not disclosed in Doc1: 137 of those 209 ads were found by earlier-pass searches worded "NAD+ menopause energy", "NAD+ perimenopause exhausted" or "NMN perimenopause" | Hand-classify the 441 new-pass rows from `P2A-ad-log.csv` (or, at the least, Haima, SPNutrition and the 10 large sellers) by the same strict rule; state the sample's origin in Doc1 "The ad count"; restate the level |
| 2 | L293, L296 | §15 is a sample. 47 pages walked; 63 smaller ad sellers, 32 general sellers, 13 earlier-pass names and 6 others are listed as "not walked". SPNutrition, an indirect competitor in Doc1 "1.3", has no offer block | One more scripted walk of the "D. On the long-list, offer not captured" list, SPNutrition first; or a stated rule for which sellers are left out and why |
| 3 | L212, L213, L349 | Desire ladders stop after 1 or 2 "why" steps (ladders 8, 12, 14 after 1). The page asks for 3–5, or a stop when the next "why" repeats. No ladder says it stopped for that reason | Take each ladder one or two steps further from bank rows, or add "next why repeats" where that is true; mark any step without a row INFERENCE |
| 4 | L008, L037, L032 | Sources lists cite repo lane files in place of page URLs (Doc1 19 entries, Doc2 6, Doc3 13, Doc4 15). Doc1 [S3] is a scratch file "not in the repo", and "0 of 629 raw ad texts" rests on it. Doc4's list skips S36 and S40, is out of number order, and leaves customer-quote URLs out of the list | Under each lane-file entry, list the URLs it stands for (or copy the lane file's own source list into the Sheet folder and say so); save the 629-text capture into the repo or drop the claim to the 650-row log; renumber Doc4 |
| 5 | L117, L120, L130 | Ad demand: searches returned the top 20–50 of thousands; no paging until no new advertisers appear; no de-dupe pass. Long-list not expanded with find_similar_shops / brief_competitor; earlier-pass names not re-checked; Etsy not searched | Page 3–5 keywords to exhaustion (max 5 pages), de-dupe advertisers, report the count; run find_similar_shops on the 3 direct competitors; one Etsy search |
| 6 | L125, L132, L161 | Creative format (UGC / native / static / animation) and the "visual style" contrast are NOT PROVEN: no ad creative was viewed. The format gap in §2 is judged without it | View the top 10 ads of each direct competitor (the ad-library links are in Doc1 "1.2") and code the format; update §2 gap 1 and §4 item 1 |
| 7 | L122, L123, L126 | Most-duplicated ad: the `min_duplicates` search was not run; two of three substitutes are earlier-pass figures "not re-checked". Per-store TikTok and Google top ads not pulled. WelleCo time in business NOT PROVEN | Run the one search per direct competitor; pull TikTok and Google top ads for the same three; one store-details call for WelleCo |
| 8 | L116 | TikTok Shop: `get_tiktok_product` "metrics" and "history" slices not pulled, so no units or sales history. Amazon read through a data provider, not `formats: ["query"]` | Pull the two slices for the top 5–10 products of the five searches already run |
| 9 | L053 | SPINE corrections: Doc1 reports all 5; Doc4 reports 3 (iron weakened and the audience figure are absent); Doc2 and Doc3 report none, only conflicts | Add the five-line corrections block (or the ones that touch the doc) to Doc2, Doc3 and Doc4 |
| 10 | L014 | Top-of-doc order. Doc2 and Doc3 have no folder-link line. Doc3 puts "How to read this doc" above the takeaways. Doc4 puts "Conflicts with the spine" between the takeaways and the §2B table | Add the link line to Doc2 and Doc3; move the reading notes and the conflicts block below the required top items |
| 11 | L301, L302, L303 | §15 blocks: who pays return shipping and where returns go are absent in most blocks; stated delivery times absent in most; post-purchase upsells inferred from installed apps only for the stores with a store-details call | Re-read the saved policy and shipping texts for the 26 offers; one store-details call per remaining Shopify store |
| 12 | L041, L221, L206 | 29 solutions she names once each (acupuncture, zinc, DHEA, fasting, collagen …) are in the bank but not in Doc2 §10B, and no line says so. Under "Needs", the group "Other — 7." lists nothing | Add one line naming the 29; list the 7 need sentences |
| 13 | L177, L185, L186 | Awareness proxies: Reddit thread and comment counts NOT PROVEN (snippets only); no AI-overview captured; Mayo Clinic, Cleveland Clinic and NHS pages not read (four other expert pages used and named) | Read the three named pages; record one "signs of perimenopause" search. Reddit counts stay blocked |
| 14 | L065, L067, L091 | Amazon trick ran on other sources: Amazon gave 11 unstarred excerpts; the "one star" search is not recorded; Walmart blocked | Record the `site:amazon.com … "one star"` search result, or log the trick as 🔁 with this reason |
| 15 | L076, L077, L078, L079, L080, L081, L095, L096, L062 | Tool steps substituted or not run: see §3. The connector was used for US ads though the page reserves it for EU / UK (result: link titles only for the clinics). The second ad search "for other regions" is not recorded. Etsy not searched | Log each line in the §20 report exactly as in §3; run the Etsy search and the other-regions search |
| 16 | L056, L085, L058, L087, L060, L088 | No file from this pass records research-doc, product-pulse or `agent-reach doctor --json` | Lead to state what ran; if nothing, mark 🔁 with the substitute |
| 17 | L024, L025, L027, L082 | Rule 2 ("run every tool; never silently skip"): silent on jq, formats ["query"], product-pulse and agent-reach in this pass | Covered by lines 15 and 16 |
| 18 | L051 | Doc1 §2 was not revisited after Doc3 §11; §20 has not run; the order the docs were written in is not recorded | Lead's lock line closes the first; ask lead for the rest |
| 19 | L023, L034, L326 | Roll-up rows: every line done / gaps filled | Close lines 1–18 |

**Sub-steps skipped with no reason on file** (each sits inside a partly row above):
1. Etsy search (L081, L096, L130).
2. `get_tiktok_product` slices (L116); the lane stopped "because each response is very large".
3. The ad search run a second time for other regions (L080).
4. Paging ad searches until no new advertisers appear, and the de-dupe (L117).
5. A recorded "signs of [problem]" search and the three named medical pages (L186).
6. The `site:amazon.com "[product]" "one star"` search (L067).

**Blocked rows, in short** (full text in `LEDGER-final.md`):
- **Product not chosen (31):** L002, L101, L102, L104–L110, L112, L115, L133, L142, L166, L171, L174, L184, L231, L241, L245, L258, L267, L307, L308, L310, L319, L322, L333, L334, L336. Each has its problem-level answer and a "what a product must do" line in the doc.
- **Lead's step (31):** L003, L004, L005, L007, L012, L013, L015, L016, L029, L030, L057, L070, L099, L151, L233, L323–L325, L327–L332, L335, L337–L341, L344. The largest: Doc1 §2 is still headed "DRAFT" with no lock line; Top 5 takeaways are placeholders in all four docs; "§20 Verify report" in Doc4 is an empty heading; fact-check files now exist for Doc1 + SPINE and for Doc3 only, and none of their corrections is in the docs; nothing is uploaded.
- **Source blocked (2):** L072 (Reddit pages; ranking by comment count impossible from snippets) and L226 (Amazon 1★ and 5★ reviews need a sign-in).

---

## 3 · Tool status table for the §20 report

Marks: ✅ ran · 🔁 substituted · ➖ not needed (fallback) · ❌ could not or did not run. Taken from the lane files' own tool sections; where no file says, the line reads "unknown — ask lead".

| Skill / tool | Mark | What happened | Where recorded |
|---|---|---|---|
| research-doc | unknown — ask lead | No lane file or doc note records the skill being invoked. Its artefacts exist (page copy, ledger, section texts) | — |
| product-pulse | unknown — ask lead | This pass: 3 X rows reused + one Firecrawl search on x.com (junk). Earlier pass: "run in reduced form (Firecrawl searches on x.com)". No product to pulse | P2C-notes.md "How the sample was built"; ../C-notes.md "(n)" |
| agent-reach | 🔁 | Firecrawl search and scrape + direct fetch + Playwright did its jobs | ../C-notes.md "(n)" (earlier pass) |
| `agent-reach doctor --json` | unknown this pass — ask lead | Earlier pass: ran, "command not found". Not recorded in any P2 lane file | ../C-notes.md "(n)" |
| Firecrawl `firecrawl_search` | ✅ | Lane C 96 credits; B2 3 searches; D2 4 searches; authority lane | P2C-notes.md "(q)"; ../B2-notes.md "(f)"; ../D2-candidates.md §8 |
| Firecrawl `firecrawl_scrape` | ✅ | B2 53 page fetches; SimilarWeb 27 domains; 5 Ad Library pages; 2 Meta policy pages | ../B2-notes.md; P2A2-similarweb.md; ../A3-sophistication.md §8 |
| `formats: ["query"]` | 🔁 | Not recorded. Amazon and Walmart search pages read through Firecrawl data providers (13 calls, 65 credits) | P2E-demand.md §8 |
| playwright-skill (headless) | ✅ | 47 store and clinic pages; 3 page audits; Google Trends 9 charts; Facebook posts and YouTube comments. Ran as a script on the installed Playwright; "npm run setup" not recorded | P2A2-offers.md "Tool log for this file"; P2A2-audit.md "Tool log"; P2E-demand.md §8; P2C-notes.md |
| browser-use | ➖ | Fallback not needed | P2A2-offers.md tool log |
| Amazon trick | 🔁 | Amazon gave 11 unstarred excerpts (14 /dp/ pages); sorting done on brand review feeds, Trustpilot and Target (786 rows) | ../B2-notes.md "Method", "(f)" |
| Forum tactics | ✅ / 🔁 | Ranked by comments: Facebook posts, DC Urban Moms threads, YouTube videos ✅. Reddit 🔁 search snippets, no counts | P2C-notes.md "(p)", "(q)" |
| old.reddit.com sort by comments | ❌ | Reddit pages blocked from here; paid providers forbidden by the brief | P2C-notes.md "(q)" |
| SimilarWeb (through Firecrawl) | ✅ | 21 of 27 domains; 6 failed. Lower confidence (method): Firecrawl's default engine chain may include a stealth engine | P2A2-similarweb.md |
| Audit first | ✅ | Midi home page, Primal Queen perimenopause page, Ferritin Fish advertorial | P2A2-audit.md; Doc1 "Audit first" |
| WH `search_facebook_ads` | ✅ | Sorts: longest running, page active ads, relevance. 616 of the 650 log rows | P2A-competitors.md §6 |
| … with `min_duplicates: 2` | ❌ | Not run. Substitutes named in Doc1 line 616 | Doc1 "1.2" |
| … paged to exhaustion + jq de-dupe | ❌ | Not done; top 20–50 per search | P2A-whitespace.md "How the base was built" |
| WH `get_store_details` | ✅ | 3 stores in lane A, 3 in lane A2 | P2A-competitors.md §6; P2A2-offers.md |
| WH `get_store_top_ads` | 🔁 | Landing-URL pulls sorted by longest running | P2A-competitors.md §6 |
| WH `find_similar_shops` | ❌ | Not re-run this pass (earlier pass: 7 unrelated shops) | P2A-competitors.md §6 |
| WH `brief_competitor` | 🔁 | Landing-URL pulls | P2A-competitors.md §6 |
| WH `search_exploding_topics` | ➖ | Fallback; Trends ran. Earlier-pass rows reused as a second source, labelled worldwide | P2E-demand.md §8 |
| WH `search_tiktok_products` | ✅ | 5 searches, US | P2E-demand.md §8 |
| WH `get_tiktok_product` | ❌ | Slices not pulled | Doc1 "Marketplace demand" |
| WH `search_tiktok_ads` | ✅ | 2 searches (5 and 27 ads) | P2A-competitors.md §6 |
| WH `search_google_ads` | ✅ | 2 searches | P2A-competitors.md §6 |
| jq | unknown — ask lead | Not recorded; the brief allowed "jq or python3 -I" and counts are python tallies | BRIEF.md |
| Facebook Ad Library in a browser | ❌ → 🔁 | Headless view: "No ads match your search criteria"; single ads asked for a login. Replaced by the connector and by WinningHunter with country US | P2A-competitors.md §6 |
| `facebook` connector | ✅ (outside the page's rule) | Used for US; the page says EU / UK only. Returned link titles only: 34 rows | P2A-competitors.md §6 |
| TikTok ads · Google ads | ✅ | See the two WinningHunter lines above; not logged as ad rows | P2A-competitors.md |
| Amazon | 🔁 | Search pages through a data provider (lane A's direct fetch: HTTP 503); /dp/ pages by scrape | P2E-demand.md §8; ../B2-notes.md |
| Etsy | ❌ | "not searched by any lane"; no reason given | Doc1 "1.4" |
| Google Trends | ✅ | 9 charts, 5 years, US, headless browser | P2E-demand.md §8 |
| Google AI-overview | ❌ → 🔁 | Not captured. Four expert pages read (ACOG, NIA, The Menopause Society, womenshealth.gov); Mayo, Cleveland Clinic, NHS not read | Doc1 "The symptom → hidden problem → product bridge" |
| Playwright on video URLs | ✅ YouTube · ❌ TikTok | YouTube 193 rows; TikTok and Instagram comments behind a login, not attempted | P2C-notes.md "(q)" |
| Notion connector | ✅ | Funnel Selection Board and Offer Build reference opened | notion-refs.md |
| Google Drive | not yet | Lead's delivery | — |

Extra tools used that the page does not name: WinningHunter `search_landers` (2 calls) and `count_tiktok_entities` (2); PubMed eutils and PMC API (science lanes); curl for product feeds and policies; yt-dlp (refused by YouTube, not pushed).

---

## 4 · Source types mined

**Customer data bank — `DATABANK.csv`, 1,353 rows** (786 review rows, 567 discussion rows; 1,217 VERBATIM, 136 SNIPPET; 0 duplicate url + quote pairs).

| Playbook source type | Rows | Mined? |
|---|---|---|
| Reddit | 117 | Search snippets only (SNIPPET). Pages blocked; no dates, authors or comment counts |
| Amazon 1–2★ and 4–5★ | 11 | Not as asked: 11 excerpts with no star rating. Full reviews need a sign-in |
| Forums | 68 | Yes: DC Urban Moms 65 (US), Mumsnet 2, Mayo Clinic Connect 1 |
| Trustpilot | 81 | Yes (79 review rows + 2 snippets) |
| Facebook groups | 166 | Yes: public posts plus the 2–3 comments a logged-out visitor sees; two groups give 156 rows |
| YouTube comments | 193 | Yes |
| TikTok comments | 0 | No. Login wall; not attempted past it |
| X | 3 | Barely: 3 snippets reused from the earlier pass |
| Brand-site and retailer reviews (not on the page's list) | 696 | Yes: 12 sites incl. Target 29. 694 flagged brand-hosted, 148 incentivised |
| Other | 18 | Substack comments 17, Goodreads 1 |

- **Star ratings across the bank:** 5★ 681 · 4★ 68 · 3★ 14 · 2★ 5 · 1★ 8 · none 577. Low-star voice is thin: 13 rows at 1–2★, 27 at 1–3★.
- **Country:** 348 rows tagged US (283 reviews, 65 forum rows); 936 rows give no country. US share NOT PROVEN.
- **Not mined, with the reason on file:** Instagram comments (login) · App Store reviews (HTTP 403) · Quora, Menopause Matters, What to Expect, The Bump (403 or bot check) · iHerb (captcha) · Walmart reviews (redirect to a block page) · Amazon book reviews.

**Ad log — `P2A-ad-log.csv`, 650 rows, 124 advertisers, 129 store domains.** Every row is a Meta ad (Facebook Ad Library link).

| Source | Rows | Note |
|---|---|---|
| WinningHunter Meta ad search, this pass | 407 | Symptom-word searches and landing-URL pulls |
| WinningHunter Meta ad search, earlier pass (reused) | 209 | 137 of them from searches worded "NAD+ …" or "NMN perimenopause" |
| Meta Ad Library connector | 34 | Link titles only (three clinics) |
| TikTok ads | 0 | Searched (5 and 27 results), not logged |
| Google ads | 0 | 2 searches, not logged |

- **TikTok Shop:** 5 product searches (US), used for demand and the price ladder; no product-level history.
- **Competitor pages:** 47 pages walked to checkout (39 offer blocks); 19 landing pages fetched (18 returned); 3 pages audited; 14 landing pages read by the sophistication lane; SimilarWeb pages for 21 domains.
- **Amazon and Walmart search pages:** read through Firecrawl data providers by the demand lane. See §7, item 1.
- **Etsy:** not mined.

---

## 5 · Cross-doc inconsistencies

Numbers or claims that differ between docs, or inside one doc. "Same data, different base" items are marked so.

| # | What | Version A | Version B |
|---|---|---|---|
| 1 | Audience size | Doc1 "Corrections on record" #5 and SPINE: 1.2–3.2M "replaced by about 1.9–4.3 million" | Doc1 §0 "Mass desire test" Scope row, its So What, and §2 "The Purple Ocean Gate": "about 2–4 million (range 1.2–4.3 million)". The replaced lower bound is back in the range. Doc2–Doc4 give no figure |
| 2 | Basis of "0 ads use the pile-up" | Doc1 "Conflicts" #2 and §2: keyword check of **629 full ad texts** (scratch file, not in repo) | Doc3 "Conflicts" #1 and "Logged gaps" 7: only **first lines and coded causes** of the 650-row log; body text "not checked". Doc4 "Conflicts" #1: 0 of 650 first lines plus the hook, mechanism and pain fields |
| 3 | Several causes inside one ad | Doc3 and Doc4: common, 150 of 650 ads / 35 advertisers | Doc1: figure absent; says "0 ads use the several-causes explanation" |
| 4 | Ads that blame hormones | Doc1 §8 (lines 1148, 1186): "hormones" in 99 ads / 36 advertisers (209-ad sample) | Doc1 "What the map says" and §2, Doc3 §13, Doc4 §4 and §4B: 115 ads / 45 advertisers (274-ad base). Two bases, not labelled side by side |
| 5 | Money-back promise on the page | Doc3 §11 row and Doc4 §4 item 4: "12 of 13" seller pages (lane A) | Doc4 §4 item 4, §15 "The three lines": "19 of 26" (lane A2). Both in one Doc4 paragraph |
| 6 | Runner-up, iron | SPINE: "2 ads / 1 advertiser" | Doc1: heavy-period scene 4 ads / 2 advertisers; iron opening 43 / 3; iron anywhere 64 / 11. Doc3, Doc4: Ferritin Fish 8 ads; 64 / 11. The docs agree with each other and flag the conflict with the spine |
| 7 | Midi traffic | Doc1: 1,387,504 visits (Apr 2026, WinningHunter) | Doc1 and Doc4: 3.1M (Nov 2026, SimilarWeb, lower confidence). Doc1 shows both; Doc4 only the second |
| 8 | Burned-buyer share | Doc1 §8 and SPINE's source: earlier bank 30 of 432 reviews (6.9%), 5 of 208 forum rows (2.4%) | Doc1 §8, Doc2, Doc3: current bank 42 rows = 17 of 567 (3.0%) and 25 of 786 (3.2%). Doc1 shows both and says which is current |
| 9 | Awareness split | Doc1 §5 and Doc2 §10: discussion rows, problem 290 (51.1%) · solution 253 (44.6%) · product 24 (4.2%) | Doc2 "Top 10 of each tag" (all 1,353 rows): product 696 · problem 290 · solution 253 · most-aware 114. Doc4 Funnel Map: 196 stated-or-implied rows, 56% · 41% · 3%. Same data, three bases |
| 10 | Who she trusts | Doc2 "Mindset": distrust 35 rows, trust 27 (lane hand count) | Doc3 §12: distrusted 32, trusted 33 (tag counts). Doc3 shows both |
| 11 | "Dismissed" and "normal tests" | Doc1: 51 and 47 (discussion rows) | Doc3: 55 (51 / 4) and 50 (47 / 3) (all rows). Same data, different base |
| 12 | Target-buyer rows | Doc2 "Who is speaking": 319 rows (105 discussion + 214 review), perimenopause stated + a tiredness tag | Doc2 "Four limits": 126 discussion rows stated or implied; Doc1 §5 and Doc4: 196 stated-or-implied discussion rows. Three definitions |
| 13 | Advertisers in the 209-ad sample | Doc1 §8, Doc3 Sources, A3: 59 advertisers | `P2A-ad-log.csv`: the 209 reused rows carry 62 advertiser names (re-tagged) |
| 14 | Run lengths | SPNutrition oldest ad 287 days (long-list) | 294 days (ad log). Primal Queen 392 vs 394. Doc1 flags both |
| 15 | Brand-hosted reviews | ../B2-notes.md: 694 of 786 | Doc2 "Rows per source type": 696 brand-site review rows (source type, not the brand-hosted flag) |
| 16 | Corrections reported | Doc1: all 5 SPINE corrections | Doc4: 3 of 5. Doc2, Doc3: none listed |
| 17 | Section status | Doc4 §4, §4B: "LOCKED after §11" | Doc1 §2: still "DRAFT" |
| 18 | Raw ad texts behind the pile-up check | Doc1 "Conflicts" #2 and Sources [S3]: 629 ad texts | FC1-market.md: "the 616 raw ad texts lane A saved" |

FC1-market.md reaches items 1 and 2 on its own (its rows 2, 5, 46–47) and corrects several figures that this audit only checked for agreement between docs: "at least 7 advertisers" (FC1: about 4), "0 of 150 clinic titles" (2 of 150), "51% problem-aware", "Level 4, late". Agreement between docs is not proof the figure is right.

Consistent across docs (checked): 274 ads / 80 advertisers · identity leads 13 of 209 · upgraded mechanism 72 of 209 · work scene 94 ads / 28 advertisers · "it isn't just hormones" at least 7 advertisers · tiredness opens 20 of 200 and 0 of 150 clinic titles · two-week figure 120 of 201 (60%), flagged review-only everywhere · Level 4, late · 47 pages walked · 1,353 rows (567 + 786).

---

## 6 · Form problems per doc

**All four docs — pass:** Sources list present and numbered; every tag in the text resolves to an entry and no entry is unused; solidity labels used; "So What → do this" closes every content section (Doc1 9 of 9, Doc2 8 of 8, Doc3 10 of 10, Doc4 5 of 5); no table wider than 4 columns (Doc1 18 tables, Doc2 8, Doc3 13, Doc4 7); "Top 5 takeaways" heading in place with a placeholder.

**Doc 1**
- Sources: 98 entries, 19 are lane files or tool outputs without a URL ([S1], [S2], [S3], [S5], [S6], [S8]–[S14], [S18], [S35], [S41], [S62]–[S64], [S76]). [S3] is a scratch file outside the repo.
- §2 heading still says "DRAFT"; no lock line (lead's).
- Product-dependent lines: 9 "BLOCKED: product not chosen (owner's instruction)" lines, each with a problem-level answer; handled as SPINE says.
- Corrections: all 5 reported ("Corrections on record"). Conflicts with the spine: 7 listed.
- Lists under 5 items: KPI lookup table (4 rows) and Mass desire test (3 rows) are fixed by the playbook; three gaps, three direct and three indirect competitors are the playbook's numbers; Audit first covers 3 pages and names a fourth as not audited.
- Does not say that 137 of the 209 strictly classified ads came from NAD- or NMN-worded searches.

**Doc 2**
- No folder-link line at the top.
- Sources: 420 entries, 6 lane files ([S2], [S4], [S7], [S15], [S263], [S370]).
- No corrections block; "Conflicts with the spine" has 5 items.
- Product-dependent lines: 5 BLOCKED lines, each followed by what a product must do; one (line 481) lacks the words "(owner's instruction)".
- Lists under 5 items: Needs has 4 tags; the doc explains and adds 33 need sentences, but "Other — 7." is empty.
- §10B ranks reuse a number where rows tie (two items numbered 3, 9, 11, 13, 15). Readable, but the numbering jumps.
- 29 single-mention solutions unlisted (see §2, line 12).

**Doc 3**
- No folder-link line; "How to read this doc" sits above the takeaways.
- Sources: 105 entries, 13 lane files ([S1]–[S7], [S10], [S16], [S30], [S39], [S42], [S72]); 87 entries carry a URL but read "(via lane file)", so the writer did not open the page.
- No corrections block; "Conflicts with the spine" has 5 items.
- Product-dependent lines: 30 BLOCKED marks (23 in the full wording); §17 gives 9 features a fix needs; handled as SPINE says.
- Lists under 5 items: three mechanism pairs (the playbook's minimum, out of 7 candidates, all kept); Type 1 history has 4 candidates and a fifth "none found" with searches.
- §11 table has a number column beside the two the page asks for.

**Doc 4**
- Sources: 78 entries numbered to S80; **S36 and S40 do not exist** and the list is not in number order; 15 entries are lane files; [S80] is this project's own Doc 3; customer-quote URLs are inline, with a "Customer rows quoted" line in place of list entries.
- "Conflicts with the spine" sits between the takeaways and the §2B table.
- Corrections: 3 of SPINE's 5.
- Product-dependent lines: 49 BLOCKED marks, 15 in the full wording and only 4 with "(owner's instruction)"; the rest are short forms ("BLOCKED: any product line"). Meaning is clear; wording is not uniform.
- §2B: rules for a device, a test or a digital programme are NOT PROVEN; state auto-renewal laws not researched. The table fits a supplement only.
- Lists under 5 items: Uncopyable Test table (4 rows); Funnel Board options (3, all the Board has).
- "§20 Verify report" is an empty heading after Sources (lead's). The summary table leaves out 10 sellers whose cart or price could not be read, and says so.

---

## 7 · Method points for the lead to rule on

1. **Amazon and Walmart through a paid data provider.** Lane B2 declined a paid Walmart provider as "going around the refusal". Lane E read Amazon and Walmart search pages through Firecrawl data providers after direct fetches failed (Amazon HTTP 503 to lane A; Walmart redirected lane B2 to a block page). The brief says "No … paid scrapers to get round a refusal." These reads feed Doc1 "Marketplace demand" and Doc4 "Price ladder". The docs name the route. Keep, label, or drop: lead's call.
2. **SimilarWeb through Firecrawl's default engines** (may include a stealth engine). Already carried as "lower confidence (method)".
3. **One stray click:** the walk script pressed "Subscribe" on the Midi home page with an empty email field. Nothing was sent.
4. **Reused earlier-pass material:** 209 ad rows, the X rows, the rules files and some WinningHunter figures come from the product-led pass. Each is labelled as reused, but §8's level depends on it (§2, line 1).

---

## 8 · Standards spot-check (each against at least 6 sections)

Sections sampled: Doc1 §0B, Doc1 "1.2", Doc1 §8, Doc2 "Pains", Doc2 §10B, Doc2 §18, Doc3 §11, Doc3 §13 Step 2, Doc4 §4B, Doc4 §15.

| Standard | Result | Exceptions |
|---|---|---|
| Sourced: quote + URL, tag, solidity label (L032, L036, L037) | 10 of 10 sections carry tags and labels | Tags often resolve to a lane file, not a URL; Doc1 [S3] not in repo |
| Count it; discussion and review rows side by side (L038–L040) | 9 of 9 customer or ad sections show counts with bases | Doc1 §8 covers 209 of 650 ads |
| Full lists, exhaustive then ranked (L041, L042, L046) | Pains 40, objections 26, desires 15, solutions 38, triggers 9 groups, offers 39 blocks | 29 single-mention solutions; "Other — 7"; §15 is a sample |
| Real number + why when short (L043) | Present in Doc2 "Four limits", §10B, Doc3 §12, §18B | — |
| Snippets flagged (L044) | SNIPPET on every Reddit and Amazon row | — |
| Ends in a decision (L045) | 32 of 32 sections | — |
| Decisive pick + runner-up (L047) | Doc1 §2, Doc3 Step 6, Doc4 Funnel Map | Doc1 §2 not locked |
| "She" follows the data (L052) | Doc2 "Who is speaking"; Doc3 reading notes | Gender NOT PROVEN for 259 discussion rows, stated |
| Corrections reported (L053) | Doc1 full | Doc2, Doc3 none; Doc4 3 of 5 |
| Research and write only (L054) | Tool logs: no order, payment, sign-up or ad account | One stray click (§7, item 3) |

---

## 9 · The ten gaps that matter most

1. **Doc1 §2 is not locked.** Heading still "DRAFT"; the lead's lock line and "what changed" are absent, while Doc4 already reads "LOCKED".
2. **Verification is half done and not applied.** Fact-checks exist for Doc1 + SPINE (20 of 62 claims corrected) and Doc3, none for Doc2 or Doc4; no correction is in the docs; Top 5 takeaways are placeholders; "§20 Verify report" is empty; nothing is uploaded.
3. **§8's level rests on 209 of 650 ads**, 137 of them found by NAD- or NMN-worded searches from the earlier pass; Haima and SPNutrition are not in the count.
4. **§15 is a sample:** about 114 long-list sellers have no offer block, including SPNutrition, an indirect competitor.
5. **Desire ladders are 1–2 steps deep**, not 3–5.
6. **Sources lists point to lane files and one scratch file** in place of URLs; Doc4's numbering has holes.
7. **"0 ads use the pile-up" is stated on three different bases** across Doc1, Doc3 and Doc4, and the audience figure in Doc1 contradicts its own correction.
8. **Creative formats were never looked at**, so the format gap (§2) and the visual contrast (§4) are unproven.
9. **Tool steps skipped or unrecorded:** Etsy, `get_tiktok_product`, `min_duplicates`, paging and de-dupe, `find_similar_shops`, the other-regions ad search; research-doc, product-pulse and agent-reach have no record in this pass.
10. **Thin or absent source types:** no TikTok comments, no starred Amazon reviews (11 excerpts), 27 low-star reviews in 786, Reddit as snippets only, US share not proven; Amazon and Walmart shelf data came through a paid provider the lead must rule on.

Everything that depends on the product (31 rows: Pre-0 numbers, the solution half of the mechanism, §17, the offer, three Funnel Map stages, the §2B category match) is blocked by the owner's instruction and is handled in the docs as SPINE.md says.
