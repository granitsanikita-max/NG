# C-notes.md — lane C (Reddit, forums, social comments)

All counts are script counts from `C-social.csv` (656 rows) or from the raw files under `raw/C/`, read 2026-12-27. "Peri/meno community rows" = rows from r/Perimenopause, r/Menopause, DCUM board "Perimenopause, Menopause, and Beyond" (US, DC-area forum) and four public Facebook peri/menopause groups: **509 rows**. "Raw community corpus" = every post/comment fetched from those places, tagged or not: **1349 items**. Only 63 rows carry `perimenopause_stated` and 28 `menopause_or_post`; the rest never stated their own status in the quoted text and are not counted as perimenopausal (STANDARDS: never infer).

**How Reddit was read (needs the lead's OK):** Reddit refused direct reading (old.reddit redirected to login, www returned 403, Firecrawl scrape "not supported"). Reddit rows were read through a paid data provider inside Firecrawl (Alexandria → scrapecreators `reddit/search-posts` and `reddit/post-comments`), which returns the public post and about the first 25 comments per thread. Those 440 rows are marked `collected_by = C:scrapecreators_reddit_api`. If that route is not acceptable, drop those rows: what remains is 116 forum + 97 Facebook + 3 X = 216 rows from 3 source types.


## (a) Discourse volume (sec/5 proxy)

Reddit post search (scrapecreators `reddit/search-posts`, sorted by comments, first page = max 25 results; "25+" = more pages exist). Raw: `raw/C/search_b1_posts.txt`, `raw/C/search_b2_posts.txt`.

| query | results on page 1 | more pages | most-replied result (comments) |
|---|---|---|---|
| subreddit:Perimenopause exhausted | 25 | yes | r/Perimenopause — "Question: can you be in Peri but still getting regular periods?" (443) |
| subreddit:Perimenopause fatigue | 25 | yes | r/Perimenopause — "Perimenopause and Pets" (270) |
| subreddit:Perimenopause "no energy" | 25 | yes | r/Perimenopause — "All I want to do is bed rot" (266) |
| subreddit:Menopause exhausted | 25 | yes | r/Menopause — "My Husband Today: “Some Women Don’t Go Through Menopause”" (666) |
| subreddit:Menopause fatigue | 25 | yes | r/Menopause — "My 30 something gyno said she was “very concerned” that I am HRT and a" (582) |
| subreddit:TwoXChromosomes perimenopause exhausted | 9 | no | r/TwoXChromosomes — "Libido mismatch or coercion/abuse?" (80) |
| subreddit:AskWomenOver40 exhausted | 25 | yes | r/AskWomenOver40 — "Give me some hope... Anyone's life "start" at 40?" (1099) |
| subreddit:AskWomenOver40 perimenopause fatigue | 6 | no | r/AskWomenOver40 — "I see so many posts about women in their 40’s THRIVING. Where’s the ot" (155) |
| subreddit:AskWomenOver30 perimenopause tired | 15 | no | r/AskWomenOver30 — "Halle Berry said your child birthing years are 25-35 when she had her " (227) |
| subreddit:workingmoms perimenopause exhausted | 7 | no | r/workingmoms — "Is it just me?" (63) |
| subreddit:xxfitness perimenopause fatigue | 1 | no | r/xxfitness — "Bodypump, adhd & perimenopause" (35) |
| perimenopause fatigue (all Reddit) | 25 | yes | r/GirlDinnerDiaries — "No One Told Me How Bad Perimenopause Is WTF??" (1268) |
| perimenopause exhaustion (all Reddit) | 25 | yes | r/Millennials — "Perimenopause: be aware" (1743) |
| subreddit:Perimenopause NMN | 2 | no | r/Perimenopause — "Finally feeling good!" (4) |
| subreddit:Menopause NMN | 2 | no | r/Menopause — "Has anyone tried using NMN?" (16) |
| subreddit:Perimenopause NAD | 8 | no | r/Perimenopause — "Tired. All of the Time" (58) |
| subreddit:Menopause NAD | 5 | no | r/Menopause — "I’m taking a lot of stuff including hormones and I want to get some id" (28) |
| NMN perimenopause (all Reddit) | 22 | no | r/adhdwomen — "My millennial girlies: WTF is up with supplements?!" (301) |
| NMN menopause (all Reddit) | 25 | yes | r/Biohackers — "I reached menopause 7 years ago, started taking NMN and started menstr" (141) |
| subreddit:Perimenopause mitochondria | 0 | no | — |

NMN-side searches (r/NMN fatigue / nothing / cancer / FDA / fake / female / side effects; r/Supplements NMN; r/Biohackers NMN energy; r/longevity NMN; r/NootropicsDepot NMN): every one returned a full first page (25+) except `subreddit:NMN fake` (18).

Reading: every "tired" query inside r/Perimenopause and r/Menopause fills the first page and runs on, with single threads at 200–670 comments. The same communities return **2 posts each for "NMN"** (r/Perimenopause: 4 and 0 comments; r/Menopause: 16 and 0 comments) and **0 posts for "mitochondria"**.

Facebook public groups (playwright, no login; raw `raw/C/pw_fbpart_*.jsonl`, stats `raw/C/fb_post_stats.json`): 42 posts read from 4 groups — "Perimenopause & Menopause Support for Women 40+" (345.3K members shown), "HerSpace Perimenopause & Menopause Support Group" (271.2K), "Black Women-Menopause and Treatments", "Perimenopause support group". Group nationality is mixed (South African and UK posters seen); US share NOT PROVEN. Comment counts on the posts read:

| comments | reactions | post opening | URL |
|---|---|---|---|
| 441 | 703 | This fatigue on perimenopause is so hard. Does anyone else s | https://www.facebook.com/groups/2079000062644112/posts/2385998621944253/ |
| 302 | 81 | Does anyone have a supplement they take for energy? I am so  | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1417911393550743/ |
| 276 | 122 | What people use for energy feel tired all the time | https://www.facebook.com/groups/2079000062644112/posts/2353979591812823/ |
| 206 | 44 | What does everyone use to increase energy? | https://www.facebook.com/groups/2079000062644112/posts/2279705742573542/ |
| 178 | 149 | What can I do or take for fatigue despite getting enough sle | https://www.facebook.com/groups/2079000062644112/posts/2255183581692425/ |
| 173 | 65 | I’m SO tired! What are you doing to address fatigue?? | https://www.facebook.com/groups/2079000062644112/posts/2184668365410614/ |
| 133 | 136 | I’m honestly just exhausted… and I don’t mean “I need a nap” | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1324144899594060/ |
| 112 | 329 | Anyone tired of being tired? | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1368457201829496/ |
| 94 | 74 | Hi, I’m 45, active and fit, I eat clean and high protein. I’ | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1173242298017655/ |
| 81 | 54 | How are y'all dealing with the sleep issues and fatigue?? .. | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1523250723016809/ |
| 80 | 133 | Why am I so tired all the time during perimenopause? Titles  | https://www.facebook.com/groups/2079000062644112/posts/2251554142055369/ |
| 80 | 8 | EDIT - this is not a post looking for comparisons of natural | https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1553040196704528/ |
| 73 | 56 | Is anyone else always exhausted? I find no matter hope much  | https://www.facebook.com/groups/2079000062644112/posts/2384427852101330/ |
| 60 | 38 | I'm 46 and I get tired so easily even though I exercise regu | https://www.facebook.com/groups/319238710027243/posts/1525935522690883/ |

Facebook posts whose opening names NMN/NAD (found by searching for them): "Does anyone have any experience with NMN supplements while o" — 6 comments, 0 reactions; "Has anyone tried nad peptides for energy?  I am extremely fa" — 25 comments, 10 reactions; "Is anyone taking NMN and seen any benefits from it? If so, w" — 4 comments, 1 reactions; "Is anyone using NAD+ to optimize HRT?" — 22 comments, 18 reactions.

DCUM board "Perimenopause, Menopause, and Beyond" (direct fetch, public; raw `raw/C/html/dcum_f93_*.html`, `raw/C/dcum_forum93_listing.json`): 250 newest topics listed (started 2024-08 to 2026-12). Titles about tiredness/energy (regex tired|exhaust|energy|fatigue|drained|worn out|no motivation): **4**. Titles naming HRT/estrogen/progesterone/testosterone/patch: **72**. Titles naming supplement/vitamin/creatine/magnesium: **3**. Titles naming NMN/NAD/mitochondria: **0**.

- "Nausea and fatigue despite HRT" — 11 replies, 888 views — https://www.dcurbanmom.com/jforum/posts/list/1342072.page
- "Has progesterone caused extreme fatigue?" — 26 replies, 2623 views — https://www.dcurbanmom.com/jforum/posts/list/1333683.page
- "Tired of being the answer to everyone's problem." — 7 replies, 889 views — https://www.dcurbanmom.com/jforum/posts/list/1335846.page
- "What's your energy like? Is this normal?" — 11 replies, 2226 views — https://www.dcurbanmom.com/jforum/posts/list/1318657.page

X: Firecrawl search restricted to x.com for "perimenopause fatigue" and "NMN menopause" returned 10 results each, almost all brands, clinicians and media; 3 usable first-person snippets. YouTube and TikTok comments: blocked (see n). Volume there NOT PROVEN.


## (b) Awareness split (sec/5)

Tagged only where the quote makes the stage clear (220 of 656 rows). Rule used: problem = describes the exhaustion / asks why; solution = weighing kinds of fix (HRT, iron, testosterone, supplements); product = talking about the NMN/NAD category or a product experience; most = names the brand/seller she bought.

| stage | all rows | peri/meno community rows | NMN/biohacker/other rows |
|---|---|---|---|
| unaware | 0 | 0 | 0 |
| problem | 28 | 27 | 1 |
| solution | 43 | 37 | 6 |
| product | 123 | 22 | 101 |
| most | 26 | 2 | 24 |

Nobody writes a post while unaware, so "unaware" cannot show up as a row. The trace of it is women saying what they used to think it was: 6 rows carry a "thought it was burnout / depression / stress / lazy" misconception tag, and 6 carry `nobody_warned_us`.

In the peri/meno communities the 24 product/most-aware rows are 22 about NMN/NAD and 2 about other named products. Read with (d): these women are problem- and solution-aware about exhaustion and almost entirely unaware of NMN as an answer to it.


## (c) Most-replied thread titles (thread-title hooks)

Reddit: results of the peri-tiredness searches in (a) (queries 0–12), kept when the thread is in r/Perimenopause or r/Menopause or its title names perimenopause/menopause/tired/exhausted/energy. Comment counts as returned by the search on 2026-12-27. Titles longer than 90 characters are cut at 90 in the saved listing. ★ = title itself is about tiredness/energy/sleep.

| # | comments | community | title | URL |
|---|---|---|---|---|
| 1 | 1743 | r/Millennials | Perimenopause: be aware | https://www.reddit.com/r/Millennials/comments/1fmu6m0/ |
| 2 | 1268 | r/GirlDinnerDiaries | No One Told Me How Bad Perimenopause Is WTF?? | https://www.reddit.com/r/GirlDinnerDiaries/comments/1ygacpj/ |
| 3 | 666 | r/Menopause | My Husband Today: “Some Women Don’t Go Through Menopause” | https://www.reddit.com/r/Menopause/comments/1m6ds2e/ |
| 4 | 654 | r/Menopause | Husband Doesn’t Approve HRT | https://www.reddit.com/r/Menopause/comments/1bxaloo/ |
| 5 | 630 | r/AskOldPeopleAdvice | ★ Underwater between parenting and full time work in my 40s... tell me it gets better...when | https://www.reddit.com/r/AskOldPeopleAdvice/comments/1cr3pw7/ |
| 6 | 582 | r/Menopause | My 30 something gyno said she was “very concerned” that I am HRT and advised me to get off | https://www.reddit.com/r/Menopause/comments/1ff6tqk/ |
| 7 | 521 | r/Menopause | If you had to pick the one symptom HRT fixed that makes it completely non-negotiable for y | https://www.reddit.com/r/Menopause/comments/1rp22kf/ |
| 8 | 497 | r/Menopause | ★ Please dear God I need sleep | https://www.reddit.com/r/Menopause/comments/1tq6058/ |
| 9 | 474 | r/Menopause | Other awful symptoms? | https://www.reddit.com/r/Menopause/comments/1k3cjb5/ |
| 10 | 456 | r/Menopause | THE ELDERS HAVE NOT SUFFICIENTLY PREPARED US | https://www.reddit.com/r/Menopause/comments/1mjb8wy/ |
| 11 | 448 | r/Menopause | Well, that was disappointing | https://www.reddit.com/r/Menopause/comments/1joopo3/ |
| 12 | 443 | r/Perimenopause | Question: can you be in Peri but still getting regular periods? | https://www.reddit.com/r/Perimenopause/comments/1x3acjt/ |
| 13 | 433 | r/Menopause | Why didn't anyone warn us? | https://www.reddit.com/r/Menopause/comments/1tz0c4y/ |
| 14 | 413 | r/Menopause | Is HRT really magic? | https://www.reddit.com/r/Menopause/comments/1nq79m6/ |
| 15 | 407 | r/Menopause | Verge of Tears - Spouse Judging My Body | https://www.reddit.com/r/Menopause/comments/1dli2c0/ |
| 16 | 392 | r/Menopause | Told I need a psych consult instead of HRT | https://www.reddit.com/r/Menopause/comments/1nkfmzk/ |
| 17 | 371 | r/Menopause | Did anyone's marriage survive Menopause? | https://www.reddit.com/r/Menopause/comments/1xtyo9d/ |
| 18 | 358 | r/Menopause | ★ I’m 42 yrs old with horrible insomnia, joint pain, fatigue, brain fog, extreme mood swings | https://www.reddit.com/r/Menopause/comments/1n2tp1e/ |
| 19 | 347 | r/Menopause | If you do one thing today, buy compression socks | https://www.reddit.com/r/Menopause/comments/1lwv0ip/ |
| 20 | 338 | r/Menopause | ★ I have zero motivation to do anything at all, what the hell has happened to me? Anyone els | https://www.reddit.com/r/Menopause/comments/zl2wff/ |

Most-replied titles that are themselves about tiredness/energy (Reddit searches + threads opened):

- 358 — r/Menopause — "I’m 42 yrs old with horrible insomnia, joint pain, fatigue, brain fog, extreme mood swings" — https://www.reddit.com/r/Menopause/comments/1n2tp1e/
- 338 — r/Menopause — "I have zero motivation to do anything at all, what the hell has happened to me? Anyone els" — https://www.reddit.com/r/Menopause/comments/zl2wff/
- 304 — r/adhdwomen — "Meds are not for energy" — https://www.reddit.com/r/adhdwomen/comments/1oua7aa/
- 293 — r/Perimenopause — "Is everyone in their 40s exhausted from work and kids?" — https://www.reddit.com/r/Perimenopause/comments/1n9g5i1/
- 266 — r/Perimenopause — "All I want to do is bed rot" — https://www.reddit.com/r/Perimenopause/comments/1tod8q4/
- 241 — r/Menopause — "Anybody pull themselves out of an extreme fatigue and 50 pound weight gain despair? Natura" — https://www.reddit.com/r/Menopause/comments/1b48ig2/
- 237 — r/Menopause — "I’m so so so so tired. All. The. Time. Has anyone find anything that helps with energy?" — https://www.reddit.com/r/Menopause/comments/1ey7jia/
- 233 — r/Menopause — "I’m wondering what everybody is taking for joint pain and fatigue due to estrogen loss and" — https://www.reddit.com/r/Menopause/comments/1facgco/
- 204 — r/AskWomenOver30 — "I’m so tired of trying to lose weight. I’m over it. Can anyone else relate? " — https://www.reddit.com/r/AskWomenOver30/comments/1dmmkix/
- 203 — r/Perimenopause — "How are we getting energy?" — https://www.reddit.com/r/Perimenopause/comments/1uyotm9/
- 196 — r/Menopause — "Underperforming and I don't know how to fix it..." — https://www.reddit.com/r/Menopause/comments/1lk96gr/
- 195 — r/Perimenopause — "Peri is ruining my career." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/
- 191 — r/Perimenopause — "Husband is thriving, I'm barely surviving" — https://www.reddit.com/r/Perimenopause/comments/1nyvxd0/
- 180 — r/Perimenopause — "Has perimenopause seriously affected your ability to function?" — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/
- 179 — r/AskWomenOver40 — "I'm 40 and I'm just so exhausted and fed up " — https://www.reddit.com/r/AskWomenOver40/comments/1hz2qln/
- 169 — r/Perimenopause — "Exhausted all of the time, not sure if I should be a mom. Does this fatigue last forever?" — https://www.reddit.com/r/Perimenopause/comments/1vmzvhh/
- 157 — r/Perimenopause — "I’m exhausted. Does anyone else feel like they can’t do anything because I feel wiped out" — https://www.reddit.com/r/Perimenopause/comments/1up11jr/
- 145 — r/Perimenopause — "If you're taking testosterone specifically to address fatigue, brain fog or low energy, is" — https://www.reddit.com/r/Perimenopause/comments/1wxsksz/
- 142 — r/Perimenopause — "Next level fatigue" — https://www.reddit.com/r/Perimenopause/comments/1y9k0g6/
- 126 — r/Perimenopause — "Endless fatigue 46 yrs old and on HRT." — https://www.reddit.com/r/Perimenopause/comments/1u8tudr/
- 119 — r/AskWomenOver40 — "So tired all the time. Is this perimenopause or just life?" — https://www.reddit.com/r/AskWomenOver40/comments/1hfral0/
- 103 — r/Perimenopause — "Strange fatigue - like being drugged or drunk" — https://www.reddit.com/r/Perimenopause/comments/1qpax57/
- 82 — r/Perimenopause — "What actually is the fatigue in peri?" — https://www.reddit.com/r/Perimenopause/comments/1jje8b3/
- 70 — r/Perimenopause — "How are people addressing fatigue?" — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/
- 68 — r/AskWomenOver30 — "Being my own advocate is exhausting me -- how am I supposed to keep up the energy for this" — https://www.reddit.com/r/AskWomenOver30/comments/1p3lwxn/

DCUM board, most replies (all topics):

- 290 replies — "FDA removed black box warning for HRT" — https://www.dcurbanmom.com/jforum/posts/list/1300949.page
- 139 replies — "Absolutely repulsed by intimacy" — https://www.dcurbanmom.com/jforum/posts/list/1268506.page
- 98 replies — "How did our mothers and grandmothers go through menopause?" — https://www.dcurbanmom.com/jforum/posts/list/1341073.page
- 91 replies — "What HRT are you taking?  Dosage and your age" — https://www.dcurbanmom.com/jforum/posts/list/1292295.page
- 88 replies — "What happens if I don't do hormone replacement?" — https://www.dcurbanmom.com/jforum/posts/list/1320039.page
- 83 replies — "No one mentioned the joint pain!" — https://www.dcurbanmom.com/jforum/posts/list/1221282.page
- 77 replies — "New Yorker article highlights perimenopause and menopause" — https://www.dcurbanmom.com/jforum/posts/list/1332023.page
- 75 replies — "Does perimenopause cause a husband aversion?" — https://www.dcurbanmom.com/jforum/posts/list/1322335.page
- 72 replies — "S/O: Yes, 65 is elderly" — https://www.dcurbanmom.com/jforum/posts/list/1341804.page
- 68 replies — "What are you living for past 40?" — https://www.dcurbanmom.com/jforum/posts/list/1344963.page

Facebook: see the table in (a) — the one-line posts ("This fatigue on perimenopause is so hard. Does anyone else struggle", "Anyone tired of being tired?", "Does anyone have a supplement they take for energy?") are the most-answered.


## (d) NMN / NAD / mitochondria inside the perimenopause-exhaustion conversation

Raw community corpus: 1349 posts/comments. 97 of them sit in threads I opened *because* a search for NMN/NAD found them (seeded); the other **1252** come from threads found by searching tiredness words only.

- In the 1252 unseeded items, **4 mention NMN, NAD, nicotinamide/niagen or mitochondria** (0.3%).
- In the 97 seeded items, 28 mention them.

Every unseeded mention, exact text around the word:

- r/Perimenopause — "I started NAD+ and it has been amazing" — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/
- FB:peri_meno_group — "Check for vitamin deficiency . Start NAD injections" — https://www.facebook.com/groups/319238710027243/posts/1525935522690883/
- FB:peri_meno_group — "NAD+! It’s a coenzyme that our body naturally makes but as we age we stop making it It helps with many things! I can send you where I get mine if you are interested" — https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/
- FB:peri_meno_group — "I've recently started NMN , I hadn't heard of it until recently. It has changed my life. I think it is similar to NAD which someone else has suggested. Also get your iron levels checked. My iron was low and it affected every..." — https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/

Rows in `C-social.csv` from peri/meno communities whose quote mentions NMN/NAD/mitochondria: **29 of 509** (seeded and unseeded together). What they say:

- C-0208 [her NMN/NAD outcome: none reported; objection: too_many_pills] "...I’m either taking multiple naps a day or relying on a pre-workout powder to make it through the day. Going to start getting NAD+ and B12 injections weekly to see if that helps. I cannot start swallowing a bunch of pills. My gag reflex kicks in. I can hardly tolerate the 1 I’m taking daily. It has to be either liquids, injections, or..." — https://www.reddit.com/r/Perimenopause/comments/1p5kxk7/ (C-0208; VERBATIM)
- C-0209 [her NMN/NAD outcome: none reported; objection: —] "This seems to be the common answer. That or a long list of supplements. I have an appointment on Friday to discuss NAD+ and B12 shots, IV therapy, and HRT." — https://www.reddit.com/r/Perimenopause/comments/1p5kxk7/comment/nqk3ad6/ (C-0209; VERBATIM)
- C-0211 [her NMN/NAD outcome: none reported; objection: hrt_is_the_real_fix] "HRT is the answer (WAY before NAD+, b12, and IV therapy). You're missing the forest through the trees unless you start there." — https://www.reddit.com/r/Perimenopause/comments/1p5kxk7/comment/nqk8h5e/ (C-0211; VERBATIM)
- C-0276 [her NMN/NAD outcome: nmn=worked; objection: —] "Has anyone tried using NMN? Ok, so this is all anecdotal, but I'm looking for anyone to back me up with their experience as well so that I don't think I'm crazy. I started using a sublingual NMN supplement a little over a week ago..." — https://www.reddit.com/r/Menopause/comments/115n3gg/ (C-0276; VERBATIM)
- C-0278 [her NMN/NAD outcome: none reported; objection: —] "I got Quicksilver Scientific NAD+ Gold from TheFeed.com I trust their selection of products" — https://www.reddit.com/r/Menopause/comments/115n3gg/comment/j92v45w/ (C-0278; VERBATIM)
- C-0280 [her NMN/NAD outcome: none reported; objection: fda_or_legal_status] "...about the FDA ban, but I’ve heard rumors that the ban is because a pharm co wants to do research on a prospective drug using NMN. So, like anything that is cheap to produce, the FDA is all to obliging to make something that helps people more expensive and harder to get so that a private company can benefit" — https://www.reddit.com/r/Menopause/comments/115n3gg/comment/j9be2al/ (C-0280; VERBATIM)
- C-0281 [her NMN/NAD outcome: iv_or_shots=worked; objection: —] "I do NAD infusions very month. LOVE. Helps my sleep so much." — https://www.reddit.com/r/Menopause/comments/115n3gg/comment/j92zbqs/ (C-0281; VERBATIM)
- C-0282 [her NMN/NAD outcome: nr_or_nad=not_stated; objection: too_many_pills] "...then there are the vitamins: D3, multi, fish oil, B12. Sometimes I take a nootropic, sometimes mushroom powder, and sometimes NAD...." — https://www.reddit.com/r/Menopause/comments/1qtaegk/ (C-0282; VERBATIM)
- C-0286 [her NMN/NAD outcome: none reported; objection: —] "Does Anyone Have Any Experience or Advice on NAD+? Hello. I am 44. And I am always tired. I work out and eat adequately but I can’t seem to shake off this tiredness feeling. There was post on social media that suggested NAD+. What supplements are these ?..." — https://www.reddit.com/r/Perimenopause/comments/1hkfgl4/ (C-0286; VERBATIM)
- C-0287 [her NMN/NAD outcome: nr_or_nad=worked; objection: —] "I absolutely LOVE Nad+. I cycle 2-3 times a year; 10 weeks in, 8 weeks off. I tried following it with Mots-C, but didn't feel the same benefits." — https://www.reddit.com/r/Perimenopause/comments/1hkfgl4/comment/m3iwyqq/ (C-0287; VERBATIM)
- C-0291 [her NMN/NAD outcome: nmn=worked; objection: takes_too_long] "...years, on HRT since june 25. Now on est patch 0.1, prog 200mg, testosterone, end vaginal estrogen. Magnesium glyc for sleep and NMN in the morning. And yesterday suddenly i realized i feel good! Didn’t feel it for a ling time. Was running with my 4 yo in playroom and like wow! I don’t want to lay down and die after 2 mins! I don’t know..." — https://www.reddit.com/r/Perimenopause/comments/1pbvcub/ (C-0291; VERBATIM)
- C-0294 [her NMN/NAD outcome: nr_or_nad=worked; objection: —] "Peptides I have been on nad+ for almost 2 months and it has improved almost all my symptoms from muscle aches to low energy to even helping with dryness I feel 10 years younger when I realized how much it was helping I stated another..." — https://www.reddit.com/r/Perimenopause/comments/1py9nfm/ (C-0294; VERBATIM)
- C-0296 [her NMN/NAD outcome: nr_or_nad=not_stated; objection: —] "My nad+ was a nasal spray lasted about 2 months the klow is one vial to last me 1 month" — https://www.reddit.com/r/Perimenopause/comments/1py9nfm/comment/nwh3673/ (C-0296; VERBATIM)
- C-0297 [her NMN/NAD outcome: nr_or_nad=no_difference; objection: —] "I did the nad+ with no significant improvements. Just curious if you’re willing to share, did you use online services or local place in your area? I’m so desperate to find some help." — https://www.reddit.com/r/Perimenopause/comments/1py9nfm/comment/o2ev4nq/ (C-0297; VERBATIM)
- C-0298 [her NMN/NAD outcome: none reported; objection: —] "...to know where people ate getting theirs from. Been reading up on them but have no idea where to purchase from. Where did you get nad+? Can I DM?" — https://www.reddit.com/r/Perimenopause/comments/1py9nfm/comment/oepzeik/ (C-0298; VERBATIM)
- C-0539 [her NMN/NAD outcome: iv_or_shots=not_stated; objection: —] "Check for vitamin deficiency . Start NAD injections" — https://www.facebook.com/groups/319238710027243/posts/1525935522690883/ (C-0539; VERBATIM)
- C-0565 [her NMN/NAD outcome: none reported; objection: —] "NAD+! It’s a coenzyme that our body naturally makes but as we age we stop making it It helps with many things! I can send you where I get mine if you are interested" — https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/ (C-0565; VERBATIM)
- C-0567 [her NMN/NAD outcome: nmn=worked; objection: —] "I've recently started NMN , I hadn't heard of it until recently. It has changed my life. I think it is similar to NAD which someone else has suggested. Also get your iron levels checked. My iron was low and it affected every aspect of..." — https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/ (C-0567; VERBATIM)
- C-0571 [her NMN/NAD outcome: none reported; objection: —] "Has anyone tried nad peptides for energy?  I am extremely fatigue trying hrt. First pills nothing. Now I started Patches ." — https://www.facebook.com/groups/2079000062644112/posts/2173157003228417/ (C-0571; VERBATIM)
- C-0572 [her NMN/NAD outcome: none reported; objection: no_effect;purity_or_lab_testing] "NAD+ has interesting early evidence for mitochondrial function and energy but the research in menopausal women specifically is still thin and the supplements vary wildly in quality and bioavailability...." — https://www.facebook.com/groups/2079000062644112/posts/2173157003228417/ (C-0572; VERBATIM)
- C-0573 [her NMN/NAD outcome: nr_or_nad=worked; objection: —] "I have the hook up. NAD is the best thing I did for energy" — https://www.facebook.com/groups/2079000062644112/posts/2173157003228417/ (C-0573; VERBATIM)
- C-0574 [her NMN/NAD outcome: none reported; objection: —] "Is anyone taking NMN and seen any benefits from it? If so, what has it done for you specifically? Was considering starting it for fatigue. ￼TIA" — https://www.facebook.com/groups/2079000062644112/posts/2284103062133810/ (C-0574; VERBATIM)
- C-0577 [her NMN/NAD outcome: none reported; objection: —] "Is anyone using NAD+ to optimize HRT?" — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1274977267844157/ (C-0577; VERBATIM)
- C-0578 [her NMN/NAD outcome: nmn=worked; objection: —] "I take NMN and I wouldn't be without it now tbh. It gives me more energy, improved my skin and helped those aches and pains" — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1274977267844157/ (C-0578; VERBATIM)
- C-0580 [her NMN/NAD outcome: none reported; objection: interacts_with_meds_or_hrt] "Does anyone have any experience with NMN supplements while on HRT I see some people take NAD and was just wondering if anybody had any experience with it." — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1265725765435974/ (C-0580; VERBATIM)
- C-0581 [her NMN/NAD outcome: nmn=worked; objection: —] "Yes I take HRT and NMN for me it’s been wonderful I started up with HRT then I was losing words when I was ￼ chatting to people , ￼so then I went on to NMN and that worked perfectly have no issues anymore so a big fan of it hope..." — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1265725765435974/ (C-0581; VERBATIM)
- C-0586 [her NMN/NAD outcome: nmn=unsure; objection: —] "...Not sure which ones help skin, but I take a B complex, Vitamin D, DIM, NMN, turmeric, potassium, zinc, and a cal/mag.  Perimenopause has been awful, but my skin looks great!" — https://www.reddit.com/r/Menopause/comments/10rpflf/menopause_and_skin_care/j6xsapr/ (C-0586; VERBATIM)
- C-0604 [her NMN/NAD outcome: none reported; objection: —] "Its the big name in longevity now from david sinclaire. Its a NAD precursor. The way I undersrand is that NAD is some form of vitality and that goes down with age. At our age would be 50%. If you take NMN supplement, lots of processes work better, including ovaries...." — https://www.reddit.com/r/Menopause/comments/1w377a6/oh_my_word_i_feel_so_much_better_in_8_days/p948did/ (C-0604; VERBATIM)
- C-0616 [her NMN/NAD outcome: iv_or_shots=unsure; objection: —] "Definitely..  but I'm also on Tirzeptide and that stuff gives me fatigue. Been taking NAD+ to try to help with it all.  My legs started feeling like heavy lead years ago... Never occurred to me it was menopause kicking in" — https://www.reddit.com/r/Menopause/comments/1uifqjb/does_anyone_else_wake_up_already_mentally/ougdetf/ (C-0616; VERBATIM)

Side-by-side on one platform: Facebook group (345.3K members) — "This fatigue on perimenopause is so hard. Does anyone else struggle" drew 441 comments; "Is anyone taking NMN and seen any benefits from it?… considering starting it for fatigue" drew 4 (https://www.facebook.com/groups/2079000062644112/posts/2284103062133810/).


## (e) What they say causes the exhaustion (counted)

Belief tags on peri/meno community rows (509 rows; a row can carry several). Third column = same tag across all 656 rows.

| what she blames / believes | peri/meno community rows | all rows | example |
|---|---|---|---|
| its_iron | 23 | 23 | "First order of business is to get your ferritin, vitamin D, thyroid, and b vitamin levels checked. I was a walking zombie for a few years until I realize my ferritin and vitamin D were insanely..." (C-0019) |
| hormones_cause_it | 18 | 22 | "I'm at a point (47 y/o) where my hormones are starting to wreak havoc on my life. The week right before my period (or whatever it's calling itself these days) I become extremely exhausted..." (C-0013) |
| doctors_dont_get_it | 10 | 15 | "With all due: it’s time for a new doctor. You deserve to be heard." (C-0065) |
| its_vitamin_d | 9 | 9 | "...normal. I never felt this level of exhaustion until 49’though and it crept up. Anyway my Vit D was 21, he acknowledged that’s a bit low. My ferritin is 18. Everywhere shows that causes exhaustion and never bothered to tell me...." (C-0037) |
| its_the_mental_load_or_no_support | 8 | 9 | "...of that - years ago. I had a few colleagues who leaned on me too heavily. I was the default parent to young kids. I was the family scapegoat and blamed for a variety of issues and dysfunction in my extended family...." (C-0461) |
| its_b12 | 7 | 7 | "...on my iron storage as well. After that, I continued to be lethargic so they checked my B12 and that was in the tank so I am now getting B12 infusions...." (C-0068) |
| its_just_age | 6 | 6 | "Yeah this seems 100% normal. Welcome to middle age. You will probably have to cut an activity like reduce your gym trips to let your body recover more. Spoiler: It doesn't get better as you get..." (C-0423) |
| hrt_doesnt_fix_energy | 6 | 6 | "...if someone else is experiencing the fatigue that I feel and pelvic pain, despite HRT and no periods. I’m in my early 50s and hope my cycles are at the end (it’s only been 4 months since I’ve bled) and that with exercise, better..." (C-0443) |
| mitochondria_or_cell_energy | 5 | 9 | "NAD+ has interesting early evidence for mitochondrial function and energy but the research in menopausal women specifically is still thin and the supplements vary wildly in quality and..." (C-0572) |
| its_thyroid | 4 | 5 | "I haven’t had those specific labs since 2024 and I remember one of my thyroid numbers being borderline then at 38. It’s time to revisit these. I’m going to do a telehealth for labs and go get it over with. I don’t think this..." (C-0038) |
| its_stress_or_burnout | 4 | 4 | "I think the stress of life is making everyone's mental health worse, so whatever your baseline is, it's worse...." (C-0626) |
| in_range_is_not_optimal | 4 | 4 | "...are all different. Don’t be afraid to bump up.   Also just because your bloods are ‘in range’ doesn’t mean they are optimal. The ranges can be wiiiidddeee." (C-0228) |
| its_cortisol | 3 | 3 | "This is really good advice thank you. I am also beyond extremely tired and I know my cortisol levels have got to be through the roof." (C-0102) |
| its_the_phone_or_modern_life | 2 | 2 | "...save my life. My brain ping pongs all over the place and I usually end up staring at my phone for half the day to self-soothe. I wasn’t like this 10 years ago. I used to read long, dense novels and now I can’t get through more than a few..." (C-0636) |
| its_low_testosterone | 1 | 1 | "...and then decide what you would like to do to correct them. Your symptoms sound like low testosterone. There’s supplements and there’s hrt to help" (C-0570) |
| its_poor_sleep | 1 | 1 | "...sweats were terrible. I'm now on HRT and that is mostly fixed. The insomnia and broken sleep were the most debilitating, and that went on for several years before I went on hrt for the hot flashes. And I had had no idea it was the peri..." (C-0434) |
| its_lifestyle | 1 | 1 | "It’s also your lifestyle. Not just hormone transition. Talk to your doctor. Hire a high level local personal trainer." (C-0530) |
| not_depression | 1 | 1 | "...the exercise and golf I used to enjoy…. Yet my mood is just fine, it’s all fatigue not depression" (C-0252) |
| its_a_deficiency | 0 | 1 | "Get a comprehensive panel of blood work done. Sometimes it can just be a simple deficiency." (C-0406) |

Pain tags on the same rows, for scale: exhausted_all_day 169; cant_function_at_work 39; brain_fog 39; insomnia_or_3am_wake 30; bloodwork_normal 26; no_motivation 20; cant_exercise_or_recover 18; wake_unrefreshed 16; need_naps 15; rage_or_mood 15; anxiety 15; afternoon_crash 14; dismissed_by_doctor 14; not_myself 13; joint_or_muscle_aches 10; night_sweats_hot_flashes 10; cant_keep_up_with_housework 6; depression_flat 6; forget_words 6; cancelled_plans_or_withdrew 6; relying_on_caffeine 5; weight_gain 5; heavy_or_irregular_periods 5; low_libido 4.

Cross-check on the raw community corpus (items containing the word): ferritin 80 · iron 105 · thyroid 57 · vitamin D 51 · B12 46 · cortisol 7 · estrogen/estradiol 97 · progesterone 60 · testosterone 84 · sleep apnea 26 · ADHD 41 · mitochondria 1 · NAD/NMN 32.


## (f) Everything they tried, with outcome (counted)

Peri/meno community rows only. One count = one woman reporting one thing she tried. "worked" is her word for it, not proof it works.

| tried | reports | worked | partial | no difference | worse | stopped | unsure | outcome not stated |
|---|---|---|---|---|---|---|---|---|
| hrt | 100 | 32 | 19 | 26 | 3 | 3 | 8 | 9 |
| testosterone | 40 | 23 | 5 | 4 | 1 | 2 | 2 | 3 |
| iron | 29 | 11 | 7 | 4 | 0 | 0 | 0 | 7 |
| exercise | 18 | 2 | 4 | 10 | 2 | 0 | 0 | 0 |
| b12 | 18 | 6 | 2 | 2 | 0 | 0 | 2 | 6 |
| vitamin_d | 15 | 0 | 2 | 1 | 0 | 1 | 1 | 10 |
| diet_change | 10 | 2 | 4 | 4 | 0 | 0 | 0 | 0 |
| magnesium | 10 | 3 | 2 | 0 | 0 | 0 | 0 | 5 |
| birth_control | 9 | 5 | 1 | 1 | 0 | 1 | 1 | 0 |
| progesterone | 8 | 0 | 0 | 2 | 4 | 0 | 0 | 2 |
| nmn | 8 | 6 | 0 | 0 | 0 | 0 | 2 | 0 |
| coffee_energy_drinks | 7 | 2 | 0 | 2 | 1 | 1 | 0 | 1 |
| creatine | 6 | 2 | 1 | 0 | 0 | 0 | 0 | 3 |
| supplements_general | 6 | 0 | 1 | 4 | 0 | 1 | 0 | 0 |
| more_sleep | 6 | 0 | 0 | 4 | 0 | 0 | 0 | 2 |
| nr_or_nad | 6 | 3 | 0 | 1 | 0 | 0 | 0 | 2 |
| adhd_med | 5 | 2 | 0 | 1 | 0 | 1 | 0 | 1 |
| antidepressant | 5 | 2 | 1 | 1 | 0 | 0 | 0 | 1 |
| b_complex | 5 | 1 | 0 | 0 | 0 | 1 | 0 | 3 |
| multivitamin | 4 | 0 | 0 | 1 | 0 | 0 | 1 | 2 |
| glp1 | 4 | 3 | 0 | 0 | 1 | 0 | 0 | 0 |
| pacing | 3 | 1 | 1 | 0 | 0 | 0 | 0 | 1 |
| iv_or_shots | 3 | 1 | 0 | 0 | 0 | 0 | 1 | 1 |
| peptides | 3 | 1 | 0 | 2 | 0 | 0 | 0 | 0 |
| l_theanine | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| thyroid_med | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| cpap | 2 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| melatonin | 2 | 0 | 1 | 0 | 0 | 0 | 0 | 1 |
| maca | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| menopause_blend | 2 | 1 | 0 | 0 | 0 | 0 | 1 | 0 |
| collagen | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| cannabis | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| dhea | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| saffron | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| doctor_visit | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| otc_meds | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 |
| beet_chews | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| geritol | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| primal_queen | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| sleep_aid | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| holistic_drops | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| ashwagandha | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |

NMN-side rows (r/NMN, r/Supplements, r/Biohackers, GLP-1 and fertility subs; gender mostly not stated):

| tried | reports | worked | partial | no difference | worse | stopped | unsure | outcome not stated |
|---|---|---|---|---|---|---|---|---|
| nmn | 64 | 30 | 5 | 2 | 12 | 6 | 4 | 5 |
| iv_or_shots | 12 | 6 | 1 | 1 | 0 | 0 | 4 | 0 |
| nr_or_nad | 8 | 8 | 0 | 0 | 0 | 0 | 0 | 0 |
| hrt | 8 | 4 | 0 | 0 | 1 | 0 | 0 | 3 |
| tmg | 3 | 0 | 0 | 0 | 1 | 0 | 0 | 2 |
| glp1 | 3 | 1 | 0 | 0 | 2 | 0 | 0 | 0 |
| coffee_energy_drinks | 2 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
| dhea | 2 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| adhd_med | 2 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| magnesium | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| diet_change | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |
| more_sleep | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 |

`burned = yes` (says she tried everything / nothing works / wasted money): 12 rows, 9 of them in peri/meno communities. Examples: "stories that revolve around fixing" (C-0101) · "tried everything under the sun" (C-0104) · "I am losing everything to Peri" (C-0163) · "tried literally everything" (C-0179) · "every supplement in the book and none of them really moved the needle" (C-0210) · "Have literally tried everything" (C-0267) · "Money back now!" (C-0351) · "Regret ever taking this supplement" (C-0371) · "I too thought I’d found the wonder drug. Always seems too good to be true" (C-0387) · "I tried every supplement under the sun to no avail" (C-0496) · "permanently exhausted have tried all sorts but nothing seems to help" (C-0536) · "I feel like I've consumed all the BS and tried it all" (C-0645)

Objection tags (all rows / peri-meno community rows): side_effects 39/6; no_effect 17/7; hype_or_influencer_scam 11/8; price 10/7; takes_too_long 8/6; wears_off 8/6; fake_or_underdosed 7/0; needs_tmg_or_stack 6/0; safety_cancer_fear 4/2; purity_or_lab_testing 4/2; hrt_is_the_real_fix 3/1; fda_or_legal_status 3/2; too_many_pills 2/2; sick_of_miracle_fix_stories 1/1; made_in_china 1/0; interacts_with_meds_or_hrt 1/1; insomnia_from_it 1/0.


## (g) Concrete trigger moments (quote + URL)

79 rows carry a `trigger` tag. The clearest:

1. [couldnt_remember_which_button_hangs_up_the_office_phone | peri_community_unstated] "It got so bad for me that I couldn’t remember what button to push to hang up the phone. This is a land line at my office by the way. HRT helped a lot, but I still have varying levels of struggle. I read somewhere that our brains are doing a total remodel, so I try to go easy on myself..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19rhk07u8udvo/ (C-0119; VERBATIM)
2. [put_on_performance_improvement_plan_nearly_lost_job | adhd;peri_community_unstated] "Yes, I had to take six weeks medical leave, was put on a performance improvement plan, and nearly lost my job. I’ve literally never had this sort of level of problems before, and I’ve got pretty gnarly ADHD that I had managed well before. I went from the rockstar that everyone leaned on to being an..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19rhs95mce7k4/ (C-0132; VERBATIM)
3. [on_unpaid_fmla_cant_work_3_to_5_days_a_month | perimenopause_stated;career_professional] "Peri is ruining my career. This is mostly a rant. TL;DR. I’m 43. have all the normal peri symptoms. I FINALLY have an appointment to get HRT at the end of the month. I’m 2 years post hysterectomy. Perimenopause is ruining my career. I am a single workaholic who has been in the same industry for 20+ years. It feels like as soon as I hit 40, I hit a wall. I..." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/ (C-0142; VERBATIM)
4. [took_3_months_off_work_on_short_term_disability | peri_community_unstated] "I had to take 3 months off work, take short term disability until I was able to function, and I barely did until I was able to dial in the HRT. I went to so many doctors with no help until my friends told me it was Peri and got me to a doctor who started me on..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19ri06gi1gdkw/ (C-0124; VERBATIM)
5. [missed_promotion_and_had_to_step_back | career_professional;peri_community_unstated] "Yes, I’m 46 and I basically couldn’t function for several months earlier this year until I got HRT. The brain fog was debilitating. My energy levels tanked. I had zero motivation. I have a Ph.D and work a really demanding job. I should have been promoted again this year but instead I have had..." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nrr6so7/ (C-0146; VERBATIM)
6. [sat_at_desk_with_deadlines_unable_to_think | peri_community_unstated] "I remember sitting at my desk with looming deadlines wondering what the hell happened to my brain. I just could not think properly. I struggled so hard and seriously wondered if I'm burnt out and how I was going to support myself for the rest of my life with..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19rhsy3hgq8jm/ (C-0127; VERBATIM)
7. [kept_forgetting_common_words_while_talking_to_clients | peri_community_unstated] "My continuously forgetting words I use often (while making a living talking to people and writing emails) is what finally got me to try hrt. I'm sorry you're dealing with this, and as someone who takes pride in her career, I totally get the embarrassment. 🫂" — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nrqrhgo/ (C-0145; VERBATIM)
8. [took_fmla_for_a_breakdown | peri_community_unstated] "1000 times this. This was me earlier this year - FMLA for a peri-exacerbated menty B. First time ever. I have white-knuckled everything in my life before this.   WHY DID NO ONE TELL ME? Oh. Because I have no female mentors in my career. Because my male leadership had no idea this..." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nrr1g7z/ (C-0147; VERBATIM)
9. [took_fmla_for_6_weeks | peri_community_unstated] "...it was the best thing I ever did. My career has recovered, in the sense that I haven’t lost my job, but my inner hustler has died. I just don’t care as much anymore. My brain fog won’t let me, so I just have to laugh at it at this point and do the best I can for as long as I can. My ego is completely gone." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nrrr1jm/ (C-0152; VERBATIM)
10. [told_boss_i_wanted_to_resign_now_on_fmla | peri_meno_community_unstated] "I don't know. I'm the same age and I'm on FMLA right now because I told my boss that I wanted to resign, and they were fine with that, but also said they'd be willing to approve FMLA for me if I wanted to make sure resigning was actually the right decision." — https://www.dcurbanmom.com/jforum/posts/list/1331704.page#32371245 (C-0637; VERBATIM)
11. [child_asked_why_im_so_tired_at_dinner_time | working_mom;athlete_or_gym;peri_meno_community_unstated] "...to wake up early for work and and still be up for socializing with friends and hours of driving kid around. Have a child in middle school who is wondering why I am so tired starting at around dinner time on and it's not ordinary tired but sheer exhaustion. I do go to the gym around 5 times a week and eat healthy. Not underweight or overweight,..." — https://www.dcurbanmom.com/jforum/posts/list/1318657.page#31850726 (C-0422; VERBATIM)
12. [teen_kids_voice_disapproval_of_my_exhaustion | status not stated] "+1. Mine are teens and using their big teen words to express their frustration and disapproval of my exhaustion." — https://www.dcurbanmom.com/jforum/posts/list/1329305.page#32271093 (C-0453; VERBATIM)
13. [browsing_a_bookstore_wore_me_out | peri_meno_community_unstated] "...I wake up feeling like I’ve been run over by a truck. Outings are exhausting and just browsing around a bookstore today wore me out. I’m 48 but feel like I’m 90. Just feel so sluggish all the time and energy is depleted. I know sleep would help but can’t seem to in part due to my anxiety and thoughts won’t turn off. It’s a vicious cycle...." — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1462946292380586/ (C-0513; VERBATIM)
14. [totally_fatigued_by_2pm_when_family_comes_home | athlete_or_gym;working_mom;peri_meno_community_unstated] "...go to bed early (845pm). I’ve lived the same way for decades, but suddenly this year I’m totally fatigued by 2pm, and the afternoons and evenings I’m just zapped of energy, I’m moody, and all the other symptoms. But this is when I’m with my family after work/school daily. So it would be unfair to just check out and hide every day...." — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1173242298017655/ (C-0559; VERBATIM)
15. [off_work_because_fatigue_hit_performance;needed_to_rest_after_vacuuming_the_couch | under_38;suspects_peri;adhd;no_kids_career;athlete_or_gym] "...one around to maintain the household (I have no kids) and it's still a mess because I need to rest after vacuuming the couch...." — https://www.reddit.com/r/Perimenopause/comments/1qj4hde/ (C-0200; VERBATIM)
16. [had_to_nap_after_a_20_minute_dog_walk | peri_community_unstated] "...made the real difference was testosterone.   I was always pretty fit and I had gotten to the point where walking my dog for 20-30 min meant I'd have to come home an take a nap. I really thought I was seriously ill...." — https://www.reddit.com/r/Perimenopause/comments/1qj4hde/comment/o0x1fsq/ (C-0205; VERBATIM)
17. [got_tired_after_rolling_paint_on_one_wall | peri_community_unstated] "This has been me for the past 4 years. I have feel likeI get 15 minutes of energy in an hour. I’m currently sitting on the floor of an empty rental unit I need to finish painting so I can get it rented out, looking at my phone because I got tired after rolling paint on one wall 🙃" — https://www.reddit.com/r/Perimenopause/comments/1tod8q4/comment/oo1alfl/ (C-0084; VERBATIM)
18. [too_tired_to_cook_dinner_after_work_and_kids | working_mom;peri_community_unstated] "...game with 6 year olds later I’m ready to lay down with a heating pad on my shoulder blades and feeling too tired to cook dinner. Is this a normal daily crash for a middle-aged otherwise healthy woman?" — https://www.reddit.com/r/Perimenopause/comments/1n9g5i1/ (C-0001; VERBATIM)
19. [called_in_sick_from_exhaustion | working_mom;peri_community_unstated] "Yes. I didn’t even make it to work today. Called in sick, not because I’m sick, but because I’m exhausted. Took a nap and worked out...." — https://www.reddit.com/r/Perimenopause/comments/1n9g5i1/comment/ncmnsde/ (C-0003; VERBATIM)
20. [woke_up_in_tears_because_had_to_go_back_to_work | peri_community_unstated] "Ugh, I woke up in tears this morning cause I had to go back to work.   I sat for 3 glorious days doing nothing and reality has slapped me hard that I didnt wake up rich and could quit my job!" — https://www.reddit.com/r/Perimenopause/comments/1tod8q4/comment/oo1hxss/ (C-0093; VERBATIM)
21. [cried_because_just_wanted_to_lie_in_bed_and_sleep | peri_community_unstated] "I started crying earlier bc I just want to lay in bed and sleep. I can’t function. I took a walk yesterday and I felt like a zombie. I was in a daze, like a dream state of exhaustion" — https://www.reddit.com/r/Perimenopause/comments/1up11jr/comment/ovwhx5u/ (C-0046; VERBATIM)
22. [cant_run_5_minutes_used_to_run_half_marathons | athlete_or_gym;peri_community_unstated] "...dose of estrogen. .25 and progesterone. My vit B and D, and iron are all above normal ranges. I used to run half marathons and now I can’t run 5 minutes. I’m just constantly exhausted. Sleep is so so. Not off enough to wake up tired like this. All my blood work is fine. Unsure if I should go up on estrogen, add testosterone, or accept this is just a..." — https://www.reddit.com/r/Perimenopause/comments/1y6ef8l/ (C-0223; VERBATIM)
23. [tired_from_walking_to_the_grocery_store_used_to_bike_50_miles | athlete_or_gym;peri_community_unstated] "I've been trying to explain to my doctors that two years ago, a 40 or 50 mile bike ride was the thing I did for fun before I went out and had fun at night and now I am tired from walking to the grocery store, but I think they think I'm exaggerating or something? My ferritin and D and B12 and thyroid are all fine...." — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/comment/19rw349333w3o/ (C-0266; VERBATIM)
24. [broke_down_in_doctors_appointment_and_was_told_to_see_a_counsellor | athlete_or_gym;peri_community_unstated] "Same here. T cream helped mariginally but not much. Have literally tried everything. I broke down in my drs appt talking about how I'd gone from being a competitive strength athlete to needing breaks weeding the garden, and he suggested i just see a counsellor, because all of my labs were 'fine'. There is no help" — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/comment/19rwjjmf6hqv5/ (C-0267; VERBATIM)
25. [husband_says_im_just_out_of_shape | peri_community_unstated] "...days/wk. I spend most of my life feeling like I have the flu (exhaustion, muscle fatigue, nausea, anxiety). He keeps telling me I'm just out of shape. I want to punch him. BTW, I did go on estrogen a few weeks ago, and the only benefit I've experienced is no more night sweats. Thank you for letting me rant. I'm so frustrated." — https://www.reddit.com/r/Perimenopause/comments/1nyvxd0/ (C-0165; VERBATIM)
26. [doctor_said_labs_normal_with_ferritin_below_10 | anemia_low_ferritin;peri_community_unstated] "My ferritin is below 10 and my doctor told me my labs looked normal. SMH" — https://www.reddit.com/r/Perimenopause/comments/1y6ef8l/comment/19t9gxmb6kphg/ (C-0232; VERBATIM)
27. [doctor_said_everything_is_normal_and_that_was_it | peri_community_unstated] "What did you do for your ferritin? I just had bloodwork and mine is at 32 and the doctor just said everything is normal and that was it. I’ve been complaining to them about fatigue for over a year. I just started with estrogen patch about 2 weeks ago." — https://www.reddit.com/r/Perimenopause/comments/1p5kxk7/comment/nql95t9/ (C-0219; VERBATIM)
28. [on_4th_doctor_who_laughs_at_hrt | peri_community_unstated] "I am losing everything to Peri and on my 4th doctor who laughs at HRT. I don't know what to do anymore. It's crazy what this has done to my brain. Im losing my business, I have no relationship with my family anymore, and I can only sleep 4 hours at a time. Christmas is ruined, I..." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nruz37i/ (C-0163; VERBATIM)
29. [searched_crashing_fatigue_and_results_all_said_perimenopause | peri_meno_community_unstated] "This is what lead me to search “crashing fatigue” as would just come up on me and I would have no strength/alertness and extreme need to sleep. The search results were pages on pages that said “menopause and perimenopause.” Didn’t fix it, but seeing results at least let me..." — https://www.dcurbanmom.com/jforum/posts/list/1224868.page#28382009 (C-0415; VERBATIM)
30. [felt_like_calling_in_sick_afraid_i_couldnt_make_the_long_drive | peri_meno_community_unstated] "I’ve started having hot flashes and other symptoms—most fatigue and weird mood shifts— and recently felt like calling in sick just because I felt so off and afraid I couldn’t make the long drive. Has anyone out there had to call in sick or take leave to get through some of this?" — https://www.dcurbanmom.com/jforum/posts/list/1331534.page#32364133 (C-0432; VERBATIM)
31. [saw_a_social_media_post_suggesting_nad | peri_community_unstated] "...tired. I work out and eat adequately but I can’t seem to shake off this tiredness feeling. There was post on social media that suggested NAD+. What supplements are these ? Thank you." — https://www.reddit.com/r/Perimenopause/comments/1hkfgl4/ (C-0286; VERBATIM)
32. [fatigue_started_after_starting_tirzepatide | glp1_user;over_60;thyroid_condition] "Just ordered Nad+ because I'm 62 yo F and my batteries ran out after starting tirzepitide in March.   The fatigue has been unreal.  I'm on hrt and had my labs done and my doctor uped my thyroid Armour  with 50 mcg of levothyroxine.   I can at least stay awake now...." — https://www.reddit.com/r/USPeptides/comments/1uou4ca/no_stupid_questions_weekly_beginner_thread_ask/ow4gg1v/ (C-0617; VERBATIM)
33. [went_to_doctor_with_fatigue_at_39_told_it_was_perimenopause | u38_or_near;physician] "At 39 I went to my doctor with fatigue and was told it was perimenopause. Perimenopause is not an excuse to avoid evaluating symptoms in women" — https://x.com/ncrawfordmd/status/2072681704712446095 (C-0584; SNIPPET)

Pattern in the tags (not a claim about all women): work breaking down (sick days, FMLA/medical leave, PIP, reduced hours, quitting) 33 rows; a doctor saying labs are normal or dismissing it 16; an ordinary task that suddenly wiped her out (walk, vacuuming, painting a wall, bookstore, groceries) 16; a child or husband commenting on her tiredness 6; seeing NMN/NAD suggested somewhere (social post, newsletter) 2.


## (h) Authorities they name (counted, with a trust or distrust quote)

Mentions counted on raw text (items containing the name). "Community" = raw peri/meno community corpus (1349 items); "NMN side" = r/NMN, r/Supplements, r/Biohackers threads fetched (274 items).

| authority | community items | NMN-side items |
|---|---|---|
| "my doctor / my dr / my doc" | 44 | 4 |
| ob-gyn / gyno / gynecologist | 28 | 2 |
| PCP / GP / primary care | 13 | 1 |
| endocrinologist | 3 | 0 |
| hematologist | 1 | 1 |
| functional / naturopath / integrative | 5 | 1 |
| menopause specialist / Menopause Society / NAMS | 14 | 0 |
| telehealth (Midi, Alloy, Winona, Evernow, Gennev) | 4 | 1 |
| r/Menopause or Perimenopause wiki | 9 | 0 |
| Dr Mary Claire Haver | 1 | 1 |
| Dr Louise Newson | 1 | 0 |
| Dr Vonda Wright | 0 | 1 |
| Dr Jen Gunter | 0 | 0 |
| Dr Kelly Casperson | 0 | 0 |
| Stacy Sims | 0 | 0 |
| Andrew Huberman | 1 | 0 |
| David Sinclair | 0 | 3 |
| Peter Attia | 0 | 1 |
| Brad Stanfield | 0 | 1 |
| Charles Brenner | 0 | 0 |
| therapist / psychiatrist | 12 | 1 |
| friend / sister / coworker told me | 21 | 3 |
| TikTok / Instagram / YouTube / podcast / social media | 10 | 4 |
| ChatGPT / AI | 11 | 0 |

`authority` column (tagged only where she says she trusts or relies on it): doctor 9; reddit_peers 3; dr_david_sinclair 3; obgyn 2; dr_mary_claire_haver 2; athletic_nutrition_retailer 2; dr_louise_newson 2; own_reading_of_bloodwork_trends 1; telehealth 1; hematologist 1; friend 1; psychiatrist 1; menopause_wiki 1; perimenopause_doctor 1; top_hospital_obgyn 1; facebook_group_iron_protocol 1; menopause_society_practitioner 1; iv_therapy_clinic 1; menopause_doctor 1; coworker 1; social_media_post 1; huberman_lab_podcast 1; gynecologist 1; dr_vonda_wright 1; dr_barbara_taylor 1; third_party_testing 1; youtube_science_reviewer 1; peter_attia 1; brad_stanfield 1; matt_kaeberlein 1; google_search 1; functional_medicine_doctor 1; nurse 1; friend_who_is_a_doctor 1; neuropsychologist 1; therapist 1.

Trust / distrust in their words:

- [dr_mary_claire_haver;menopause_wiki] "Get him to read Dr Mary Claire Haver's book, and point out the specific symptoms of perimenopause that you are having. And/or make him read the wiki (menopausewiki.ca)...." — https://www.reddit.com/r/Perimenopause/comments/1nyvxd0/comment/nhxoqmz/ (C-0178; VERBATIM)
- [dr_mary_claire_haver;dr_vonda_wright;dr_barbara_taylor] "...on taking HRT and when to stop has changed drastically. Please watch some youtube videos by Dr. Mary Claire Haver, Dr. Vonda Wright or Dr. Barbara Taylor...." — https://www.reddit.com/r/NMN/comments/1cwmmcj/comment/lgvae4l/ (C-0361; VERBATIM)
- [dr_louise_newson] "you should consider hrt you can start that at ant age, my mum has been on it for over 40 years and she's in her 70's .. iv been on hrt for 5 years and not a chance am i coming off it. Its posdible your issues are hormone related...." — https://www.reddit.com/r/NMN/comments/1cwmmcj/comment/l50qouy/ (C-0358; VERBATIM)
- [dr_louise_newson] "...haven't listened to Dr Louise Newsomes podcasts on menopause i can highly recommend this is what i did and went marching back to the doctors and asked them to te..." — https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1462946292380586/ (C-0515; VERBATIM)
- [reddit_peers] "r/trt_females   lots of info there, and in their wiki.   i have been on it for 6 months and very happy with the results: improved energy, libido, and fitness recovery." — https://www.reddit.com/r/Perimenopause/comments/1wxsksz/comment/pdxkng1/ (C-0187; VERBATIM)
- [menopause_society_practitioner] "Testosterone is the JAM. I actually started it first. I truly could not believe what a difference it made. Game changer within days! Find someone else. See if there is a practitioner in your area listed through the menopause society." — https://www.reddit.com/r/Perimenopause/comments/1qj4hde/comment/o0xptby/ (C-0207; VERBATIM)
- [menopause_doctor;reddit_peers] "...levels. Is there anything else worth trying? I exercise daily (walking and yoga) and eat enough protein but still can't get rid of this persistent fatigue. (P.S.: I am 54 and still bleeding semi-regularly)" — https://www.reddit.com/r/Perimenopause/comments/1ltxr3a/ (C-0238; VERBATIM)
- [reddit_peers] "Why do I feel like everyone on here are my people, but literally not one of my friends is this way? Everyone is still thriving with ambition, energy and creativity, and I have none whatsoever!" — https://www.reddit.com/r/Perimenopause/comments/1tod8q4/comment/oo63mji/ (C-0095; VERBATIM)
- [friend] "...to function, and I barely did until I was able to dial in the HRT. I went to so many doctors with no help until my friends told me it was Peri and got me to a doctor who started me on progesterone..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19ri06gi1gdkw/ (C-0124; VERBATIM)
- [huberman_lab_podcast] "...is through an IV drip or injection. All the liquid or supplement tablet forms are apparently a waste of money. Huberman Labs podcast has had a couple people on to talk about peptides. His podcast episodes are long but the guests are very good" — https://www.reddit.com/r/Perimenopause/comments/1hkfgl4/comment/m3e1j3v/ (C-0289; VERBATIM)
- [dr_david_sinclair] "I think Dr. David Sinclair mentioned this type of thing happening to older women who tried NMN." — https://www.reddit.com/r/Biohackers/comments/w0vz2f/comment/ighoemt/ (C-0310; VERBATIM)
- [dr_david_sinclair] "...bought some NMN, was about to start but then picked up David Sinclair's book and within it is a rather (I thought) childish and smirky passage about this very topic. My periods were a trial and a tribulation to me and one of my happiest days was the day they ended...." — https://www.reddit.com/r/NMN/comments/1azt4yf/comment/ksdheje/ (C-0347; VERBATIM)
- [peter_attia;brad_stanfield;matt_kaeberlein] "Other folks that I like and listen to - like Peter Attia and Brad Stanfield and Matt Kaeberlien - consistently say the evidence for NMN’s impact on health and longevity is practically non-existent. I take it not because of the science but because of how..." — https://www.reddit.com/r/NMN/comments/16rv6zl/comment/k29dmqf/ (C-0378; VERBATIM)
- [friend_who_is_a_doctor] "...One thing that has helped me is a supplement called NMN (nicotinamide mononucleotide). A good friend of mine who's a doctor recommended it to me, he takes it as an anti-aging supplement. I get the Maac10 brand from Amazon in 125mg...." — https://www.reddit.com/r/Ovariancancer/comments/1yo9a7u/42f_forced_into_surgical_menopause_after_ovarian/19udgv4s83ghu/ (C-0598; VERBATIM)
- [athletic_nutrition_retailer] "...supply company sent a newsletter saying it helped athletes over 40. That's it, that's all it said. Ok, I'll bite. I'm always looking for ways to continue to do what I love to do, which is trail running and gravel biking, without getting injured. So, after a week my dry eyes have..." — https://www.reddit.com/r/Menopause/comments/115n3gg/ (C-0276; VERBATIM)
- [third_party_testing] "Are you taking NMN and TMG by Renue by Science or Donotage? Both these companies are 3rd party tested. If it's not from 1 one of these 2 companies ,I would reconsider...." — https://www.reddit.com/r/NMN/comments/1kvyfva/comment/muj3eny/ (C-0367; VERBATIM)
- [facebook_group_iron_protocol] "I used to have ferritin < 30. I followed the "iron protocol" in the iron protocol group on Facebook and got my ferritin above 100. My NP was totally going to give me an infusion, but when we saw my current ferritin levels, we didn't see a reason to.   I am oddly more fatigued..." — https://www.reddit.com/r/Perimenopause/comments/1qj4hde/comment/o0w990b/ (C-0202; VERBATIM)
- [functional_medicine_doctor] "There are so many things that could contribute to this. I know how hard it can be. I'd really recommend looking into an integrative or functional medicine doctor who specializes in women's health...." — https://www.dcurbanmom.com/jforum/posts/list/1342072.page#32778723 (C-0475; VERBATIM)
- [doctor] "...to work sometimes, not always. Should I just ask my doctor for some HRT, she loves to dispense pills LOL. She's a pill pusher." — https://www.reddit.com/r/Supplements/comments/1lhx1hy/thinking_about_trying_an_nmn_supplement_anyone/p4gjwmr/ (C-0603; VERBATIM)
- [therapist] "...ADHD crap and now I don’t know what’s real and what’s for clicks. Same for perimenopause stuff. That being said, my therapist suggested some of my challenges might be peri related so I started HRT...." — https://www.dcurbanmom.com/jforum/posts/list/1345621.page#32919115 (C-0655; VERBATIM)
- [social_media_post] "...am always tired. I work out and eat adequately but I can’t seem to shake off this tiredness feeling. There was post on social media that suggested NAD+. What supplements are these ? Thank you." — https://www.reddit.com/r/Perimenopause/comments/1hkfgl4/ (C-0286; VERBATIM)

Distrust runs the other way too: `dismissed_by_doctor` 19 rows, `bloodwork_normal` 28 rows, `doctors_dont_get_it` 15 rows, `hype_or_influencer_scam` objection 11 rows.


## (i) Emotional states against the sec/6 list

Tagged only where the emotion is explicit in the words (107 of 656 rows). Zero means not seen as an explicit statement, not that it is absent.

| state (sec/6) | all rows | peri/meno community rows | example |
|---|---|---|---|
| shame | 10 | 10 | "a lump of panic and exhaustion" (C-0094) |
| guilt | 1 | 1 | "I count down the minutes until" (C-0092) |
| apathy | 12 | 12 | "not sure I will ever feel well again" (C-0008) |
| grief | 17 | 17 | "I definitely peaked at 33" (C-0009) |
| fear | 21 | 19 | "too tired to check the mail" (C-0032) |
| desire | 1 | 0 | — |
| anger | 39 | 35 | "Nothing prepared me for this" (C-0034) |
| pride | 0 | 0 | — |
| courage | 2 | 2 | "We are not broken. We are metamorphosing." (C-0086) |
| neutrality | 0 | 0 | — |
| willingness | 1 | 1 | "busy, messy, stressful, ever-changing life" (C-0484) |
| acceptance | 5 | 5 | "We're not machines!" (C-0164) |
| relief (added) | 3 | 3 | "I feel like a new woman" (C-0140) |
| overwhelm (added) | 1 | 1 | — |

## (j) Their phrases (metaphors and labels)

Recurring labels, counted on the raw community corpus (1349 items). ★ = seen in 3 or more separate posts/comments.

| label | items | |
|---|---|---|
| exhausted | 116 | ★ |
| brain fog | 65 | ★ |
| tired all the time / always tired | 40 | ★ |
| nap(s) | 30 | ★ |
| heavy (legs, limbs, body) | 25 | ★ |
| no energy / zero energy | 21 | ★ |
| debilitating | 18 | ★ |
| crash / crashing | 18 | ★ |
| couch | 18 | ★ |
| can't function / nonfunctional | 13 | ★ |
| burnout / burnt out | 13 | ★ |
| rage | 12 | ★ |
| not myself / feel like myself | 11 | ★ |
| drained | 10 | ★ |
| zombie | 6 | ★ |
| wiped / wiped out | 6 | ★ |
| like the flu | 6 | ★ |
| push through / power through | 6 | ★ |
| zero / no motivation | 5 | ★ |
| dragging | 5 | ★ |
| nobody warned / told us | 5 | ★ |
| hit by / run over by a truck or bus | 4 | ★ |
| lethargic | 4 | ★ |
| lazy (afraid of being / called) | 3 | ★ |
| depleted | 3 | ★ |
| losing my mind | 3 | ★ |
| tired of being tired | 3 | ★ |
| bone tired / bone-deep | 3 | ★ |
| white-knuckle | 3 | ★ |
| survival mode / barely surviving | 3 | ★ |
| want to be left alone | 3 | ★ |
| hit a wall | 2 |  |
| feel 80 / 90 / old | 2 |  |
| shell of | 2 |  |
| bed rot | 1 |  |
| running on empty / fumes | 1 |  |
| gaslit | 1 |  |
| sloth | 1 |  |
| comatose | 1 |  |
| suck it up | 0 |  |

Verbatim short phrases from peri/meno community rows (230 listed of 397 collected; ★ = contains a label seen 3+ times above). Each is an exact substring of the row quoted.

- ★ "Is this a normal daily crash" (C-0001)
- "husbands try but it" (C-0002)
- "every day I feel like I'm fighting for energy" (C-0004)
- "3 times more tired" (C-0004)
- "having never been middle aged before" (C-0005)
- "not sure I will ever feel well again" (C-0008)
- "I definitely peaked at 33" (C-0009)
- "had never heard the word perimenopause" (C-0009)
- "I'm comatose!" (C-0011)
- "so tired all the damn time" (C-0012)
- "I'm tired, boss." (C-0013)
- "wreak havoc on my life" (C-0013)
- "I feel like I need a brain transplant" (C-0014)
- ★ "That mid-day (3-6) crash is real" (C-0014)
- "starting to feel narcoleptic" (C-0014)
- "Not necessarily sleepy" (C-0016)
- "the fatigue that never seems to relent" (C-0017)
- "lost at least 30% of my regular productivity" (C-0017)
- ★ "I was a walking zombie" (C-0019)
- ★ "surviving on power naps" (C-0020)
- "energy only to do the bare minimum" (C-0022)
- ★ "Exhausted from the moment I get out of bed" (C-0023)
- "The fatigue is a nightmare" (C-0024)
- "I want to get back in bed afterwards" (C-0026)
- "a life changer" (C-0031)
- ★ "hit by a bus" (C-0031)
- "too tired to check the mail" (C-0032)
- "did not imagine being this tired at 40" (C-0032)
- "find some semblance of peace" (C-0033)
- "Nothing prepared me for this" (C-0034)
- "this level of tired is normal" (C-0038)
- ★ "debilitating fatigue" (C-0039)
- "this peri hellscape" (C-0042)
- "my headspace has checked out" (C-0044)
- ★ "zero energy" (C-0045)
- ★ "I felt like a zombie" (C-0046)
- ★ "a dream state of exhaustion" (C-0046)
- "I can barely work" (C-0047)
- ★ "so tired all the time" (C-0048)
- ★ "in a zombie state" (C-0049)
- "kicked me in the face" (C-0050)
- "I feel like a sickly Victorian child" (C-0051)
- "I used to have so much energy" (C-0051)
- "I feel AMAZING compared to before" (C-0052)
- ★ "I nap a lot" (C-0053)
- "obnoxious gym addict" (C-0054)
- "felt like I could have slept 14 more" (C-0054)
- ★ "no-nap-ever machine" (C-0055)
- ★ "both exhausted and wired" (C-0057)
- "bone-crushing fatigue" (C-0058)
- ★ "wiped out for years" (C-0059)
- "Why am I so tired?!" (C-0060)
- "crushing fatigue" (C-0062)
- ★ "down right lethargic" (C-0063)
- ★ "could sleep all day if left alone" (C-0063)
- "You deserve to be heard." (C-0065)
- "This horrendous fatigue" (C-0067)
- "waiting until your house is fully engulfed in flames before calling the fire department" (C-0069)
- "but my god the fatigue" (C-0072)
- "the persistent desire to go back to bed" (C-0073)
- "Hate this for us." (C-0074)
- ★ "I lost the whole summer to lethargy" (C-0075)
- "hiking with my dog for miles" (C-0077)
- "All I want to do is bed rot" (C-0078)
- "panicking about all the things I should be doing" (C-0078)
- "zero interest or patience for anything" (C-0079)
- "I'm pushing so hard but I'm just so done" (C-0080)
- ★ "couch rot" (C-0083)
- "15 minutes of energy in an hour" (C-0084)
- "We are not broken. We are metamorphosing." (C-0086)
- "I call them "dog days"" (C-0088)
- "like the hunger games out there" (C-0089)
- ★ "I feel depleted" (C-0090)
- "the fatigue is insane" (C-0091)
- "I wake up tired" (C-0091)
- "I count down the minutes until" (C-0092)
- "didnt wake up rich" (C-0093)
- ★ "a lump of panic and exhaustion" (C-0094)
- ★ "just lazy or broken" (C-0094)
- "everyone on here are my people" (C-0095)
- "never have energy again" (C-0096)
- ★ "I have absolutely no energy ever" (C-0096)
- "I get tired of even thinking about what to make to eat" (C-0098)
- "Alas I am poor." (C-0099)
- ★ "I'm glued to the couch" (C-0100)
- "stories that revolve around fixing" (C-0101)
- "It’s scary as hell" (C-0103)
- "tried everything under the sun" (C-0104)
- "gave me my life back" (C-0105)
- "Same, girl. Same." (C-0106)
- "I could sleep all day, every day" (C-0109)
- "besides being a middle-aged woman" (C-0110)
- "kept me in bed eighteen hours each day" (C-0111)
- ★ "hit by a truck" (C-0112)
- "function like this" (C-0114)
- "the person people rely on to figure things out" (C-0116)
- ★ "I assumed it was burnout" (C-0116)
- "barely hanging on at my job" (C-0117)
- "I was crushing it" (C-0117)
- "Younger women need to be warned/prepared." (C-0118)
- "our brains are doing a total remodel" (C-0119)
- "The fatigue is real" (C-0120)
- ★ "so nonfunctional" (C-0121)
- "My life is practically over at this point" (C-0122)
- "words get stuck between my brain and my mouth" (C-0123)
- "what the hell happened to my brain" (C-0127)
- "my brain is on life support" (C-0128)
- "force myself to function" (C-0129)
- "dropped every other ball in my life" (C-0130)
- ★ "I got hit by the peri, burnout, grief bus!" (C-0131)
- "executive-functionless shell" (C-0132)
- "It has cut me off at the knees" (C-0133)
- "a shell of who I was" (C-0133)
- "My brain is a jumbled mess" (C-0137)
- "It's Crippling." (C-0138)
- "failing every single day" (C-0139)
- "I feel like a new woman" (C-0140)
- ★ "feeling a bit like myself again" (C-0141)
- "as soon as I hit 40, I hit a wall" (C-0142)
- ★ "I feel such shame for being unable to push through this" (C-0142)
- "I suddenly woke up stupid" (C-0144)
- "is what finally got me to try hrt" (C-0145)
- ★ "WHY DID NO ONE TELL ME?" (C-0147)
- ★ "I have white-knuckled everything in my life" (C-0147)
- "HRT is the reason I still have a job." (C-0148)
- "too disabled to manage life and a full time job" (C-0151)
- "my inner hustler has died" (C-0152)
- "I check Indeed daily to see if they have posted my job yet" (C-0153)
- "adulting feels so hard" (C-0157)
- "the old me" (C-0158)
- "a god send" (C-0159)
- ★ "bone crippling exhaustion" (C-0162)
- "I am losing everything to Peri" (C-0163)
- "We're not machines!" (C-0164)
- ★ "feeling like I have the flu" (C-0165)
- "I want to punch him" (C-0165)
- "days of trying to recover" (C-0166)
- ★ "The exhaustion never goes away" (C-0168)
- "before I started to feel like I might live" (C-0169)
- "my geriatric phase" (C-0172)
- ★ "a complete zombie" (C-0172)
- "my energy levels are morally neutral" (C-0173)
- "Men get on my nerves." (C-0175)
- ★ "just exhausted and checked out" (C-0177)
- "tried literally everything" (C-0179)
- ★ "return to my old self" (C-0179)
- "It’s not life changing" (C-0180)
- "not in a jittery, caffeinated way" (C-0181)
- "function like a real person without living off caffeine" (C-0190)
- "Mostly still bedridden" (C-0193)
- "Between price and fatigue I gave up." (C-0194)
- "I could fall asleep at my desk" (C-0195)
- "I could barely keep my eyes open by afternoon" (C-0198)
- "I can't stay awake" (C-0200)
- "Coffee and Monsters do not help" (C-0200)
- ★ "gravity was extra heavy" (C-0201)
- "think I'm crazy" (C-0203)
- "I really thought I was seriously ill" (C-0205)
- "it's all within range fml" (C-0206)
- "Game changer within days!" (C-0207)
- "I am tired. Everyday. All day." (C-0208)
- "I cannot start swallowing a bunch of pills" (C-0208)
- "a long list of supplements" (C-0209)
- "every supplement in the book and none of them really moved the needle" (C-0210)
- "missing the forest through the trees" (C-0211)
- "wondering what tf happened" (C-0212)
- ★ "hit by a bus when I wake up" (C-0214)
- "Fix one thing, run into another" (C-0215)
- "Normal bloodwork does not necessarily mean good" (C-0218)
- "I used to run half marathons" (C-0223)
- "a crummy new normal at 48" (C-0223)
- "No one's thriving with a ferritin of 15" (C-0226)
- "fob you off" (C-0227)
- "be on my knees" (C-0228)
- "still can't get rid of this persistent fatigue" (C-0238)
- "how I imagined a tired 85 year old feels" (C-0239)
- "back to square 1" (C-0240)
- "a way out of this misery" (C-0240)
- "too tired to even cry about it" (C-0244)
- "i feel drugged" (C-0244)
- "I feel like I have treacle running through my veins" (C-0245)
- "I spend my weekend horizontal" (C-0246)
- ★ "No energy for living and enjoying my life" (C-0246)
- "wasting my life feeling meh" (C-0247)
- "just trying to survive each day without losing my job" (C-0248)
- ★ "so exhausted I might as well be dead" (C-0250)
- "With what freaking energy?" (C-0251)
- "all fatigue not depression" (C-0252)
- "being pregnant in the 1st trimester or having mono" (C-0253)
- "What is my quality of life here??" (C-0254)
- "such a hard symptom to live with" (C-0259)
- "I feel like a whole different person" (C-0260)
- "Fatigue is wiping me out" (C-0261)
- "the crippling fatigue" (C-0264)
- "they think I'm exaggerating" (C-0266)
- "Have literally tried everything" (C-0267)
- "There is no help" (C-0267)
- "would somehow pay my rent" (C-0268)
- "break up with caffeine" (C-0271)
- "struck by lightning" (C-0273)
- "rearranged all the furniture" (C-0274)
- "I cant keep consuming more caffeine!" (C-0275)
- "Ok, I'll bite" (C-0276)
- "so that I don't think I'm crazy" (C-0276)
- "I trust their selection of products" (C-0278)
- "make something that helps people more expensive and harder to get" (C-0280)
- "a walking,talking pharmacy" (C-0282)
- "I work a stressful job and need to keep up" (C-0283)
- "I can’t seem to shake off this tiredness feeling" (C-0286)
- "I absolutely LOVE Nad+" (C-0287)
- "Game changer for my peri" (C-0288)
- "Be careful to not waste your money" (C-0289)
- "I don’t want to lay down and die after 2 mins" (C-0291)
- "Perimenopause can be so soul crushing" (C-0292)
- "just ended post natal craziness and jumped right into peri" (C-0293)
- "I feel 10 years younger" (C-0294)
- "I get the most relief from my hrt" (C-0295)
- "I’m so desperate to find some help" (C-0297)
- "I honestly can’t tell any difference" (C-0299)
- ★ "I get plenty of sleep but I am always tired" (C-0408)
- ★ "I can't get off the couch much" (C-0411)
- "I miss sleep" (C-0412)
- "I made it my mission to get better sleep in perimenopause" (C-0413)
- ★ "Even a walk is exhausting" (C-0414)
- ★ "crashing fatigue" (C-0415)
- ★ "only other time had the crashing fatigue was in early weeks of pregnancy" (C-0416)
- "I get so tired I just have to stop what I’m doing and lie down" (C-0417)
- "I have found my people" (C-0418)
- ★ "it's not ordinary tired but sheer exhaustion" (C-0422)
- "without totally collapsing" (C-0422)

NMN-side phrases (r/NMN, r/Supplements, r/Biohackers, GLP-1 and fertility subs; 70 listed of 93):

- "They suggest it for literally everything" (C-0301)
- "my joy in life is dance and movement" (C-0302)
- "I have energy but also sleep well" (C-0303)
- "We thought she was just waiting to die" (C-0305)
- "the NMN replaced my afternoon coffee" (C-0306)
- "this is freaking me out a bit" (C-0308)
- "I feel like I’m in uncharted territory here" (C-0308)
- "You're making me want to go on NMN" (C-0309)
- "not the NMN" (C-0311)
- "I sure could use some age reversing" (C-0314)
- "jumped into NMN too fast" (C-0318)
- "the science is still highly debated" (C-0318)
- "it gave me heart palps even at low doses" (C-0320)
- "Life altering. But I wouldn't expect too much early on" (C-0323)
- "I have so much more energy" (C-0324)
- "Very bad insomnia" (C-0326)
- "I usually steer clear of things that boost energy" (C-0330)
- "a subtle increase in energy" (C-0331)
- "just trying to feel human again" (C-0334)
- "I still manage to have every symptom under the sun" (C-0337)
- "I developed serious problems from taking NMN and resveratrol" (C-0340)
- "the spirit is willing but the flesh is most definitely weak" (C-0342)
- "NO WAY do I want mine back" (C-0342)
- "NMN works wonders for me" (C-0343)
- "It would be a deal breaker for me" (C-0346)
- "childish and smirky" (C-0347)
- "Now I feel 10 years younger" (C-0350)
- "Money back now!" (C-0351)
- "This is not the body that I know" (C-0354)
- "I’d love to feel more energetic again" (C-0355)
- "I also no longer have menopause brain fog" (C-0356)
- "You're giving me hope" (C-0357)
- "My country doc at the time was old school" (C-0359)
- "I've been more exhausted than I have been in years" (C-0363)
- "But my skin looks amazing" (C-0363)
- "sell real NMN" (C-0366)
- "the twinkle is back in my eye" (C-0369)
- "super wired anxiety brain" (C-0370)
- "Regret ever taking this supplement" (C-0371)
- "it seems to do basically nothing" (C-0373)
- "conflict of interest declarations" (C-0374)
- "It increases NAD+. Good enough for me." (C-0376)
- "I have my own study!" (C-0377)
- "I take it not because of the science but because of how it makes me feel" (C-0378)
- "I took it religiously for over a year, I felt no real difference" (C-0379)
- "I felt so energized and locked in focus" (C-0382)
- "I still wake up every day like I've had no sleep at all" (C-0382)
- "I live a very busy life and can’t afford to feel this way" (C-0385)
- "I too thought I’d found the wonder drug. Always seems too good to be true" (C-0387)
- "heavy metal filled Chinese bulk powder" (C-0388)
- "These things are so unregulated, you never know what you are getting for sure" (C-0389)
- "just low on energy and kinda foggy in the head" (C-0392)
- "I really don’t want to waste money on stuff that doesn’t do anything" (C-0392)
- "I feel a tremendous difference in my energy and mood" (C-0393)
- "I feel like I'm more awake during the day" (C-0394)
- "It was like a new lease on life... and it went away a week later" (C-0396)
- "Be careful with NMN, it doesn't seem to be like other supplements" (C-0397)
- "Posts like yours are the reason I've not tried NMN" (C-0398)
- "No supplement can beat it" (C-0401)
- "I seem to have a lack of energy lately" (C-0403)
- "Sometimes it can just be a simple deficiency" (C-0406)
- "test don't guess" (C-0407)
- "I just feel exhausted all the time!" (C-0448)
- "Peri menopause and menopause aren’t fun" (C-0449)
- "don’t underestimate perimenopause" (C-0450)
- "Almost all of us are exhausted most of the time" (C-0451)
- "I’m dying to come home to a cooked meal" (C-0452)
- "carrying shopping bags suddenly feels like an Olympic sport" (C-0583)
- "Perimenopause is not an excuse to avoid evaluating symptoms in women" (C-0584)
- "help the ovaries age slower" (C-0587)

## (k) Worldview evidence (sec/3)

Counted on the raw community corpus (1349 items) unless a CSV id is given. A quote shows one woman's view, not the group's.

**Religious — NOT FOUND as a stated belief.** 18 items contain god/pray/church/Christ/bless/faith; read one by one they are figures of speech ("thank god", "my god the fatigue", "bless him"). Two touch real religious life:
- "...everything. I backpacked through Europe twice for months. I went to every concert and event. I was that extrovert that talked to everyone. I was part of every ministry in my church and volunteered for everything. I can't do that anymore. Now I just have two to three friends and we still do stuff but maybe once a month. I help at church when I feel..." — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/ (raw file, not a CSV row; VERBATIM)
- "Sister in Christ, preach...." — https://www.dcurbanmom.com/jforum/posts/list/1325041.page#32103352 (C-0624; VERBATIM)

**Political — NOT FOUND as a party or side.** 5 items contain a political word; none names a party or candidate. What is there:
- "...way from his son / my son being away from his brother. I can’t change the structure around my old career because it was work for the US government that was decimated and my values do not align with those of the new boss.   Finding a new job without a commute is something I can c..." — https://www.reddit.com/r/Perimenopause/comments/1vro3fj/ (raw file, not a CSV row; VERBATIM)
- "Mid life crisis. I’m seeing it everywhere. DC in the past year hasn’t helped." — https://www.dcurbanmom.com/jforum/posts/list/1325041.page#32103364 (C-0625; VERBATIM)
- "...Look at the world around you. Look at what's going on. The cost of living, people struggling to find jobs, AI ruining everything..." — https://www.reddit.com/r/Perimenopause/comments/1vmzvhh/comment/p3dp5p7/ (C-0043; VERBATIM)
- "...my most valuable quality.   If you really want the doctor to listen, you tell them you’re not able to function at work. That gets them sitting up straight and paying attention. Isn’t that hilarious? Capitalism is so fucked..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/ (raw file, not a CSV row; VERBATIM)
- "Yes, I’m feeling that as well. It’s a catch because the struggle is real and so is capitalism." — https://www.dcurbanmom.com/jforum/posts/list/1332023.page#32384707 (C-0643; VERBATIM)
- "...know too much about the FDA ban, but I’ve heard rumors that the ban is because a pharm co wants to do research on a prospective drug using NMN. So, like anything that is cheap to produce, the FDA is all to obliging to make something that helps people more expensive and harder to get so that a private company can benefit" — https://www.reddit.com/r/Menopause/comments/115n3gg/comment/j9be2al/ (C-0280; VERBATIM)

**Social attitudes.** `nobody_warned_us` 6 rows; won't suffer in silence 2; mental load / no support blamed 9; "left alone / culling friendships / tired of fake friendships" 5.
- "...I have white-knuckled everything in my life before this.   WHY DID NO ONE TELL ME? Oh. Because I have no female mentors in my career. Because my male leadership had no idea this was even a thing...." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nrr1g7z/ (C-0147; VERBATIM)
- "Women were expected to suffer in silence back then. No more." — https://www.dcurbanmom.com/jforum/posts/list/1341073.page#32736691 (C-0464; VERBATIM)
- "...early she taught me about how babies are made and puberty, she just NEVER talked to me about menopause. I am honestly not sure she knew the term perimenopause?..." — https://www.dcurbanmom.com/jforum/posts/list/1341073.page#32737128 (C-0468; VERBATIM)
- "Some of this drama seems over the top. One would think this is the first generation going through this phase. I’ll see myself out." — https://www.dcurbanmom.com/jforum/posts/list/1341073.page#32736645 (C-0463; VERBATIM)
- "I’ve been culling my friendships. It amazes me what I put up with. Also just not understanding the whole travel thing." — https://www.dcurbanmom.com/jforum/posts/list/1335278.page#32492488 (C-0456; VERBATIM)
- "...and downs and traumas of life that I have survived so far, I just want to be left alone...." — https://www.dcurbanmom.com/jforum/posts/list/1335278.page#32492315 (C-0454; VERBATIM)
- "Bravo for most misogynistic post of the day! 👏👏👏 No, we’re not falling for your “women are crazy” spiel. Even for women struggling in perimenopause...." — https://www.dcurbanmom.com/jforum/posts/list/1325041.page#32103336 (C-0623; VERBATIM)
- "...It’s not easy to have your body parts stop functioning. Men get ED drugs and testosterone therapy, what is wrong with women also getting help?" — https://www.dcurbanmom.com/jforum/posts/list/1332023.page#32384711 (C-0644; VERBATIM)
- "...say one thing is to prepare yourself mentally for aging by finding role models who are a decade or so ahead of you. See what you like about their lives, about their looks, even, and try to tackle aging like that as best you can...." — https://www.dcurbanmom.com/jforum/posts/list/1265175.page#29734051 (C-0621; VERBATIM)

**Economic attitudes.** Must keep working / can't afford to stop 4 rows; `price` objection 10 rows; raw items mentioning afford/expensive/insurance/out of pocket/rent/bills 18.
- "...days doing nothing and reality has slapped me hard that I didnt wake up rich and could quit my job!" — https://www.reddit.com/r/Perimenopause/comments/1tod8q4/comment/oo1hxss/ (C-0093; VERBATIM)
- "...going on disability. As if that was a realistic option and would somehow pay my rent." — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/comment/19rwu941ea3wg/ (C-0268; VERBATIM)
- "...afford for me to not be in work) and I have basically dropped every other ball in my life...." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19rhr8jnn2pqa/ (C-0130; VERBATIM)
- "...keenly aware of ageism and a 50 year old woman is about as desirable as a bowl of cold mush in the job market...." — https://www.dcurbanmom.com/jforum/posts/list/1329654.page#32285083 (C-0632; VERBATIM)
- "...to find the women my age... The kids have flown the nest. I have a stable job in which I'm BORED AF. It's also pretty vulnerable to AI in the medium-term. I can't imagine spending the next 20 years in this career, but..." — https://www.dcurbanmom.com/jforum/posts/list/1329654.page#32284094 (C-0630; VERBATIM)
- "I would love for someone else to go this for me. Alas I am poor." — https://www.reddit.com/r/Perimenopause/comments/1u8tudr/comment/osbvgzt/ (C-0099; VERBATIM)
- "I am 56. Lost my job this past fall during a massive downsizing. I've been looking intermittently and while my family could certainly use the income with college tuitions on the near horizon, I just don't know that I can go back to the extremely long hours and high pressure...." — https://www.dcurbanmom.com/jforum/posts/list/1329654.page#32286664 (C-0634; VERBATIM)

**Who they roll their eyes at.** Doctors who say the labs are normal (`dismissed_by_doctor` 19 rows, `bloodwork_normal` 28); the menopause sales machine (12 rows); people who say "just exercise"; husbands who don't get it; sellers in the comments (13 seller/affiliate pitches captured in Facebook comment sections, marked incentivised).
- "My ferritin is below 10 and my doctor told me my labs looked normal. SMH" — https://www.reddit.com/r/Perimenopause/comments/1y6ef8l/comment/19t9gxmb6kphg/ (C-0232; VERBATIM)
- "I am losing everything to Peri and on my 4th doctor who laughs at HRT. I don't know what to do anymore. It's crazy what this has done to my brain. Im losing my business, I have no relationship with my family anymore, and I can only sleep 4 hours at a..." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nruz37i/ (C-0163; VERBATIM)
- "I feel like there is a massive drug sales job going on directed at peri/meno GenX women right now disguised as scientific breakthroughs and research. I am getting it from all corners and frankly I am tired..." — https://www.dcurbanmom.com/jforum/posts/list/1332023.page#32383967 (C-0641; VERBATIM)
- "Menopause and peri were not a billion dollar industry like they are now. I mean I am sure there were people selling potions for it even back then but everything is bigger these days. Lots of..." — https://www.dcurbanmom.com/jforum/posts/list/1341073.page#32737390 (C-0470; VERBATIM)
- "...has become some people’s identity/influencers obsession. Too many people trying to monetize it now." — https://www.dcurbanmom.com/jforum/posts/list/1341073.page#32737429 (C-0471; VERBATIM)
- "...you. My news feed is full of adult women ADHD crap and now I don’t know what’s real and what’s for clicks. Same for perimenopause stuff. That being said, my therapist suggested some of my challenges might be peri related so..." — https://www.dcurbanmom.com/jforum/posts/list/1345621.page#32919115 (C-0655; VERBATIM)
- "+1000. I feel like I've consumed all the BS and tried it all. But at the end of the day, I feel better when I get back to my baseline of no meds no supplements and more..." — https://www.dcurbanmom.com/jforum/posts/list/1332023.page#32385498 (C-0645; VERBATIM)
- "...I have no doubt it has been helpful for people. But the marketing for it is everywhere. Including the a New Yorker now. Sigh." — https://www.dcurbanmom.com/jforum/posts/list/1332023.page#32386926 (C-0647; VERBATIM)
- "...I spend most of my life feeling like I have the flu (exhaustion, muscle fatigue, nausea, anxiety). He keeps telling me I'm just out of shape. I want to punch him. BTW, I did go on estrogen a few weeks ago, and the only benefit I've experienced is no more night sweats. Thank you for letting me rant. I'm so..." — https://www.reddit.com/r/Perimenopause/comments/1nyvxd0/ (C-0165; VERBATIM)
- "...about menopause and boom. Now he feels sorry for me. Men get on my nerves." — https://www.reddit.com/r/Perimenopause/comments/1nyvxd0/comment/nhxspzl/ (C-0175; VERBATIM)
- "HRT is the answer (WAY before NAD+, b12, and IV therapy). You're missing the forest through the trees unless you start there." — https://www.reddit.com/r/Perimenopause/comments/1p5kxk7/comment/nqk8h5e/ (C-0211; VERBATIM)
- "...not always. Should I just ask my doctor for some HRT, she loves to dispense pills LOL. She's a pill pusher." — https://www.reddit.com/r/Supplements/comments/1lhx1hy/thinking_about_trying_an_nmn_supplement_anyone/p4gjwmr/ (C-0603; VERBATIM)
- "...was about to start but then picked up David Sinclair's book and within it is a rather (I thought) childish and smirky passage about this very topic. My periods were a trial and a tribulation to me and one of my happiest days was the day they ended...." — https://www.reddit.com/r/NMN/comments/1azt4yf/comment/ksdheje/ (C-0347; VERBATIM)

**Who "gets it".** Other women in the same threads (`reddit_peers`, "everyone on here are my people"), the r/Menopause wiki, menopause-trained clinicians, named menopause doctors (Haver, Newson, Wright) — see (h).
- "Why do I feel like everyone on here are my people, but literally not one of my friends is this way? Everyone is still thriving with ambition, energy and creativity, and..." — https://www.reddit.com/r/Perimenopause/comments/1tod8q4/comment/oo63mji/ (C-0095; VERBATIM)

**Life, love and family.** Lived for others, now wants her own life 4 rows; marriage strain and children's reactions appear as trigger moments (see g, items 11, 12 and 25).
- "It's because we've spent our whole lives living for other people and doing what they need and want. I want to meet myself and get to know me and figure out what I like to do! I feel..." — https://www.dcurbanmom.com/jforum/posts/list/1335278.page#32493536 (C-0457; VERBATIM)
- "...all. I feel I merely live to support others. OP, I get it. I dream of a Saturday at the beach by myself. I used to dream of vacations, adventures, etc." — https://www.dcurbanmom.com/jforum/posts/list/1344963.page#32893478 (C-0479; VERBATIM)
- "...for elderly parent to die so I can finally live my life. I’ve spent almost my entire adulthood caregiving, I’m ready to live!" — https://www.dcurbanmom.com/jforum/posts/list/1344963.page#32893494 (C-0481; VERBATIM)
- "...good financially but additional income would be helpful. I have such a desire to experience life for myself now. Parenting has been so consuming...." — https://www.dcurbanmom.com/jforum/posts/list/1329654.page#32284897 (C-0631; VERBATIM)
- "...all. And I think I'm about to lose a few friends because no is getting easier and easier to say. That's all. I kind of like it. Anyone else?" — https://www.dcurbanmom.com/jforum/posts/list/1335846.page#32518778 (C-0460; VERBATIM)
- "...it was the best thing I ever did. My career has recovered, in the sense that I haven’t lost my job, but my inner hustler has died. I just don’t care as much anymore. My brain fog won’t let me, so I just have to laugh at it at this point and do the best I can for as long as I can. My ego is completely gone." — https://www.reddit.com/r/Perimenopause/comments/1pbiwxm/comment/nrrr1jm/ (C-0152; VERBATIM)
- "...My health, energy, and anxiety really do ebb and flow - sometimes by the hour! I get so frustrated, and my husband is so upset with me." — https://www.reddit.com/r/Perimenopause/comments/1nyvxd0/comment/ni5laku/ (C-0174; VERBATIM)
- "...heart just breaks. I went through the same things. Was laid off from a company I had been at for 17 years. Left my marriage of 27 years. I’m also so angry that there has been so little research in this area. It’s ridiculous the hoops we have to jump through to access decent care. I have almost solely had to pay..." — https://www.reddit.com/r/Perimenopause/comments/1xcie7f/comment/19rkapki3g0jl/ (C-0136; VERBATIM)
- "Exhausted all of the time, not sure if I should be a mom. Does this fatigue last forever? I am so tired that Ive been putting off my first embryo transfer. I feel too old to do this, too tired to check the mail, too much brain fog to work with..." — https://www.reddit.com/r/Perimenopause/comments/1vmzvhh/ (C-0032; VERBATIM)
- "Does anyone else feel that life after 40 is mostly performative? By this time, you've pretty much been there, done that. Bucket items are done, adding more seems unnecessary and..." — https://www.dcurbanmom.com/jforum/posts/list/1344963.page#32893351 (C-0478; VERBATIM)
- "...I have 3 busy kids and a busy ADHD husband. It has long been my job to keep the bus rolling without the wheels coming off...." — https://www.dcurbanmom.com/jforum/posts/list/1345621.page#32920073 (C-0656; VERBATIM)

## (l) Stated ages, jobs, households, incomes, places (counted)

Age stated in her own words: 131 rows (86 in peri/meno communities, 45 on the NMN side).

| exact age stated | peri/meno community rows | NMN-side rows |
|---|---|---|
| <35 | 0 | 0 |
| 35-39 | 2 | 1 |
| 40-44 | 22 | 4 |
| 45-49 | 32 | 6 |
| 50-54 | 8 | 10 |
| 55-59 | 3 | 8 |
| 60+ | 1 | 8 |
| stated loosely ("mid-40s", "late 40s", "50s"...) | 18 | 8 |

Loose age statements, as written: middle-aged (title: 40s) (C-0001); 50s (C-0002); months away from 40 (C-0004); early 40s (C-0017); 43 when started (C-0031); 45+ (C-0035); 49+ (C-0037); mid 50s (C-0039); almost 44 (C-0091); 39-40 (C-0154); 46 when started (C-0216); just turned 40 (C-0217); late 40s (C-0321); almost 45 (C-0332); mid 30s (C-0392); late forties (C-0403); about to turn 43 (C-0405); mid-40s (C-0422); late 40s then (C-0429); 60+ (C-0431); early 50s (C-0443); 60s (C-0485); going to be 45 (C-0486); 39 at the time (C-0584); 54 almost 55 (C-0600); not even 30 (C-0615).

Gender signal: woman;women_community 492; unknown 103; woman 53; man 5; unknown;name_f 2; unknown;name_m 1. On the NMN side most posters state no gender.

Country: not stated 520; US (DC-area US forum) 115; US (FMLA) 4; Australia 4; US (FDA) 2; uses "GP" (not stated) 1; US (FDA, insurance) 1; US 1; US (South Carolina, per her comment) 1; US (South Carolina) 1; Australia (per her comment) 1; Australia (brand) 1; UK-style usage (not stated) 1; South Africa ("women in SA") 1; UK (asks "are you in UK?") 1; UK (thread about a UK brand) 1. Reddit and Facebook rows are country-blank unless she said it; the US-specific signals seen are FMLA, short-term disability, insurance, FDA and the DCUM forum. US share of the Reddit/Facebook rows is NOT PROVEN.

**Jobs / work situation** — 41 rows state it: computer work, writing a novel (C-0001); self-employed (C-0004); schedules repair techs, 12-hour days (C-0007); full-time (C-0015); works (C-0033); not working, supported by family (C-0056); owns a rental unit (C-0084); employed (C-0093); manages staff in a large corporation (C-0116); extremely stressful career (C-0117); office (C-0119); owns appointment-based business (C-0121); therapist; also runs a large family farm and ranch (C-0123); freelancer (C-0128); unemployed (C-0135); same industry 20+ years, "workaholic" (C-0142); talks to people and writes emails for a living (C-0145); Ph.D, "really demanding job" (C-0146); 25 years in her field (C-0157); graduate student, job hunting (C-0158); "workaholic" (C-0160); hybrid office job facing return-to-office mandate (C-0162); business owner (C-0163); looking for a job (C-0192); registered sleep technologist (C-0200); mentally taxing job for 20 years (C-0208); office, 1-hour commute each way (C-0251); stressful job (per her comment) (C-0282); stressful job, seeking a better one (C-0283); owns a business (per comment) (C-0363); commutes to office some days (C-0424); long-drive commute (C-0432); starts work early (C-0433); works from home full-time (C-0448); neither spouse teleworks (C-0452); works (shifts not stated) (C-0603); flight attendant (C-0612); stable job "vulnerable to AI" (C-0630); quit practicing law at 40ish (C-0633); laid off; previously "extremely long hours and high pressure" (C-0634); on FMLA leave (C-0637).

**Household** — 53 rows state it: husband, 6-year-old (C-0001); husband, youngest just left for college (C-0002); three kids (C-0003); two middle-school kids (C-0004); 3-year-old (C-0006); no kids (C-0007); 5-year-old, pregnant at 38 (C-0008); two teen girls (C-0010); husband 42, 5-year-old (C-0012); spouse, no kids (C-0013); two kids, husband, two dogs, a cat (C-0014); one in college, one in high school (C-0016); had baby just before 40 (C-0035); four kids (C-0037); tweens and teens (C-0039); daughter at 43 via IVF (C-0040); divorced (C-0055); single (C-0134); left a 27-year marriage (C-0136); single (C-0142); recent widow (C-0160); husband researching for wife (C-0161); breadwinner for family (C-0162); husband 49 (C-0165); husband 51 (C-0172); no spouse (C-0179); boyfriend, no kids (C-0200); no kids (C-0208); toddler (C-0210); 4-year-old child (C-0291); almost-four-year-old child (C-0293); bought for mother (72) and grandmother (93) (C-0305); partner is perimenopausal, early 40s (C-0315); wife is post-menopausal (C-0349); husband (C-0400); older kids (C-0408); child in middle school (C-0422); DH and teens (C-0446); two kids (5 and 18 months), husband (C-0448); 21-year-old child (C-0449); 3 kids (6, 4, 1) (C-0451); teens (C-0453); empty nest in the next few years (C-0480); 5-year-old child (C-0522); 12-year-old child (C-0524); family, kids in school (C-0559); husband (C-0600); 3 children in the past decade (C-0622); kids have left home (C-0630); raised 3 kids (C-0631); husband's income (C-0633); kids, husband (C-0654); 3 kids, husband (C-0656).

**Money** — 7 rows state it: says "Alas I am poor" (C-0099); debating how to live on very little money (C-0135); unpaid leave is "impacting me financially" (C-0142); no one else to pay her bills, not working full time (C-0179); pays rent (C-0268); "Pretty good financially but additional income would be helpful" (C-0631); family "could certainly use the income with college tuitions on the near horizon" (C-0634).

**Place** — 5 rows state it: farm and ranch (rural) (C-0123); South Carolina (C-0238); South Carolina (C-0241); moved to a new state (US) (C-0359); suburbia (C-0631).

Household roll-up of the 53 statements: mentions children at home 35; husband/spouse/partner 19; no kids 4; single/divorced/widowed/left marriage 6; children grown or leaving 6. Work roll-up of the 41 statements: self-employed/business owner 6; on leave, unemployed, laid off or job-hunting 6.

Income in dollars: NOT FOUND — nobody stated a figure.


## (m) Other buyer groups the data shows (sec/3A)

Rows that talk about NMN or another NAD product: **167** of 656. Buyer-group tags on those rows vs on all rows (a row can carry several; untagged = no group stated):

| buyer_group | rows talking NMN/NAD | all rows |
|---|---|---|
| peri_community_unstated | 11 | 245 |
| peri_meno_community_unstated | 14 | 183 |
| perimenopause_stated | 12 | 63 |
| anemia_low_ferritin | 1 | 29 |
| menopause_or_post | 25 | 28 |
| athlete_or_gym | 7 | 21 |
| biohacker_longevity | 18 | 21 |
| suspects_peri | 4 | 19 |
| mom_work_not_stated | 1 | 16 |
| glp1_user | 11 | 15 |
| working_mom | 2 | 14 |
| adhd | 3 | 14 |
| meno_community_unstated | 11 | 14 |
| over_60 | 9 | 12 |
| career_professional | 0 | 8 |
| thyroid_condition | 2 | 7 |
| ivf_or_ttc | 5 | 6 |
| man | 5 | 6 |
| no_kids_career | 1 | 4 |
| sleep_disorder | 1 | 4 |
| buying_for_partner_or_parent | 3 | 4 |
| under_38 | 2 | 3 |
| cannot_take_hrt | 1 | 3 |
| black_women_group | 1 | 3 |
| stay_at_home_mom | 0 | 2 |
| adhd_suspected | 0 | 2 |
| cannot_take_hrt_cancer_history | 0 | 2 |
| working_parent_gender_unstated | 0 | 2 |
| general_tired_adult | 0 | 2 |
| caregiver | 0 | 2 |
| prepping_for_peri | 0 | 2 |
| no_kids | 0 | 1 |
| long_covid_or_cfs | 0 | 1 |
| breadwinner | 0 | 1 |
| housewife | 0 | 1 |
| meno_or_peri_unspecified | 0 | 1 |
| u38_or_near | 0 | 1 |
| physician | 0 | 1 |
| surgical_menopause_cancer | 1 | 1 |
| osteoporosis | 1 | 1 |
| shift_worker | 1 | 1 |
| empty_nester | 0 | 1 |
| (no group stated) | 54 | 60 |

Who is actually using or asking about NMN/NAD in this data, with one line each:

- **Post-menopausal women 50–60+ (largest stated female NMN group here)** — 25 NMN/NAD rows (28 rows in all). "For menopause? I'm 50 and my joy in life is dance and movement. I'm noticing the start of some stiffness and loss of some stamina, and some weight gain. Would a low dose of NMN be..." — https://www.reddit.com/r/NMN/comments/1ki027c/ (C-0302; VERBATIM)
- **Women in perimenopause (stated)** — 12 NMN/NAD rows (63 rows in all). "...time. Was running with my 4 yo in playroom and like wow! I don’t want to lay down and die after 2 mins! I don’t know how long it will last but i like it! Sex is still megh btw🤣 So i want to tell you it can be better,..." — https://www.reddit.com/r/Perimenopause/comments/1pbvcub/ (C-0291; VERBATIM)
- **GLP-1 users stacking NAD+ shots/NMN against drug fatigue** — 11 NMN/NAD rows (15 rows in all). "Just ordered Nad+ because I'm 62 yo F and my batteries ran out after starting tirzepitide in March.   The fatigue has been unreal.  I'm on hrt and had my labs done and my doctor uped my thyroid Armour  with 50 mcg of levothyroxine.   I can at least stay awake..." — https://www.reddit.com/r/USPeptides/comments/1uou4ca/no_stupid_questions_weekly_beginner_thread_ask/ow4gg1v/ (C-0617; VERBATIM)
- **Fertility / egg-quality users** — 5 NMN/NAD rows (6 rows in all). "...the mytochondiral health of cells in your entire body and help the ovaries age slower...." — https://www.reddit.com/r/Periods/comments/1xtp1gy/did_anyone_elses_periods_change_dramatically_in/19shsbwbqty3l/ (C-0587; VERBATIM)
- **Biohackers / longevity** — 18 NMN/NAD rows (21 rows in all). "Pre/post menopausal women: taking NMN? How much? As the title says. If you're taking NMN, how much?Also have you noticed any changes in your period?" — https://www.reddit.com/r/Biohackers/comments/w3qcb9/ (C-0300; VERBATIM)
- **Athletes and gym-goers over 40** — 7 NMN/NAD rows (21 rows in all). "...it helped athletes over 40. That's it, that's all it said. Ok, I'll bite. I'm always looking for ways to continue to do what I love to do, which is trail running and gravel biking, without..." — https://www.reddit.com/r/Menopause/comments/115n3gg/ (C-0276; VERBATIM)
- **Buying for a wife, mother or grandmother** — 3 NMN/NAD rows (4 rows in all). "...pretty much refused to get out of bed for over a month. We thought she was just waiting to die but after three weeks taking NMN she got up. There's a clear difference in her. She has a lot more energy and is very..." — https://www.reddit.com/r/NMN/comments/1ki027c/comment/mri9qpn/ (C-0305; VERBATIM)
- **Men** — 5 NMN/NAD rows (6 rows in all). "62m been on 500mg NMN 5 times a week with 250 - 500 mg TMG early morning 500mg NR 4 - 5 times a week and cycling Resveratrol……AAKG……glycine…..quercetin and fisetin along with fish oil and low dose multivitamin Arthritis totally..." — https://www.reddit.com/r/NMN/comments/12osb98/comment/jgldwsc/ (C-0319; VERBATIM)
- **Over 60** — 9 NMN/NAD rows (12 rows in all). "...very sensitive to caffeine. When I took the NMN powder it gave me heart palps even at low doses, 100mg. I switched to lipo NMN and so far (only on day 3) no issues." — https://www.reddit.com/r/NMN/comments/12osb98/comment/jgkuw4r/ (C-0320; VERBATIM)
- **ADHD** — 3 NMN/NAD rows (14 rows in all). "NMN does that to me too. It’s a known issue for people with adult ADHD, which I have. But TMG is supposed to offset it for most people if you take the same or higher dose of TMG. I haven’t tried that yet." — https://www.reddit.com/r/NMN/comments/1kvyfva/comment/mujvxg8/ (C-0364; VERBATIM)
- **Cannot take HRT** — 1 NMN/NAD rows (3 rows in all). "...especially the brain fog and fatigue I’m trying NAD+.. my body thinks I’m 45 when I’m not even 30...." — https://www.reddit.com/r/Biohacking/comments/1yoyrls/motsc_fatigue/19udpexvvzpkx/ (C-0615; VERBATIM)
- **Cannot take HRT — cancer history** — 0 NMN/NAD rows (2 rows in all). "How are people addressing fatigue? Fatigue is wiping me out. I cannot take hormones due to having had hormone-positive breast cancer. I’m not anemic. Just got my bloodwork done..." — https://www.reddit.com/r/Perimenopause/comments/1xjfoz7/ (C-0261; VERBATIM)
- **Working mothers** — 2 NMN/NAD rows (14 rows in all). "...pregnant, breastfeeding, or both for 5 years straight. I was beyond depleted..." — https://www.reddit.com/r/workingmoms/comments/1yj8m1f/will_my_nervous_system_be_shot_forever/19u4feq0h25ls/ (C-0608; VERBATIM)
- **Under 38** — 2 NMN/NAD rows (3 rows in all). "...I’ve just been feeling kinda off. Not sick or anything, just low on energy and kinda foggy in the head more often than I’d like. I’m in my mid 30s now, and I’m starting to notice I can’t get away with bad sleep, junk..." — https://www.reddit.com/r/Supplements/comments/1lhx1hy/ (C-0392; VERBATIM)
- **Thyroid condition** — 2 NMN/NAD rows (7 rows in all). "...and I want to get some ideas from this group. I am a walking,talking pharmacy to help me feel better from menopause symptoms. This includes supplements. I’m growing concerned because I have..." — https://www.reddit.com/r/Menopause/comments/1qtaegk/ (C-0282; VERBATIM)
- **Low ferritin / anemia** — 1 NMN/NAD rows (29 rows in all). "I've recently started NMN , I hadn't heard of it until recently. It has changed my life. I think it is similar to NAD which someone else has suggested. Also get your iron levels checked. My iron was low and..." — https://www.facebook.com/groups/perimenopausesupportgroup/posts/27955754347390678/ (C-0567; VERBATIM)
- **Long covid / CFS** — 0 NMN/NAD rows (1 rows in all). "For 3 days I've been battling crushing fatigue. But I also do have ME/CFS. It comes in waves and sometimes its excruciating. Other times I can fight through it." — https://www.reddit.com/r/Perimenopause/comments/1up11jr/comment/ovx0w5e/ (C-0062; VERBATIM)

Thread-level signals for those groups (comment counts from `raw/C/search_b2_posts.txt` and thread files): r/NMN "People over 45, what has been your NMN experience?" 86 comments; r/NMN "59 yo starting NMN-any advice?" 27; r/NMN "Don't want my periods back!" 45; r/Biohackers "I reached menopause 7 years ago, started taking NMN and started menstruating again" 141; r/NMN "Nmn and fertility" 31; r/NMN "NMN causing tiredness" 62; r/NMN "Research shows NMN does nothing?" 114; r/Supplements "Thinking about trying an NMN supplement — anyone here actually feel a difference?" 299.

Reading (INFERENCE from the counts above; the NMN-side sample was found by searching NMN together with menopause words, so it leans female and midlife by construction): among rows that talk about NMN/NAD, stated post-menopausal women (25) outnumber stated perimenopausal women (12); GLP-1 users (11), biohackers (18) and fertility users (5) are the other visible groups. Exhausted women in perimenopause are a far larger and louder conversation, and in it NMN is close to absent (d). Whether they would buy NMN is NOT PROVEN by discussion data.

A fear specific to this buyer: NMN restarting bleeding. r/Biohackers thread above (141 comments; the poster later attributed the bleeding to a herbal estrogen product), r/NMN "Don't want my periods back!" (45), and a December 2026 r/NMN comment from a woman two years past menopause watching for her period after 3 months of NMN (C-0599). Rows with `nmn_brought_my_period_back` / `nmn_brings_periods_back` / `effect_on_periods`: 3.


## (n) What blocked me

- **agent-reach** — not installed (`agent-reach doctor --json`: command not found). Substituted Firecrawl search plus direct fetch and playwright.
- **Reddit direct** — old.reddit.com redirected to login, www.reddit.com returned 403, Firecrawl scrape says Reddit is "not supported". Not bypassed. Substituted the scrapecreators Reddit data provider inside Firecrawl (see top). Limits: about the first 25 comments per thread, so long threads (200–1,700 comments) are sampled, not read whole. pullpush.io states it does not serve agents — not used.
- **Last Reddit batch lost** — 12 r/NMN threads (cancer fear, FDA ban, fake product, "NMN causing tiredness", "Renue NMN did not help me") were fetched (12 credits) but the step that reads the retained result was denied by the session's permission system, so nothing from them is in the data. NMN cancer-fear discussion is therefore covered only by thread titles and comment counts (e.g. "In Mice, 500mg of NMN Per kg of Body Weight Accelerates Cancer Growth" 34 comments; "Were the claims about NMN fuelling cancer cells refuted?" 29; "Evidence that NMN can accelerate certain types of cancer." 20; "NMN & Cancer: New Research" 15) — what people say inside them is NOT PROVEN here. FDA/legal confusion: "How people in USA buying NMN after FDA ban?" 33, "How are companies still selling NMN if it has been banned by the FDA?" 21, "Amazon to ban all NMN sales on March 13th" 29. Fake product: "Fake NMN products from Amazon." 29, "Bulk supplements selling NMN powder for $30/100 grams - is this shady / fake?" 47, "How do you tell if your NMN supplement is genuine?" 19.
- **YouTube comments** — playwright page showed "Sign in to confirm you're not a bot"; yt-dlp search worked once then 403, comments call hit the same bot check. Not bypassed. 0 youtube_comment rows.
- **TikTok comments** — hashtag page: "Something went wrong". Video pages load caption and counts (e.g. one perimenopause-fatigue video showed 10.5K likes / 464 comments) but comments sit behind "Log in to TikTok". Not bypassed. 0 tiktok_comment rows.
- **Facebook** — Firecrawl scrape "not supported"; playwright without login showed each public post plus only its first 2–3 comments, so a 441-comment post yields 3 comments. Poster names were not stored. Group members are international; US share NOT PROVEN.
- **Mayo Clinic Connect** — direct fetch 403; not pursued.
- **X** — product-pulse skill run in reduced form (Firecrawl searches on x.com; Reddit side covered by the route above). Quoted/OR queries returned nothing; plain queries returned mostly brands and clinicians. 3 SNIPPET rows only. The skill's "save to product-research/ and publish to Notion" steps were NOT done (BRIEF: write only in this folder).
- **r/TwoXChromosomes, r/AskWomenOver30, r/xxfitness, r/workingmoms** — searched (see a) but few on-topic threads; rows from them are thin (workingmoms 2). Threads fetched but not tagged for lack of time: r/Millennials "Perimenopause: be aware" (1,743 comments), r/Menopause "I'm so so so so tired. All. The. Time." (237), "zero motivation" (338), "Underperforming and I don't know how to fix it..." (196), r/AskWomenOver40 ×2, r/workingmoms ×2 — raw text is in `raw/C/threads.jsonl` and is counted in the raw-corpus numbers only where the community is r/Perimenopause or r/Menopause.
- **Status never inferred** — only 63 rows state perimenopause and 28 menopause/post in the quoted text; 440 more were posted inside peri/meno communities without saying so. Any share "of perimenopausal women" from this file should use the stated rows or say "community rows".
- **Firecrawl credits used: about 140 of ~250** (web searches at 2–4 credits each, Reddit provider calls at 1 credit each, including the 12 spent on the unread batch). WinningHunter: 0. Direct fetches, playwright and yt-dlp cost nothing.
