## §2C · Customer data bank — summary

### How to read every quote and count in this doc

- Every quote is copied letter for letter from the data bank (DATABANK.csv), or, for the eight quotes whose row id starts P2G, from the separate low-star file (P2G-lowstar.csv). Spelling mistakes are hers. "..." marks where a longer post was cut. " / " marks a line break in her post.
- After each quote: (row id, where it was posted, who she is) [source number] and a label. **VERBATIM** = copied from the page. **SNIPPET** = copied from a search-result preview, not the full page (all Reddit rows). **DATA** = a count or a published figure. **INFERENCE** = my reading, not a fact.
- "Who she is" uses the bank's buyer-group tag: *stated* = she says she is in perimenopause · *implied* = she describes it without the word · *suspects* = she thinks she might be · *venue-only* = she posted in a perimenopause group or under a perimenopause video but did not state her stage · *post-meno* = past menopause · *peri-product buyer* = bought a perimenopause-named product, stage not stated · *general* = tired adult, stage not stated.
- Counts are shown as **discussion · reviews**. Discussion = 567 rows from groups, comments and forums. Reviews = 786 rows from product reviews. Review rows are filtered by the brands that host them (see §2C), so **no ranking in this doc rests on review rows alone**.
- All bank rows were read on 27 Dec 2026.
- **Word counts** ("the word X is in N rows") are a case-insensitive search of the bank's quote column. Where a count rests on a pattern rather than one word, the pattern is printed beside it.
- **"Thin"** = fewer than 15 discussion rows from women who say they are in perimenopause. A thin item is real but is not proven as a trait of the core buyer.
- **Method notes** (what was searched, what was blocked) are the collecting lanes' own record of 27 Dec 2026. They describe how the bank was built, so they carry no source number.
- **Fact-check sample.** 40 quotes from this doc were drawn at random and compared with the bank: 40 of 40 matched. 21 of the 40 source pages could be re-opened and the text was found; 19 could not (YouTube bot check 10, Trustpilot block 2, Reddit off-limits by rule 6, X 1). For those 19 the wording is **unverified at the source** and rests on the lane's capture. Confirm any quote on its live page before it goes into a creative.

### What the bank is

- **1,353 rows.** 786 product-review rows (ids B2-…) and 567 discussion rows (ids P2C-…) [S2] DATA.
- **Target check.** The playbook asks for at least 100 snippets from at least 4 source types. The bank has 1,353 from 9 source types [S2] DATA.
- **Read date.** All rows 27 Dec 2026. The bank's `date` column is the post date (YouTube dates are relative, e.g. "2 years ago"; 11 rows have no post date) [S2]. Every row has a URL and a platform; no two rows share the same URL and quote [S2].

### Rows per source type

| Source type | All | Discussion | Reviews |
|---|---|---|---|
| Brand-site review | 696 | 0 | 696 |
| YouTube comment | 193 | 193 | 0 |
| Facebook group | 166 | 166 | 0 |
| Reddit (search snippet only) | 117 | 117 | 0 |
| Trustpilot | 81 | 2 | 79 |
| Forum (DC Urban Moms 65, Mumsnet 2, Mayo Clinic Connect 1) | 68 | 68 | 0 |
| Other (Substack comments 17, Goodreads 1) | 18 | 18 | 0 |
| Amazon review (snippet) | 11 | 0 | 11 |
| X | 3 | 3 | 0 |

[S2] DATA. Review rows by site: primalqueen.com 186 · welleco.com 141 · perelelhealth.com 124 · Trustpilot 79 · happymammoth.com 74 · estroven.com 43 · blackgirlvitamins.co 36 · olly.com 31 · Target.com 29 · thisisneeded.com 15 · Amazon.com 11 · ritual.com 8 · menolabs.com 6 · thepauselife.com 3.

### Who is speaking

- **Says she is in perimenopause:** 763 rows (discussion 166 · reviews 597) [S2] DATA.
- **Describes it without the word (implied):** discussion 30 · reviews 37.
- **Suspects it:** 99 (discussion 66 · reviews 33).
- **Venue-only (in a perimenopause group or thread, stage not stated):** 262, all discussion.
- **Bought a perimenopause-named product, stage not stated:** 119, all reviews.
- **Past menopause:** 39 (discussion 24 · reviews 15). **General tired adult:** 18, all discussion.
- **The target buyer, four row counts, each always named** [S2] DATA:
  - **Stated perimenopause + tiredness, discussion = 105.**
  - **Stated-or-implied perimenopause + tiredness, discussion = 126** (105 + 21).
  - **Stated-or-implied perimenopause, any topic, discussion = 196** (166 + 30).
  - **Stated perimenopause + tiredness, including reviews = 319** (105 discussion + 214 reviews).
