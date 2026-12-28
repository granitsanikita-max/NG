# AUDIT · completeness check, Docs 1 to 4
Read 28 Dec 2026. Every row was judged from the docs, not from the writers' ledgers. FC and G-gaps files were not used. Line numbers are from the drafts before any fix.

## Counts
| Status | Rows |
|---|---|
| done | 271 |
| partly | 51 |
| missing | 2 |
| blocked | 26 (20 lead steps, 6 outside causes) |
| **total** | **350** |

**Blocked by outside causes**
- L101, L334: AliExpress showed a captcha. The owner must send checkout screenshots: price, shipping, duty, delivery date, cm chart, fabric, dial maker.
- L073, L074, L093, L124: SimilarWeb returned an empty page. Visits came from WinningHunter; age and sex have no substitute.

**Lead steps:** L003, L005, L007, L012, L013, L016, L029, L053, L070, L099, L323, L324, L325, L327, L329, L331, L339, L340, L341, L344. Docs 2 and 3 also have no Drive-link line at the top; Docs 1 and 4 do.

## A · Partly and missing rows, most important first
Fixer: take the rows for your doc.

**1. L030, L166, L174, L233, L337 · Doc1 + Doc4 · partly**
- Wrong: The "lock" was written in Doc3 §11 but never carried out. Doc1 §2 heading still says "DRAFT, locked after §11". Doc4 §4B says "Output: the one line (DRAFT)" and "Locks when: after §11".
- Fix: Doc1 §2: drop DRAFT, add "Locked 28 Dec 2026" and a "What changed after §11" list: market unchanged; gap moved from "a dial" to "a dial that visibly lets go"; "change it as the day changes" is taken by Reecov and Vuoravo. Doc4 §4 and §4B: same, plus cut any hint of staying up. Lock the words only; keep "NOT PROVEN until the dial is seen working".

**2. L293, L296, L302, L303, L306 · Doc4 · partly**
- Wrong: Offers were not captured for Copper Fit, Brace Direct, McDavid, TryCompresFit, NEENCA, Shop-Orthopedics, Griqos, Jumplete, GoldBJJ, Alnura, Relaxrich and other small stores (Doc4 line 469 says so). "Where returns go" is mostly absent, and delivery is "not captured" for about 10 sellers. Part C sellers have no full block.
- Fix: Use G-gaps.md if it holds them. One block per seller with every line item (price, tiers, gifts, upsells, guarantee, returns, delivery, discount, weak spot) and its URL; add each to the summary table. For any that refuse, write "cart not walked: why". Add "returns go to: ..." or "address not stated on the policy page" in every block.

**3. L301 · Doc4 · partly**
- Wrong: Upsell apps are named for only a few stores. No lane pulled store records for most of the 29.
- Fix: Run get_store_details for the Shopify sellers in Parts A and B, list the upsell app per store, and tag it INFERENCE. No record: write "no app data".

**4. L072, L092, L071 · Doc2 · partly**
- Wrong: No list of high-reply thread titles to use as hooks. No forum list was sorted by replies: threads were found by keyword search.
- Fix: Add "Thread titles as hooks" to §14 with title, posts read and URL: "Darn knees" 79, "How old is too old to hunt?" 71, "Hunting after knee replacement" 65, "High Country Hunt Knee Rehab" 56, then the rest from C-notes.md. State that old.reddit was not opened because this run was limited to search snippets for Reddit.

**5. L206 · Doc2 · partly**
- Wrong: Two entries rest on bad quotes. Line 551: "I'm not looking for so" (C-0001) is cut mid-word. Line 449: "makes a measurable difference" (C-0009) reverses the poster, who wrote "I haven't found anything that works for me and makes a measurable difference".
- Fix: Line 551: use "I'm not looking for some giant robotic looking s.o.b." Line 449: use the full clause. Remove the stray backslashes in C-0090 and C-0091 (lines 648, 744).

**6. L212, L349 · Doc2 · partly**
- Wrong: The page asks for 3 to 5 whys per desire. All ladders have two; "Stay independent" and "Not need a sleeve" have one.
- Fix: Add a third rung from the bank, or tagged INFERENCE. Where there is none, write "stopped at 2: the next why repeats" or "no row goes deeper" in that ladder.

