# STATE — perimenopause tiredness (slug nmn-perimenopause)

> The handoff file. EVERY station updates this before it stops. Read it first.

- **Current stage:** deep-research → offer / positioning
- **Status:** Step 1 DELIVERED to Notion, NOT "verified & self-approved" (5 of 13 gate boxes cannot be ticked: 4 need a product, 1 because the wedge is a hypothesis)
- **Next action (for the next station):** positioning session with Nikita. Confirm the product (he says magnesium glycinate, Supliful), get its cost, supplier link and planned price, then re-run the product-blocked lines (Pre-0 economics, §2B rows R2/R3/R10/R12, §11 objection answers, §13 last step, §15 offer, §17, Funnel Map stages 3+).
- **Blocked on:** product confirmation + COGS + price; Nikita's ruling on three items (Amazon/Walmart rows via Firecrawl's paid provider; Reddit paid-provider rows held out; SimilarWeb lower-confidence label)
- **Last touched:** 2026-12-27 by deep-research
- **Notion folder:** https://app.notion.com/p/443d53123cd681d38350c2a65794372b  (Start here: https://app.notion.com/p/443d53123cd6815d92ffccd20bd66001)
- **Docs in repo:** research/p2/docs/Doc1.md … Doc4.md · bank: research/p2/DATABANK.csv (1,353 rows) + P2G-lowstar.csv (67)

## Log (newest first)
- 2026-12-27 · deep-research · Brand folder created. Step 1 started on Nikita's live Notion page (338 lines, unchanged since the last run; 350-row checklist). Market under test: US women in perimenopause with exhaustion. Six collection lanes launched.


