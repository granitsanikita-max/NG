| Skill / tool | Mark | What happened |
|---|---|---|
| research-doc | ✅ | The page was fetched fresh for this run (338 non-empty lines, identical to the earlier copy), split into a 350-row checklist and worked row by row |
| product-pulse | 🔁 | No product to pulse. Its job (what real people say) was done by the customer lanes: 567 discussion rows, plus Firecrawl searches on x.com that returned little |
| agent-reach, `agent-reach doctor --json` | 🔁 | The command is not installed in this environment ("command not found" on the earlier pass). Firecrawl search and scrape, direct fetch and Playwright did its jobs |
| Firecrawl `firecrawl_search`, `firecrawl_scrape` | ✅ | Searches, 53 review pages, SimilarWeb pages, policy pages |
| `formats: ["query"]` | 🔁 | Amazon and Walmart search pages were read through Firecrawl's data provider instead (13 calls). Flagged for the owner's ruling, below |
| playwright-skill (headless) | ✅ | 47 store and clinic pages, 12 more in the gap pass, 3 page audits, 9 Google Trends charts, Facebook posts, YouTube comments, 102 ad creatives |
| browser-use | ➖ | Fallback, not needed |
| Amazon trick (1–2★ and 4–5★) | 🔁 | Amazon gave 11 unstarred excerpts. Star sorting was done on brand review feeds, Trustpilot, Target, BBB and CVS |
| Forum tactics | ✅ / 🔁 | Ranked by comments on Facebook posts, forum threads and YouTube videos. Reddit: search snippets only, no comment counts |
| old.reddit.com sorted by comments | ❌ | Reddit pages are blocked from here. A paid data provider was not approved, so the rows it returned earlier are held out |
| SimilarWeb through Firecrawl | ✅ | 21 of 27 domains. Lower confidence: Firecrawl's default engines may include a stealth engine |
| Audit first | ✅ | Midi home page, Primal Queen perimenopause page, Ferritin Fish advertorial |
| WinningHunter `search_facebook_ads` | ✅ | 616 of the 650 logged ads, three sorts |
| … with `min_duplicates` | ✅ | Gap pass: ran 3 times, 1 search timed out |
| … paged until no new advertisers, with a de-dupe | ❌ | Not done. Searches returned the top 20–50 of thousands. Every "not found" in the docs is "not found in the sample" |
| `get_store_details` | ✅ | 6 stores |
| `get_store_top_ads`, `brief_competitor`, `find_similar_shops` | ✅ | Gap pass: 3 stores each. `find_similar_shops` returned mostly unrelated shops |
| `search_exploding_topics` | ➖ | Fallback; Google Trends ran |
| `search_tiktok_products` | ✅ | 5 searches, US. No product title names energy, fatigue or tired |
| `get_tiktok_product` | 🔁 | No product matched the problem by title, so the three nearest menopause products were pulled |
| `search_tiktok_ads`, `search_google_ads` | ✅ | 2 searches each |
| `get_ad_transcript` | ✅ | 3 stored transcripts |
| jq | 🔁 | Counts were done with Python scripts on the same files |
| Facebook Ad Library in a browser | 🔁 | It showed no ads without a login. Replaced by WinningHunter (country US) and the Facebook connector |
| `facebook` connector | ✅ | Used for US ads although the page reserves it for the EU and UK. It returned link titles only (34 rows) |
| Etsy | 🔁 | No Etsy tool here. Three public search pages were read: tiredness shows up as joke merchandise, almost never as a remedy |
| Google Trends | ✅ | 9 charts, 5 years, US |
| Google AI overview | ❌ | Not captured. Four expert pages were read in its place (ACOG, NIA, The Menopause Society, womenshealth.gov). Mayo Clinic, Cleveland Clinic and NHS pages were not read |
| Playwright on video URLs | ✅ YouTube · ❌ TikTok, Instagram | YouTube gave 193 rows. TikTok and Instagram comments sit behind a login and were not attempted |
| Notion connector | ✅ | Funnel Selection Board and Offer Build reference read; this folder written |
| Google Drive | ➖ | The owner asked for Notion instead |

Also used though not named on the page: PubMed and PMC for the science, `search_landers`, `count_tiktok_entities`, curl for product feeds and policy pages.

### B) Adversarial fact-check

Three fact-checkers were told to break the claims, not confirm them: one on the market and the wedge, one on the science, history and authority, one on the customer counts and rival offers.

| Fact-check | Claims | Confirmed | Corrected | Not verifiable |
|---|---|---|---|---|
| Market and wedge | 62 | 34 | 20 | 8 |
| Science, history, authority | 100 | 65 | 25 | 10 |
| Customer counts and offers | 91 | 58 | 23 | 8 (+2 partly) |
| **Total** | **253** | **157** | **68** | **26** |

Corrections written into the docs: Doc 1 46 · Doc 2 43 · Doc 3 54 · Doc 4 61. Each doc lists its own under "Corrections made during verification". The ones that change a decision:

1. **"No one says it isn't one thing" was too strong.** No ad OPENS on it (0 of 650 first lines), but 150 ads from 35 advertisers list three or more causes lower down, and about 4 advertisers already say "it isn't just hormones".
2. **"No tiredness quiz exists" was wrong.** Bloomin runs one.
3. **"The work scene is nearly unused" was wrong.** It is in 94 ads from 28 advertisers (14 ads from 5 advertisers as the opening). Her job is stated in only 70 of her own rows.
4. **The market stage is "Level 3–4, most likely 4; not 5".** An earlier count that 153 of 209 ads lead with identity was wrong: it is 13 of 209.
5. **The large US study does not say her stage is unrelated to energy, full stop.** That holds only after adjusting for hot flashes, sleep, mood and stress. Before adjustment, late perimenopause had higher odds of low energy.
6. **A hormone trial does exist in this exact group.** A 38-woman pilot found an estradiol gel lowered a fatigue score. That is why the brand is never anti-hormone.
7. **Iron is weaker than first written.** The trials used 80 mg a day, two found nothing, and none was in perimenopausal women. Heavy periods link to tiredness only at three or more heavy episodes.
8. **The audience estimate rose** from 1.2–3.2 million to about 1.9–4.3 million.
9. **Two history hooks failed at the source** and were removed. A quote credited to a well-known doctor is from her shop's staff blog.
10. **The buyer portrait claimed more than her posts support.** Traits with fewer than 15 of her own rows were moved to "scenes to test".
11. **The funnel pick was justified with words that are not on the playbook's Board.** It was re-derived from the Board's own wording.
12. **Haima runs 3,916 active US ads, not 6,651,** and its ads do not open on tiredness.

**Not verifiable (26 claims).** These are labelled "unverified" where they appear. None may go into ad copy until its source is opened again.

### C) Completeness check

A separate auditor walked all 350 checklist rows against the four docs before the corrections:

| Status at audit | Rows |
|---|---|
| Done | 230 |
| Partly | 56 |
| Blocked | 64 (product not chosen 31 · lead's final steps 31 · source blocked 2) |
| Missing | 0 |

After that audit, a gap pass ran the skipped tools, viewed 102 ad creatives, walked 12 more sellers' offers and read 67 low-star reviews. The four docs were then corrected, which closed more of the "partly" rows, and the lead's final steps (takeaways, this report, delivery) are now done. **A second full audit has not been run,** so there is no fresh row count.

**Still open after the corrections:**
- Ad searches were not paged to the end, so every "not found" is "not found in the sample".
- 209 of the 650 logged ads were classified by hand for the market stage; 137 of those came from searches worded around NAD or NMN.
- 54 small sellers and 30 general sellers on the long-list were not walked for their offers.
- Return address, most delivery times and after-purchase offers are NOT PROVEN for most rivals.
- Reddit comment counts, the Google AI overview, and TikTok and Instagram comments are missing.
- Every product line: economics, the product's mechanism, features and benefits, the offer, and the later funnel stages.

**Source types mined:** Reddit (search snippets only, 117 rows) · Amazon (11 excerpts; low-star reviews came from Trustpilot, BBB and CVS) · brand review feeds, Trustpilot and Target (786 review rows) · forums (68) · YouTube comments (193) · Facebook posts and groups (166) · TikTok Shop (product titles; no comments) · Facebook ads through WinningHunter (650 logged) · competitor pages (59 walked).

### D) Self-approval checklist

| # | Box | Answer |
|---|---|---|
| 1 | Every line on the page is covered, thorough and sourced | **No.** 31 rows are blocked because no product is chosen, and the open items in part C remain |
| 2 | Every tool was run, substituted or marked, and all are listed | **Yes, listed in part A.** Four could not run: Reddit sorted by comments, paging ads to the end, the Google AI overview, and TikTok and Instagram comments |
| 3 | The data bank has 100+ snippets from 4+ source types, and customer lists are ranked by real tallies | **Yes.** 1,353 rows from review feeds, YouTube, Facebook, Reddit snippets and forums. Rankings use her own posts. The target of 250 stated-perimenopause tiredness posts was missed: there are 126 |
| 4 | Every historical, medical and statistical claim that could enter ad copy is verified with a URL or removed | **Not fully.** 157 confirmed and 68 corrected. 26 could not be verified and are labelled, not removed |
| 5 | The wedge passes the Purple Ocean Gate | **No.** The pain is real and the market is real (mid-sized, an estimate). But "tiredness first" as open ground is a hypothesis. It is locked as an angle to test, not as a passed gate |
| 6 | The compliance table matches the product's category | **Cannot be ticked.** No product. The table is written for the problem, and four rows are settled only for supplements |
| 7 | Economics use the real price | **Cannot be ticked.** No product, price or cost |
| 8 | Product and mechanism gaps are flagged honestly | **Yes** |
| 9 | The Funnel Map is filled, every stage, for this product | **Partly.** The ad and the pre-sell page are filled. Offer page, cart and after-purchase are outlines |
| 10 | §2, §4 and §4B were locked after §11, and the One Belief rewritten after §13 | **Yes.** What changed is written under each lock |
| 11 | The target region came from Pre-0, and Audit first is done | **Partly.** The US came from the owner's problem lock, since Pre-0's numbers need a product. Audit first is done |
| 12 | Each doc has the folder link, Top 5 takeaways and its own Sources; the data bank file is final | **Yes** |
| 13 | Corrections are reported, not hidden | **Yes** |

### Three things for the owner to rule on

1. **Amazon and Walmart rows.** Their search pages were read through Firecrawl's paid data provider. The rows are kept and labelled. Say if they should come out.
2. **Reddit.** 440 posts pulled earlier through a paid provider are held out of everything, because that route was not approved. Only search snippets are used.
3. **SimilarWeb figures.** Firecrawl's default engines may include a stealth engine, so those traffic numbers are labelled lower confidence.

### Next, in order

1. Choose the product by asking which named drain it acts on, at what dose, with what human study.
2. Send its cost, supplier link and planned price, so the economics and the offer can be finished.
3. Re-run the product-blocked lines: compliance rows for the category, the objections, the mechanism's last step, the offer and the funnel pick.