**7. L224, L227 · Doc2 · partly**
- Wrong: No horror story for friends' cures, chiropractor or "all the usual"; the last two have no dislike quote either. Three quotes are not horror stories: bandage "that didn't help much" (C-0494), PT "I'm not doing the knee exercises" (C-0412), and pushing through's "dislike" (C-0092).
- Fix: Search the bank again for these. If none, keep NOT PROVEN and relabel the three weak quotes "mild complaint". Fold the three one-row items into one line so the ranked list holds only alternatives with evidence.

**8. L058, L087 · Doc2 · missing**
- Wrong: product-pulse was not run for §2C, §10 or §14, and no substitute is named. X has 0 rows in the bank.
- Fix: Try product-pulse once, or a Firecrawl search of x.com and Reddit for "dial knee sleeve", "Tredvik", "PeakFlex". Log ✅, 🔁 with the substitute, or ❌ with the reason in §2C and §20.

**9. L147 · Doc2 · partly**
- Wrong: TikTok comments 0, X 0, YouTube 24 comments from 4 videos. The bank still passes on size (1,628 rows, 8 source types).
- Fix: Try TikTok comments once in a headless browser. YouTube already asked for a sign-in, so do not retry. State both beside the source count.

**10. L034, L036 · All · partly**
- Wrong: Some claims carry no source, and some quotes are misused. See list D.
- Fix: Add the source, or tag INFERENCE or NOT PROVEN, or delete.

**11. L008, L037 · All · partly**
- Wrong: Several Sources entries are local files, tool names or home pages. Doc1 and Doc4 give one blanket date. See list E.
- Fix: Swap each for the primary URL + platform + read date. Computed counts: "our tally of <file>, how counted, date". Close skipped numbers S67, S68, S78 in Doc4.

**12. L137 · Doc1 · partly**
- Wrong: The mechanism gap is out of date. §2 says it is "partly open" with only Vuoravo and Reecov against it, and that no ad line touches the size chart. Doc4 lines 13-14 show at least 11 of 19 dial sellers on "one squeeze", plus Vuoravo and Dialed on sizing.
- Fix: Rewrite gap 2 as "mostly taken: at least 11 of 19 dial sellers" with the ads named. Keep only what is still open: no page read uses our exact size-chart line.

**13. L086, L130 · Doc1 · partly**
- Wrong: OneCompress has more traffic (893,368 visits) than the audited Tredvik page (597,789). The page says audit the busiest one. Doc1 admits this was not done.
- Fix: Add a short OneCompress page audit under "Re-check after §1": URL, what is weak, what it does well.

**14. L126 · Doc1 · partly**
- Wrong: PeakFlex has 8 ad rows, not 10. No TikTok or Google ad rows for any of the three. get_store_top_ads was never called.
- Fix: Run it for Tredvik, PeakFlex and Reecov on meta, tiktok and google. Add rows, or write "only 8 different ads exist in 121" and "0 rows returned".

**15. L123 · Doc1 · partly**
- Wrong: The min_duplicates: 2 search ran for Tredvik and PeakFlex only. Reecov's "2 copies" comes from a column in the log.
- Fix: Run it for reecov.com, or say how the figure was read.

**16. L076 · Doc1 · partly**
- Wrong: get_store_top_ads never ran. The other WinningHunter tools did.
- Fix: Same run as L126; list it in "Tools used".

**17. L077, L078, L080, L095 · Doc1 · partly**
- Wrong: The Facebook Ad Library was replaced by WinningHunter. No knee search in this run covered a country other than the US, so the "one other region" proof is absent.
- Fix: Run one keyword search for the US and one for UK or AU, log both counts, and mark Ad Library 🔁. prior/countries.md can support it if cited with its date.

**18. L117 · Doc1 · partly**
- Wrong: Five core words were capped at 5 pages each and there is no Ad Library half.
- Fix: State the cap beside "144 stores" and call it a minimum. No re-run needed.

**19. L115 · Doc1 · partly**
- Wrong: Dial-word Trends page never loaded. Deer, elk and turkey peaks come from an earlier run.
- Fix: Retry both comparisons once. If blocked, tag the peaks "earlier run, not re-checked" wherever used (Doc4 lines 17 and 733 too).