## Update 2026-12-27 (deep-research)
- Problem LOCKED by Nikita: US women in perimenopause who are exhausted. Brand = the problem; product NOT locked (NMN one candidate, iron the lead idea; Supliful iron strip is 19 mg vs 80 mg in the trial, so a full-dose no-MOQ supplier is needed).
- All six collection lanes reported; raw files in research/, summary and gaps in research/00-STATUS.md.
- Page targets the whole market; first ad test = angles (control: tired after a full night's sleep; open: dragging through work; open: bloodwork 'normal').
- Step 1 docs NOT written. Reddit rows from the paid provider held out pending Nikita's OK.
- Next action: close the exact-buyer gaps in 00-STATUS.md, pick the product, then write the four docs to Notion.

## Update 2026-12-27 (deep-research) — PROBLEM-FIRST RESTART
- Nikita: restart the whole Step 1 run on the problem only, no product attached; product is chosen afterwards from the findings; everything goes to Notion.
- Notion Step 1 page re-fetched (338 lines, unchanged); 350-row ledger reset. Brief: research/p2/BRIEF.md.
- Running: 5 problem-only lanes (ads/competitors, offers/audit, her own words, problem science/history/authority, demand/audience) + 3 gap lanes (reviews B2, ingredient evidence D2, sophistication A3). Outputs land in research/ and research/p2/.
- Reddit rows from the paid data provider stay OUT (not approved). New lanes use search snippets only.
- Next action (this station): when lanes report, check each against the page text, write the four docs + data bank in page order, run §20 fact-check, create a NEW Notion folder with sub-pages, then recommend the product. Slug rename (drop "nmn") after lanes finish.

## Update 2026-12-27 late (deep-research) — overnight instructions from Nikita
- Finish Step 1 overnight and put everything in a NEW Notion folder with sub-pages. He pre-approved all Notion writes: create pages directly, no suggested edits, nothing that needs his approval. If Notion cannot be written without approval, deliver as Google Docs instead.
- He has (separately) picked magnesium glycinate from Supliful as the product. He said NOT to change the research because of it: the docs stay problem-first with the product open. Raise tomorrow: the one trial found (../research/D2-candidates.md) showed no effect of magnesium glycinate on fatigue (p=0.391); 17 advertisers already use magnesium as the cause.
- Status: four docs drafted (research/p2/docs/), Doc 4 positioning locked; three fact-checkers and the checklist auditor running. Then: apply corrections, lock line in Doc 1 §2, Top 5 takeaways, §20 report, Notion.
- Tomorrow morning: positioning session with Nikita.

## Update 2026-12-27 night — Notion delivery in progress
- Notion folder (private, top level): https://app.notion.com/p/443d53123cd681d38350c2a65794372b  ("Perimenopause Tiredness: Step 1 Research (2026-12-27)")
- Quote bank sub-page (full CSV attached): https://app.notion.com/p/443d53123cd6812db3c8cc5d095bdc65 ; database of 290 target-buyer rows: https://app.notion.com/p/443d53123cd6816fb91dcd0f2021c6af (data source collection://443d5312-3cd6-812f-9995-000b6e7dfd4e), rows being loaded from research/p2/notion/bank-batch-*.json.
- Docs 2 and 3 corrected; Docs 1 and 4 being corrected (fact-check FC1–FC3, AUDIT.md, CANON.md, gap files P2G-*). Then: Top 5 takeaways, §20 report, publish four doc sub-pages, attach .md copies.
- Notion file uploads work from bash: notion-create-file-upload → curl -F file=@… to upload_url with the returned authorization header → put the returned <file source="file-upload://…"/> on a page within the hour.

## Update 2026-12-27 (deep-research) — Step 1 delivered
- Four docs corrected after three adversarial fact-checks (253 claims: 157 confirmed, 68 corrected, 26 not verifiable) and a 350-row checklist audit (230 done / 56 partly / 64 blocked / 0 missing before corrections; no second audit run). Corrections applied: Doc 1 46, Doc 2 43, Doc 3 54, Doc 4 61.
- Lead's steps done: Top 5 takeaways in each doc; §20 Verify report at the end of Doc 4 (tools table, corrections, 13-box gate answered honestly).
- Notion: folder + "Start here" page + 4 doc pages (Top 5 + whole-doc .md attached) + 17 section sub-pages published chunk by chunk and word-checked against the source with research/p2/notion/verify.py + quote bank page (full CSV, low-star CSV, 290-row database).
- The session's worker restarted mid-run (about 12:13 → 19:00 UTC); publishing resumed after it.
- Not done: knee-sleeve patent/ARTG checks from an earlier thread; slug rename.
- 2026-12-27 · deep-research · All 17 section sub-pages published and word-checked against the source (research/p2/notion/verify.py). 0 wording differences left. 4 link fixes made by the publishers: a Wikipedia URL with underscores cut short on pages 3.3 and 3.4, and two app.notion.com URLs turned into page mentions on 4.4. Notion auto-links bare domain names (cdc.gov etc.); visible text unchanged. Notion file-upload URLs expire about 10 minutes after they are created: upload straight away.

## Update 2026-12-28 — brand build started
- Name chosen by Nikita: Rested Lioness (restedlioness.com now shows as registered; not trademark-checked). Product LOCKED: Supliful magnesium glycinate (275 mg per 3 capsules, 90 caps). One-time bundles, no subscription at launch.
- Direction: nights only, say what it won't fix. Page = one long sales page (Primal Queen style), no listicle in front. Competitor teardown: research/p3/.
- Look PROPOSED, not locked: brand-assets/brand-board-v1.png. Night #231714, Lioness gold #C99A5B, Linen #F3E9D9, Ember #A8462A (buttons only). Fonts: Cormorant + DM Sans.
- Waiting on: Supliful exact cost; Nikita's OK on the look.
- 2026-12-28: Nikita asked for other looks. Four options in brand-assets/variants-v2.png: A espresso/gold sleeping lioness (recommended), B blush/oxblood face, C navy/moon, D amber poster stretch. Not locked; waiting on Nikita's pick.

## PARKED 2026-12-28 (Nikita: coach says supplements are shiny object syndrome)
- Research, name, page plan and four looks are saved. No look locked. Do not re-pitch.