- How these are counted: "stated" = buyer group `perimenopause_stated`; "implied" = `perimenopause_implied` or `peri_implied`; "tiredness" = at least one of eight pain tags (tired all day, wakes unrefreshed, afternoon crash, needs naps, sleeps all the time, heavy body, sudden crash, nothing left for kids or partner).
- **What the 319 are.** 214 are product reviews: 186 on the brand's own site, 55 incentivised, 181 five-star. 105 are discussion rows: YouTube comments 70 · Facebook 22 · Reddit snippets 6 · forum 4 · other 3. Country tag: US 89 · another country 27 · none 203 [S2] DATA. So the 319 is mostly filtered praise. Decisions in this doc rest on the 105, 126 and 196.

### Four limits to keep in view

1. **The 250-row discussion target was missed.** Stated-or-implied perimenopause + tiredness, discussion = **126** rows (105 stated + 21 implied) [S2] DATA. NOT MET. Searched (the discussion lane's log): 4 Facebook searches (135 public posts opened), 20 YouTube searches (954 tiredness comments pooled; all 265 that mention perimenopause read), 26 DC Urban Moms threads (581 posts), 6 Reddit snippet searches, the comments on 4 Substack posts, 150 Goodreads reviews. Why it fell short: most women describe the tiredness without writing "I am in perimenopause". 262 rows are venue-only, and 188 of those carry a tiredness tag. They are probably the same woman, but the bank cannot prove it.
2. **The review filter problem.** The review lane read 154,103 reviews on 16 public review feeds. 2,663 used a perimenopause word. Only 136 of those were 1–3 stars, and only 27 of those were also about tiredness [S4] DATA (the lane's count of the live feeds; the feeds are not stored in the bank, so this cannot be re-run from the file). In the bank, 694 of 786 review rows are flagged brand-hosted, **at least 148** were incentivised, and 27 are 1–3★ (5★ 681 · 4★ 67 · 3★ 14 · 2★ 5 · 1★ 8 · none 11) [S2] DATA. "At least": the fact-check found a row the bank does not flag. B2-0591 (Estroven) is marked a free-sample review, dated 2018, in the store's live feed; in that product's feed 42 of 105 reviews are free-sample reviews and 88 of 105 date from 2017–2018 [S267]. **Low-star rows: 27 in the bank, plus 67 from a separate low-star pass = 94.** The 67 arrived while this doc was being checked and are folded in here and in §10 and §10B. They sit in their own file and are not merged into the bank, so every other count in this doc still rests on the 1,353 rows. What the 67 are [S441] DATA: 1★ 37 · 2★ 16 · 3★ 14; US 51 · other countries 16; Trustpilot 65 · BBB 1 · CVS 1; Amberen 24 · Winona 15 · Happy Mammoth 14 · Midi 5 · Primal Queen 4 · Alloy 4 · WelleCo 1. **Only 15 of the 67 say they are in perimenopause (9 of them US); 46 do not say which stage they are in.** 29 carry a tiredness tag. They were found by searching low-star reviews for tiredness words, so they show how a product failed the women who wrote about tiredness. They cannot show how often products fail. One brand feed (Primal Queen) holds 23,964 reviews (total confirmed on re-check [S430]); the lane recorded zero at 1–3 stars, and that split was not re-read [S4]. So review rows show what happy buyers say. They cannot show how often products fail.
3. **US share is NOT PROVEN.** 348 rows are tagged US (discussion 65 · reviews 283). All 65 US discussion rows are DC Urban Moms posts, tagged by the site. **US-tagged discussion rows from her own words: 0.** 69 rows are tagged another country: discussion 11 (GB 3, ZA 2, JM 2, CA 2, KE 1, IN 1) · reviews 58 (GB 22, CA 11, AU 7, IE 7, eight other countries 11). 936 rows have no country [S2] DATA. Two more signs the bank is not all-American: 141 review rows come from welleco.com, an Australian brand (139 of them carry no country tag) [S69], and 2 discussion rows are from Mumsnet (UK). Searched: country field, site, spelling. Facebook, YouTube and Reddit rows do not show where the writer lives.
4. **Gender.** 970 rows carry a signal that the writer is a woman (872 "woman" + 98 "woman in a women's community"). 241 are only "posted in a women's community", 141 are unknown, 1 is a man [S2] DATA. For 259 discussion rows (241 + 18 unknown) gender is NOT PROVEN [S2].

Other limits (the discussion lane's collection record): Reddit pages could not be opened from here, so all 117 Reddit rows are search-result snippets. TikTok, Instagram, full Amazon reviews, App Store and Quora were not obtained. Two Facebook groups supply 156 of the 166 Facebook rows, and a logged-out reader sees only the post and 2–3 comments. These are self-reports, not prevalence. Wording check: 1,217 rows are VERBATIM and 136 are SNIPPET [S2].

### Top 10 of each tag (all 1,353 rows; no quotes here)