**20. L116 · Doc1 · partly**
- Wrong: TikTok Shop units have no source URL, and the metrics and history views were not opened.
- Fix: Call get_tiktok_product (metrics, history) for the top 3 dial items, or say the figures come from search results only. Add product links.

**21. L120 · Doc1 · partly**
- Wrong: The long tail has no region or active-ad count. "Ads on its page" is a page total, not knee ads.
- Fix: Add a line saying so above the Appendix, and a region column ("US ads read; other regions not checked").

**22. L024, L025, L026, L027, L082, L090 · Doc1 · partly**
- Wrong: "Tools used" omits product-pulse, get_store_top_ads, find_similar_shops, brief_competitor, exploding topics, Notion and patent search.
- Fix: Paste the tool table from section B below into §20. Name a substitute or reason for each.

**23. L307 · Doc4 · partly**
- Wrong: The AliExpress rung is an old, unverified price (A$9.40, A$12.59), which may be a first-order teaser. The Amazon "single" range $24.59-37.99 omits singles at $39.99 and $72.19 that Doc1 lists.
- Fix: Label the bottom rung NOT PROVEN. Change Amazon to "$24.59-39.99 typical, one at $72.19" in both docs.

**24. L177 · Doc1 · partly**
- Wrong: No "[problem] + Reddit" volume search. Only hunter forum threads were counted.
- Fix: Add one search, "knee pain hunting reddit", with the number of threads on page 1, tagged SNIPPET.

**25. L157 · Doc2 · partly**
- Wrong: "Where they gather" has no source for racket players, bigger bodies and golfers.
- Fix: Add the subreddit or group URL, or tag INFERENCE.

**26. L235 · Doc3 · partly**
- Wrong: Kenetrek reach is "not measured". The PT entry reuses C-0005 and names no therapist a hunter trusts.
- Fix: Give a follower count with URL, or "not found". Use a second PT quote from the bank, or say there is only one.

**27. L317 · Doc3 · partly**
- Wrong: History was searched, but no "where knee pain doesn't exist" search is on record.
- Fix: Run it once and log the result under "Searches run".

**28. L014 · All · partly**
- Wrong: "Conflicts with the spine" sits between the takeaways and the opening block (Doc2 summary, Doc4 SAY table).
- Fix: Move it below that block, or into §20 as corrections.

**29. L328 · All · partly**
- Wrong: Cannot be ticked while the rows above are open.
- Fix: Tick after fixes.

## B · Every tool the page names
Evidence is the call record of research lanes A to E plus their notes. Fact-check and gap-fill agents still running are not counted.

| Tool | Result | Evidence |
|---|---|---|
| research-doc | ✅ ran | The page was split into sec/ and step1-ledger.md and worked by section |
| Audit first | ✅ ran | A-audit-page.md, Tredvik on a phone view. OneCompress not audited |
| product-pulse | ❌ not run | B-notes.md, C-notes.md and Doc2 say so. No substitute named |
| agent-reach (`doctor --json`) | 🔁 Firecrawl, web search, curl | Lanes C and D tried it; CLI not installed |
| Firecrawl search / scrape | ✅ ran | All lanes. `formats: ["query"]` use not confirmed |
| playwright-skill | 🔁 direct Playwright script | Lane A wrote its own headless script (walk.js) for stores. Not used for TikTok or YouTube comments |
| browser-use | ✅ ran | Lane E, Google Trends |
| Amazon trick | ✅ ran | B-notes.md: 50 listings, 433 rows in the bank. Full review lists need a login |
| Forum tactics | 🔁 keyword search | No reply-sorted lists; old.reddit not opened (Reddit limited to snippets) |
| SimilarWeb | ❌ failed | Empty reply, E-audience.md. Visits from WinningHunter instead |
| search_facebook_ads | ✅ ran | 101 calls lane A, 27 lane E. All US or no country set |
| get_store_details | ✅ ran, few stores | Lanes called it for tredvik.com and dialedknee.com only. Other store figures came from search_shops |
| search_shops | ✅ ran | 11 calls, lane A |
| get_store_top_ads | ❌ not run | No call in any lane |
| min_duplicates: 2 | ✅ ran for 2 of 3 | tredvik.com and trypeakflex.com; not reecov.com |
| find_similar_shops | ✅ ran, weak | 2 calls, only copycats returned |
| brief_competitor | ✅ ran | tredvik.com only |
| Facebook Ad Library (browser) | 🔁 WinningHunter | Doc1 "Tools used" |
| facebook connector | ➖ not needed | EU/UK only |
| search_tiktok_ads | ✅ ran, 0 rows | "knee sleeve" and "knee brace", US |
| search_tiktok_products | ✅ ran | E-demand.md §3 |
| get_tiktok_product (metrics, history) | ❌ not run | No call in any lane |
| search_google_ads | ✅ ran | Tredvik, PeakFlex, OneCompress, Reecov |
| Amazon / Etsy pages | ✅ ran | Three Amazon searches hit a bot check |
| Google Trends | ✅ partly | Three knee words loaded; dial words and elk hunting did not |
| search_exploding_topics | ✅ ran as backup | 2 calls, not country-filtered |
| Store `.js` feeds | ✅ ran | A-offers.md |
| jq | ✅ ran | Lanes A, C, D, E |
| "signs of [problem]" search | ➖ not needed | Only for low-awareness markets |
| Notion connector | ✅ ran 27 Dec | notion-refs.md: both pages opened, one day before this run |
| Google Drive / Sheet | pending | Lead step |

