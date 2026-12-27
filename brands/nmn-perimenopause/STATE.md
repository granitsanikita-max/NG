# STATE — NMN for perimenopause exhaustion

> The handoff file. EVERY station updates this before it stops. Read it first.

- **Current stage:** deep-research
- **Status:** IN PROGRESS
- **Next action (for the next station):** wait for Step 1 to finish (four docs in a new Notion folder)
- **Blocked on:** nothing
- **Last touched:** 2026-12-27 by deep-research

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