## C · Contradictions
| # | Topic | Numbers and where | Settle it |
|---|---|---|---|
| 1 | Who sells "one squeeze" | Doc1 §2 line 484: Vuoravo and Reecov. Doc3 line 10: same two. Doc4 line 13: **at least 11 of 19** | Use Doc4's |
| 2 | Size-chart line | Doc1 §2: no ad line touches it. Doc3 line 10 and Doc4 line 14: Vuoravo and six Dialed rows do | "Partly taken" everywhere |
| 3 | Doctors as authority | Doc3 §12: **43** rows (18 talk, 25 reviews). Doc4 §4B: **27** rows (9 talk, 18 reviews) | Bank tally: 43 = every doctor and surgeon tag; 27 = the plain "doctor" tag alone. Use 43 in both |
| 4 | Doctors, hunters only | Doc3: **9**. Doc2 §2C: tags add to **8** | Both right: 9 of all 214 hunter rows, 8 of 203 talk rows. State the base |
| 5 | Hunters carrying weight | Doc1 line 11: **15**. Doc2 line 201: **16** | 15 of 203 talk, 16 of 214 all. State the base |
| 6 | Affirma bigger-leg ads | Doc1 line 12: **11**. Doc2 lines 14, 169: **12**. SPINE: none seen | 12 ads in the log, 11 naming bigger legs in the opening |
| 7 | Size of the ad log | Doc1, Doc4: **1,201**. Doc2, Doc3: **1,347** | 1,347 logged, 1,201 worn on the knee. One line in each doc |
| 8 | Worn or kept returns | Doc1 line 437: SnuglyFlex, Relevo, Chipaki. Doc4 line 15 adds **Luvarelle (90 days, keep it)** and **Holdwell** | Add both to Doc1 |
| 9 | Chipaki "live" proof | Doc3 Pair 4 cites ad 1616971149352613, seen **29 Oct only**. The live ads are "Made for the way down", 26-28 Dec, e.g. 3476990319170494 | Swap the ad |
| 10 | Wrong beliefs | Doc3 line 96: **1** found. Doc2 §10: **17** tagged by hand | Point Doc3 to Doc2 |
| 11 | Eastmans thread | Doc2 [S139]: SNIPPET (C-0464). Doc3 [S30]: VERBATIM, no row number | Different posts, one URL. Confirm Doc3's wording or tag it SNIPPET |
| 12 | One dial sleeve on Amazon | "$24.59-37.99" in Doc1 line 433 and Doc4 line 519. Doc1's own table has $39.99 and $72.19 | Widen the range |
| 13 | Rival store reviews as proof | SPINE says Tredvik, PeakFlex and Kinlevo store reviews are not evidence. Doc2 uses B-0173, B-0180, B-0181, B-0183; Doc3 uses B-0185, B-0186 | Keep only as complaints or questions, labelled. Replace B-0173, which is praise |

Checked and not a conflict: dial "won't release" 17 (whole bank) and 13 of 176 (Amazon set); awareness base 178 of 203.

## D · Claims with no source, or a misused quote
**Doc1**
- Audit first, items 3-14: most lines have no tag (copied praise, "Clinical Research", number mismatches, popup, 307 images, 9.5 seconds). Add the page URL.
- §1 rival blocks: offer, funnel and weak-spot lines have no tag.
- §2 bake-off: women 50+ 65.0M, veterans 12.7M, golfers, trades, pickleball and others lead only to S16 or E-audience.md. The links are in E-audience.md.
- "28% of 89 fitted patients" and "over 7M with advanced knee arthritis" (lines 502, 522).
- "Tractor Supply stocks sleeves" (line 529). $32 plus-size item, 3,113 units (line 521).
- §5: "38 of the top 100" on Rokslide has no link.

**Doc2**
- §3A gathering places for racket players and golfers. Bigger bodies is partly tagged INFERENCE.
- Broken or reversed quotes at lines 449, 551, 648, 744.

**Doc3**
- Doubled labels ("VERBATIM VERBATIM") at lines 109, 138, 316, 459-461, 596-621. One label each.

**Doc4**
- Deer, elk and turkey peaks (lines 17, 733) cite [S79], a Trends link for knee words only.

## E · Sources entries that are not a real URL with a read date
| Doc | Entries | Problem |
|---|---|---|
| Doc1 | 1 | Template link, no ad ID |
| Doc1 | 2 | Tool home page |
| Doc1 | 8, 10, 26 | No URL |
| Doc1 | 16, 20, 21, 29 | Rest on E-audience.md, DATABANK.csv, B-notes.md or A-offers.md; 16 is a folder, 21 is a home page in part |
| Doc2 | S1, S2, S3, S4, S6, S129, S130, S171 | Local files. S129 and S130 are not cited in the body: delete |
| Doc3 | S1, S5, S38, S47, S61, S83, S93, S94, S105, S121 | Local files |
| Doc3 | S39, S40 | AliExpress links whose pages were refused or not opened; the "read" date is wrong |
| Doc4 | S58 | Tool home page |
| Doc4 | S59, S61, S62, S63 | Local files. S60 adds a template ad link |
| Doc4 | S53 | HeartGiftFors is a home page only |
| Doc4 | S76 | Not opened, as it says |
| Doc4 | S79 | Wrong search words for the claim |
| Doc4 | S67, S68, S78 | Skipped numbers |

Doc1 and Doc4 have one blanket date instead of a date per entry. Doc4 S64 and S65 were opened on 27 Dec.

## F · Trust or honesty used as the pitch (banned)
No doc leads with it, and Docs 3 and 4 repeat the ban. These passages still lean on it:

| Where | Passage | Fix |
|---|---|---|
| Doc4 §4B What we stand FOR, line 117 | "The truth the category will not say, even when it costs a sale: this sleeve will not fix your knee" | **Worst one.** Stand for "you decide when you're done" only. Move the limit to the FAQ |
| Doc4 §4B Uncopyable Test, line 139 | "What would clash with some rivals: 'This won't fix your knee.'" | Delete as a moat; use "only hunters, ever" |
| Doc4 SAY table, line 28 | "It won't fix a bad knee. Bring your poles." | Allow on the FAQ, not in ads |
| Doc4 §4B manifesto, line 156 | "It won't fix a bad knee. It won't carry the elk..." | Cut to one dry line or drop |
| Doc4 §4 Offer shape | "No made-up 'was' price" as contrast | Say "one plain price" |
| Doc4 Funnel Map, line 638 | "Proof 3, the limit" | Not a proof. Move to FAQ |
| Doc4 offer page, item 6 | "What it won't do" as its own block | Fold into FAQ |
| Doc3 §12, line 256 | "Trust gap to avoid... things a buyer can look up" | Reword as "show the patent page" |
| Doc3 §13B, line 456 | "The honest frame is..." | Say "The frame is..." |

Plain limits needed for legal safety can stay as product facts.
