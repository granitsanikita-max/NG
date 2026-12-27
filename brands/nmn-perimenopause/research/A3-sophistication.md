# A3 — Market-sophistication level: US products sold to exhausted women in perimenopause

Read and written 27 Dec 2026. Worker: research lane A3. Nothing here was committed to git.

Tags used: **VERBATIM** (copied exactly), **DATA** (a count I computed), **INFERENCE** (my reading), **NOT PROVEN**.

---

## 0. Answer

**Level 4 (late). Not Level 5.** Confidence: moderate that it is not 5; lower on 4-versus-3. (INFERENCE resting on the DATA below.)

| # | Number | What it shows |
|---|---|---|
| 1 | **13 of 209 ads (6%), from 5 of 59 advertisers, lead with identity** once "naming her life stage" stops counting as identity. **0 of the 93 ads running 90+ days** do. The earlier count was 153. | The market is not selling identification in place of a mechanism. That is the test for Level 5, and it fails. |
| 2 | **72 of 209 ads (34%) lead with an upgraded mechanism** — the largest bucket. **23 of 59 advertisers (39%)** run at least one; it is the most-used lead for **20 of 59**. Among 90+ day ads: **34 of 93 (37%)**, 12 of 22 advertisers. Mechanism + upgraded mechanism together: 112 of 209 ads (54%), most-used lead for 37 of 59 advertisers (63%). | Advertisers are already arguing against each other's causes ("it isn't just hormones", "not your grocery store multivitamin"). That is Level 4 behaviour. |
| 3 | **30 of 432 review rows (6.9%)** and **5 of 208 non-Reddit forum rows (2.4%)** from peri/menopausal women carry "tried everything / nothing works / just another / scam"-type language. | She has been burned, but blanket disbelief is a small minority in what was collected. Level 5 needs skepticism "at the max"; this is not that. |

**What cuts against Level 4** (detail in section 6):
- On the strict first-two-lines reading, plain claim (50 ads) edges upgraded mechanism (47). Upgraded only becomes the largest bucket after reading past 36 symptom/story openers to the first selling move, and 16 of those 36 are one Primal Queen ad text.
- Among long-running ads that name tiredness in the first two lines, **36 of 42 are plain or bigger claims** (WelleCo 12, Timeline 9, Happy Healthy You 6, Walmart/PlusOne 4…). Simple claim-plus-proof ads are still being paid for on the exact problem.
- 11 + 5 + 3 of the 34 long-running upgraded-mechanism ads are about facial hair, joints and hair loss, not tiredness.
- The sample was built by searching perimenopause/menopause × tiredness words. It is not a census, and it reads ad text, not the spoken video hook.

---

## 1. Method

**Definition used** (playbook, `step1-page.md` §8, VERBATIM): "Level 1 — Birth of the market: just make the claim. Level 2: make the claim BIGGER than the competition's. Level 3: introduce a mechanism — a logical reason WHY your claim is achievable (Section 13). Level 4: create a BETTER mechanism, or an upgraded version of the previous one. Level 5: skepticism is at the max — she no longer believes in ANY mechanism. New advanced strategies must be activated: sell identification (who she is + what the brand stands for, §4B), not another mechanism." and "Prove the level, don't pick it by feel: classify every §1 competitor ad you captured by what it leads with (plain claim · bigger claim · mechanism · upgraded mechanism · identity) and count them (e.g. "14 of 22 lead with a mechanism"). Add the §2C count of burned snippets ("tried everything" · "scam" · "nothing works"). State the level + the evidence."

**Ads classified:** the 209 rows of `A-ad-log.csv` with group "perimenopause-exhaustion other product": 59 advertisers, 97 distinct ad texts. Every one of the 209 lists the US among its delivery countries (80 are US-only). DATA.

**What I read:** the full primary text, headline and description of each ad from the lane-A1 raw capture (`ads.jsonl`, matched by ad ID), not just the log's `hook_first_line`. Each of the 97 distinct texts was read and classified by hand; duplicates inherit the class.

**Rule, applied in this order to the first two non-empty lines plus the headline** (a leading discount banner line is skipped):
1. **Upgraded mechanism** — sets its cause or product against an older, named cause or an older, named fix that failed ("isn't just hormones", "most joint supplements…", "not your grocery store multivitamin", "waxing more often won't fix…").
2. **Mechanism** — names a cause, or how the product works, without attacking an older one.
3. **Identity** — sells belonging, who she is, or what the brand stands for, with no cause and no specific promise. **Naming her life stage or age alone does not count.**
4. **Bigger claim** — superlative, "only", "#1", or a headline statistic.
5. **Plain claim** — product plus benefit, or a testimonial result.
6. **Symptom/story opener** — the first two lines only describe symptoms or tell a scene. For these I read on to the first selling move and gave the ad that class ("after reading on"). Both views are reported.
7. **Unclear** — not enough text to tell.

**Limits of this classification**
- It reads ad **text**. 67 of the 209 are video and 67 are dynamic-creative ads; the spoken or on-screen hook was not captured. NOT PROVEN that the video hook leads the same way as the text.
- 6 ad texts are cut off in the capture, so three story-led ads (cinabella.com, nourial.com, trynutrivance.com) are classed "upgraded mechanism" on the strength of "I tried X, it failed" before the reveal; the cause they reveal is NOT PROVEN.
- One ad (Needed, ID 1354318490195099, 135 days) has no primary text. Its headline is "Perimenopause Multivitamin" and its description is "Practitioner-formulated perimenopause multivitamin to support brain health, energy, mood, and healthy hormone synthesis." (VERBATIM from the capture). I fetched the public Meta Ad Library page for that ID; it returned the page's ad list, not that ad's image. Classed **unclear**.
- The sample was found by keyword search. Advertisers who sell to this woman without those words are missing. A long run shows continued spend, not profit.
- One person classified. No second coder.

---

## 2. Step 1 — the recount

### 2a. By ad (class after reading on past symptom/story openers) — DATA

| Cut | Ads | Plain claim | Bigger claim | Mechanism | Upgraded mechanism | Identity | Unclear |
|---|---|---|---|---|---|---|---|
| All 209 ads | 209 | 52 (25%) | 31 (15%) | 40 (19%) | 72 (34%) | 13 (6%) | 1 (0%) |
| Running 90+ days | 93 | 24 (26%) | 19 (20%) | 15 (16%) | 34 (37%) | 0 (0%) | 1 (1%) |
| Running under 90 days | 116 | 28 (24%) | 12 (10%) | 25 (22%) | 38 (33%) | 13 (11%) | 0 (0%) |
| Running 180+ days | 40 | 11 (28%) | 3 (8%) | 6 (15%) | 20 (50%) | 0 (0%) | 0 (0%) |
| Tiredness/energy word in first two lines or headline ("core") | 106 | 32 (30%) | 29 (27%) | 19 (18%) | 21 (20%) | 5 (5%) | 0 (0%) |
| Core AND 90+ days | 42 | 19 (45%) | 17 (40%) | 1 (2%) | 5 (12%) | 0 (0%) | 0 (0%) |
| Ad text names perimenopause | 134 | 27 (20%) | 10 (7%) | 33 (25%) | 58 (43%) | 5 (4%) | 1 (1%) |
| Ingestible products only | 168 | 42 (25%) | 29 (17%) | 34 (20%) | 49 (29%) | 13 (8%) | 1 (1%) |
| Ingestible AND 90+ days | 68 | 20 (29%) | 17 (25%) | 12 (18%) | 18 (26%) | 0 (0%) | 1 (1%) |

### 2b. By ad, strict first two lines only — DATA

| Cut | Ads | Plain claim | Bigger claim | Mechanism | Upgraded mechanism | Identity | Symptom/story opener (no selling move in first two lines) | Unclear |
|---|---|---|---|---|---|---|---|---|
| All 209 ads | 209 | 50 | 31 | 34 | 47 | 10 | 36 | 1 |
| Running 90+ days | 93 | 23 | 19 | 14 | 30 | 0 | 6 | 1 |
| Tiredness/energy word in first two lines or headline ("core") | 106 | 31 | 29 | 16 | 18 | 5 | 7 | 0 |
| Core AND 90+ days | 42 | 19 | 17 | 1 | 5 | 0 | 0 | 0 |

The 36 openers resolve to: upgraded mechanism 25 (16 of them one Primal Queen text, "Here’s what “just eat less” leaves out:"), mechanism 6, identity 3, plain claim 2.

### 2c. By advertiser, one vote each — the lead each advertiser uses most — DATA

| Cut | Advertisers | Plain claim | Bigger claim | Mechanism | Upgraded mechanism | Identity | Unclear | Tie (no single most-used lead) |
|---|---|---|---|---|---|---|---|---|
| All 209 ads | 59 | 15 | 4 | 17 | 20 | 2 | 0 | 1 |
| Running 90+ days | 22 | 5 | 3 | 4 | 8 | 0 | 0 | 2 |
| Running under 90 days | 45 | 11 | 2 | 15 | 13 | 2 | 0 | 2 |
| Running 180+ days | 12 | 6 | 0 | 2 | 4 | 0 | 0 | 0 |
| Tiredness/energy word in first two lines or headline ("core") | 36 | 10 | 4 | 9 | 10 | 0 | 0 | 3 |
| Core AND 90+ days | 11 | 4 | 3 | 0 | 3 | 0 | 0 | 1 |
| Ad text names perimenopause | 43 | 8 | 3 | 13 | 18 | 1 | 0 | 0 |
| Ingestible products only | 42 | 11 | 4 | 14 | 10 | 2 | 0 | 1 |
| Ingestible AND 90+ days | 17 | 4 | 3 | 3 | 5 | 0 | 0 | 2 |

### 2d. By advertiser — number of advertisers running at least one ad of each kind — DATA

(An advertiser can appear in more than one column.)

| Cut | Advertisers | Plain claim | Bigger claim | Mechanism | Upgraded mechanism | Identity | Unclear |
|---|---|---|---|---|---|---|---|
| All 209 ads | 59 | 18 | 6 | 19 | 23 | 5 | 1 |
| Running 90+ days | 22 | 7 | 5 | 6 | 12 | 0 | 1 |
| Running under 90 days | 45 | 12 | 2 | 16 | 13 | 5 | 0 |
| Running 180+ days | 12 | 6 | 2 | 4 | 7 | 0 | 0 |
| Tiredness/energy word in first two lines or headline ("core") | 36 | 12 | 4 | 12 | 13 | 2 | 0 |
| Core AND 90+ days | 11 | 5 | 3 | 1 | 5 | 0 | 0 |
| Ad text names perimenopause | 43 | 9 | 4 | 14 | 20 | 2 | 1 |
| Ingestible products only | 42 | 14 | 5 | 16 | 12 | 5 | 1 |
| Ingestible AND 90+ days | 17 | 6 | 4 | 5 | 8 | 0 | 1 |

### 2e. Where the old "identity 153" went — DATA

| Old tag (A-ad-log.csv `leads_with`) | Ads | → plain claim | → bigger claim | → mechanism | → upgraded mechanism | → identity | → unclear |
|---|---|---|---|---|---|---|---|
| identity | 153 | 38 | 23 | 28 | 51 | 13 | 0 |
| plain claim | 23 | 8 | 6 | 3 | 5 | 0 | 1 |
| mechanism | 22 | 6 | 0 | 8 | 8 | 0 | 0 |
| upgraded mechanism | 8 | 0 | 0 | 0 | 8 | 0 | 0 |
| bigger claim | 3 | 0 | 2 | 1 | 0 | 0 | 0 |

Of the 153 ads the first pass called identity, 13 are identity under the stricter rule. The other 140 named her age or life stage and then made a claim (38), a bigger claim (23), or argued a cause (28 mechanism, 51 upgraded mechanism).

### 2f. The identity ads that remain — VERBATIM first lines

| Advertiser | Ads | Days running | First lines |
|---|---|---|---|
| trybloomin.com (libido gummies) | 4 | 47–54 | "Menopause took a lot from you. It doesn't get to take this too." / "Bloomin gummies are formulated for women who refuse to fade quietly:" |
| WelleCo | 3 | 11 | "Every stage of a woman's life deserves to be met with care. Elle Macpherson founded WelleCo to share the natural wellness she found on her own journey, and The Menopause Pack brings that wisdom into one simple daily routine." |
| well-gummies.com | 3 | 3 | Story opener ("My husband asked why I was so angry all the time."); classed identity after reading on. |
| shopbeam.com | 2 | 1–5 | "You’ve spent years taking care of everyone else. It’s okay to take care of yourself, too. 💕" |
| lauraposada.com | 1 | 13 | "Nine years ago, Laura Posada was right there: alone, lost, and not knowing what to do about menopause." |

Longest-running identity ad: 54 days. None has reached 90.

### 2g. Advertisers with ads running 90+ days — DATA

| Advertiser | 90+ day ads | Longest run (days) | Plain | Bigger | Mechanism | Upgraded | Identity | Unclear | Names tiredness in first two lines (ads) | Product type |
|---|---|---|---|---|---|---|---|---|---|---|
| WelleCo | 17 | 295 | 12 | 1 | 2 | 2 | 0 | 0 | 14 | ingestible |
| nuyubeauty.com | 11 | 403 | 0 | 0 | 0 | 11 | 0 | 0 | 0 | topical |
| Primal Queen | 11 | 388 | 3 | 0 | 0 | 8 | 0 | 0 | 0 | ingestible |
| Timeline | 9 | 177 | 0 | 9 | 0 | 0 | 0 | 0 | 9 | ingestible |
| Glov | 7 | 161 | 0 | 0 | 6 | 1 | 0 | 0 | 1 | ingestible |
| happyhealthyyou.com.au | 6 | 109 | 0 | 6 | 0 | 0 | 0 | 0 | 6 | ingestible |
| shop.miracare.com | 5 | 211 | 0 | 2 | 3 | 0 | 0 | 0 | 2 | test |
| The 'Pause Life | 5 | 534 | 2 | 0 | 2 | 1 | 0 | 0 | 2 | brand ad (no product), ingestible |
| walmart.com | 4 | 181 | 4 | 0 | 0 | 0 | 0 | 0 | 4 | topical |
| trynutrivance.com | 3 | 386 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | ingestible |
| wilderglow.com | 3 | 104 | 0 | 0 | 0 | 3 | 0 | 0 | 0 | topical |
| thisisneeded.com | 2 | 141 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | ingestible |
| betterlifedoctor.com | 1 | 144 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | ingestible |
| brickhousenutrition.com | 1 | 216 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | ingestible |
| healthandher.com | 1 | 126 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | ingestible |
| im8health.com | 1 | 175 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | ingestible |
| megelin.com | 1 | 399 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | device/other |
| nourial.com | 1 | 397 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | ingestible |
| shop.organicburst.com | 1 | 175 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | ingestible |
| slenderflora.com | 1 | 279 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | ingestible |
| thepurest.co | 1 | 118 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | ingestible |
| uk.elavate.com | 1 | 307 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | ingestible |

Read this table with care: nuyubeauty.com (facial hair), trynutrivance.com (hair thinning), megelin.com (neck wrap), wilderglow.com (wild yam cream) and 5 of Primal Queen's 8 upgraded ads (joints) are in the log because their text mentions exhaustion somewhere, but they do not sell a fix for tiredness.

---

## 3. Step 2 — the ten biggest sellers: what the landing page argues

All pages fetched 27 Dec 2026 by plain public request (no login, no bot check met). Quotes VERBATIM.

| Seller | Page the ads point to | Cause it names | Attacks another cause or fix? | Leads with |
|---|---|---|---|---|
| **Primal Queen** (29 ads in the 209; 14 point here) | https://primalqueen.com/pages/beef-organs-for-perimenopause | Nutrients used up faster: "B vitamins, iron, copper, zinc, and CoQ10 are consumed more quickly during this time. When those stores are already low, every symptom gets louder and harder to manage." | **Yes.** "Why Organ Superfoods CRUSH Green Juice"; story line "She tried hormone therapy, supplements, everything the internet told her to try. Nothing really worked." | **Identity + proof**, then the cause. "STOP SETTLING" / "Perimenopause Doesn't Have to Feel Like Losing Yourself" / "1M+ Women Served" / "365-Day Money Back Guarantee" / "Health-conscious queens who are ready to take control of their health & unleash their inner queen." |
| Primal Queen, second page (5 ads) | https://primalqueen.com/pages/tiktok | Real-food nutrients absorb better: "Because they come straight from the source, vitamins and minerals in beef organs are absorbed more efficiently." | **Yes.** "I Tried Everything From:" · "Nasty green drinks that over promise and under deliver" · "Or… they’ll sell you isolated vitamins, multivitamins, and greens powders that sound impressive on the label" | **Identity.** "That’s when Primal Queen movement was born (which is now an army of thousands of Queens that have taken back their health)." |
| **Needed** (3 ads) | https://thisisneeded.com/products/perimenopause-multivitamin | Hormone shift raises nutrient need: "As hormones shift, nutrient demands increase." | **Yes** — other multivitamins: "Unlike most women’s vitamins, we don’t rely solely on national nutrition standards such as the RDA and DRI, which are often based on bare minimums, and lack research on women’s specific needs." | **Mechanism (upgraded multivitamin).** "22 nutrients in just 2 capsules to support the hormonal shifts and heightened nutrient demands of perimenopause." |
| **Ritual** (1 ad) | https://ritual.com/products/perimenopause-health (the ad URL https://ritual.com/collections/perimenopause-support/products/perimenopause-health is the same product) | Hormone balance: "Daily Hormone Balance: Support healthy levels of estrogen, progesterone, follicle stimulating hormone (FSH), and luteinizing hormone (LH) with Shatavari extract.*" | **No.** Positions as "Hormone-Free Symptom Relief". | **Mechanism + proof.** "Featuring a clinically studied form of Shatavari"; on-page reviews are marked as given "in exchange for an incentive". |
| **The 'Pause Life** (6 ads) | https://thepauselife.com/ · https://thepauselife.com/collections/supplements · https://thepauselife.com/products/fiber-gdx | Nutritional gaps ("Rooted in our food-first philosophy"); the brand's longest text ad names declining hormones: "they were experiencing the effects of shifting and declining hormones, and no one had connected the dots." | **In the ad, yes** (against misdiagnosis): "We were trained to look everywhere but the ovaries." **On the pages, no.** | **Authority + identity/community.** "Join the thousands of women who trust Dr. Mary Claire and The ‘Pause Life." · "I feel seen. Completely the opposite of how I feel after talking with doctors." · "women in midlife deserve nothing less" · "Women deserve evidence-based care at every stage of life." Many headings on these pages are images and were not read. |
| **Happy Mammoth** (2 ads) | https://store.happymammoth.com/pages/feel-balanced | Cortisol: "As Women Age, Their Bodies Produce Up To 20% MORE Cortisol (Stress Hormone) Every Single Year…" · "If that ever happened to you, it’s not your fault. These are symptoms of too much cortisol in the body…" | **Yes.** "Diet and exercise just won’t cut it anymore." · "But won’t totally fix cortisol spiking in the body… or the rapid downfall of your ‘slim’ hormones..." | **Proof, then mechanism.** "See How 1.4 Million Women Over 40 Say Goodbye To Cortisol Weight, Puffy Face & Stubborn Belly Fat in just 3 seconds per day" · "Lower cortisol by up to 44%" · "We’ve created the world’s first and only 100% natural formula…" The page is weight-led; tiredness is secondary ("They feel exhausted and snappy during the day…"). |
| **O Positiv / MENO** (2 ads) | https://opositiv.com/products/meno-vaginal-moisture-capsules | Estrogen decline: "Estrogen is the key driver for maintaining vaginal tissue structure." | **No.** | **Mechanism.** Off-problem: the page sells vaginal moisture, not energy. |
| **Black Girl Vitamins** (0 ads in the 209; 8 ads in the wider capture, longest 136 days) | https://blackgirlvitamins.co/products/peri-meno-chill | Unpredictable hormones plus gut: "Perimenopause disrupts gut health and the microbiome. Most formulas ignore this entirely. This one doesn't." | **Yes** — other formulas: "Not Menopause. Perimenopause. Most supplements treat them the same. This one doesn't." | **Upgraded mechanism + identity.** "Built Different. Here's Why." · "Black women enter perimenopause up to 2 years earlier. This formula accounts for that from the start." The page targets mood, stress and hot flashes, not energy. |
| **Bonafide** (0 ads in the 209; 4 in the wider capture, longest 100 days) | https://hellobonafide.com/pages/product-revaree-plus | Lower estrogen (vaginal dryness) | **No.** | **Proof.** "Bonafide products are recommended by 13,000+ doctors" · "In a clinical trial, 100% of women experienced dryness relief." Off-problem. |
| **WelleCo** (23 ads) | AU: https://welleco.com.au/pages/tse-peri · US: https://welleco.com/pages/get-the-super-elixir-menopause now redirects to https://www.welleco.com/products/welleco-super-elixir-greens | AU page: hormone decline plus depleted nutrition: "As women move through perimenopause, the hormones that shaped our twenties and thirties begin to decline." · "Modern diets, depleted soils and the daily demands of midlife mean the vitamins, minerals, adaptogens and botanicals the body leans on most are almost always in short supply." US page: none named. | **AU: yes.** "This isn’t “just ageing.”" · "A cupboard full of supplements and no clear sense that any of them are working." **US: no.** | **Proof.** AU headline: "“The first thing for perimenopause that’s actually worked.”" · "96% report steadier energy within 4 weeks*". US: "24,370 VERIFIED REVIEWS" · "Australia's original daily all-in-one greens powder that enhances energy, improves gut health and clears skin." |
| **Ferritin Fish** (8 ads, all 1–28 days) | https://www.ferritinfish.com/pages/perifati5rsns | Iron: "tiredness that sleep doesn't touch has a second suspect. It isn't only your hormones. Very often, it's your iron." | **Yes — both an older cause and an older fix.** "It Might Not Be “Just Perimenopause”" · "Pills Hit Your Stomach All at Once (That's Why You Quit)" · "Not All Iron Is Created Equal" | **Upgraded mechanism.** "You don't need another pill or another routine. You might just need a steady supply of the one mineral perimenopause quietly drains." |

**Tally (DATA):** 6 of the 10 sellers' pages attack an older cause or fix (Primal Queen, Needed, Happy Mammoth, Black Girl Vitamins, WelleCo AU, Ferritin Fish); 7 if The 'Pause Life's ad is counted. Page leads: proof-first 3 (Happy Mammoth, WelleCo, Bonafide); mechanism-first 5 (Needed, Ritual, O Positiv, Ferritin Fish, Black Girl Vitamins); identity/authority-first 2 (Primal Queen, The 'Pause Life) — and both of those still name a cause further down.

**NOT PROVEN:** that Bonafide or O Positiv advertise to tiredness at all. Their public Meta Ad Library pages on 27 Dec 2026 showed vaginal-dryness, libido and sleep ads only (Bonafide: 26 of ~68 active ads loaded; MENO Vitamins: all 12 loaded).

**Extra check, outside the 209 (public Meta Ad Library pages, US, active ads, read 27 Dec 2026):**
- Happy Mammoth (https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=US&view_all_page_id=1343771369029582, ~81 active, first 24 loaded): 9 of 24 open "Feeling exhausted, wanting to cry, and punch everyone? That's cortisol. Poor sleep, hot flashes, and feeling "off"? That's low estrogen." (started 23 Aug 2026 → 126 days) — mechanism. 1 opens "“You’re just stressed.” “You’re too emotional.” “You’re too young for that.” 🙄" — upgraded mechanism. The other 14 are testimonials, mostly about weight and cellulite.
- Ferritin Fish (…view_all_page_id=1380330445161295, ~110 active, first 30 loaded, all started 14–20 Dec 2026): every text ad sets the product against iron pills, e.g. "You already know your iron's low. So why are iron pills and powders still not working?" and "If iron pills wrecked your stomach, you're not alone."
- Needed (…view_all_page_id=160152787907581, ~200 active, first 30 loaded): the perimenopause ad is "Your body’s changing, your multivitamin should too." — upgraded mechanism. In lane A1's wider capture that text runs as 34 ads, longest 222 days.
- The 'Pause Life (lane A1 wider capture, 21 more US ads, 20 distinct, longest 921 days): first-person doctor-authority ads, e.g. "I wish I could tell you that HRT was the magical wand…", headline "Rituals, Not Miracles". Authority-led with a cause, not identity in place of a cause.
- WelleCo (wider capture): "Thousands of women are ditching their "pill graveyards" for the one thing that actually works." and "It's not you, it's your cortisol."

---

## 4. Step 3 — every cause/mechanism in the market

**How counted:** "Advertisers / ads" = the cause word appears anywhere in the ad's text, headline or description, across the 209 ads / 59 advertisers (my regex; it also catches plain ingredient mentions, so treat it as an upper bound) — DATA. "Framed as an upgrade by" = advertisers whose ad I read and classed as upgraded mechanism leaning on that cause — hand-read.

| Cause / mechanism | Advertisers | Ads | Framed as an upgrade by (and against what) |
|---|---|---|---|
| Hormones shifting or declining (estrogen, progesterone) | 36 | 99 | megelin.com (against "just from stress") · The 'Pause Life (against misdiagnoses) · Loaded Rush (against water/electrolytes) · Primal Queen and lyndicohen.com (against "just eat less" / diet advice) · raena.com (against standard bloodwork) · wilderglow.com (against diluted wild yam creams). **This is the base explanation everyone has heard; it is also the one other advertisers attack.** |
| Nutrient depletion / gaps / whole-food nourishment | 14 | 69 | Primal Queen (against synthetic isolates, greens, single-focus joint supplements) · Needed (against the grocery-store multivitamin) · WelleCo (against "feeling your age" and "just taking a vitamin") · titannutritionlabs.com (against "the medication attacking your hair") |
| Absorption / bioavailability / real food vs synthetic | 11 | 28 | Primal Queen · Ferritin Fish (vitamin C, small steady doses vs pills) · wilderglow.com. By nature an upgrade claim: "the form that actually absorbs". |
| Cortisol / stress hormone | 8 | 11 | WelleCo ("That's not just stress, it's high cortisol.") · im8health.com ("The Problem Was Not Calories.") · mynumy.com (against sleep hygiene, magnesium, sleep aids). Also Happy Mammoth's landing page. |
| Iron / ferritin | 8 | 18 | Ferritin Fish, 8 ads (against "just perimenopause"/hormones, and against iron pills). eknest.com sells a hematite bracelet on "It was that my iron was stuck." |
| Gut / microbiome / digestion | 8 | 29 | Not framed as an upgrade in any sampled ad. (Black Girl Vitamins does so on its page.) |
| Cellular energy / mitochondria / NAD / urolithin A / red light | 8 | 39 | Not framed as an upgrade. Timeline (20 ads) leads with a bigger claim: "The only clinically proven Urolithin A". |
| Magnesium | 8 | 9 | No. |
| Collagen (ingredient, rarely given as a cause of tiredness) | 8 | 19 | No. |
| Inflammation | 6 | 29 | nuyubeauty.com (against waxing; facial hair, off-problem) · megelin.com |
| Nervous system / vagus nerve | 6 | 7 | mynumy.nl ("They told me perimenopause insomnia was "just hormones" and handed me another supplement.") |
| Sleep quality / deep sleep / melatonin | 6 | 6 | snoozeband.co.uk attacks "supplements, melatonin, and sleep teas" without naming a cause. |
| Blood sugar / insulin | 5 | 11 | Glov ("That wall you hit every afternoon isn't your age. It's a blood-sugar swing…") |
| Thyroid | 5 | 7 | betterlifedoctor.com (headline "It’s Not Just Menopause") |
| Adaptogens (ashwagandha, rhodiola, maca, shatavari) | 4 | 6 | No. |
| Hydration / electrolytes ("cellular dehydration") | 3 | 4 | Loaded Rush ("not drinking more water, it's not electrolytes, and it's definitely not Liquid IV") |
| Traditional/energy explanations (meridian, magnet, hematite, TCM) | 3 | 3 | korijewels.com and eknest.com (against normal bloodwork and supplements that failed) |
| Creatine | 2 | 2 | No. |
| DHT (hair) | 1 | 6 | No. Off-problem. |
| Testosterone | 1 | 1 | No. |
| No cause word anywhere in the ad | — | 21 | — |

**Summary (DATA):** 20 distinct causes. 11 of them are framed by at least one advertiser as an upgrade on an older cause or fix. Of the 72 upgraded-mechanism ads, 45 (17 advertisers) attack an older **product or fix**, and 31 (10 advertisers) attack an older **explanation**; 4 do both.

**Upgrade framings already in use — VERBATIM first lines**
- Against the hormones-only explanation: Ferritin Fish — "Perimenopause fatigue gets blamed on hormones. But heavier periods drain iron faster than food can replace it, and the usual iron pills are so hard on your stomach that most women quit." · betterlifedoctor.com — "Blaming menopause for the weight, the exhaustion, and the brain fog? It might not be only menopause." · mynumy.nl — quoted above.
- Against age, stress or calories as the explanation: Glov, WelleCo, im8health.com — quoted above.
- Against other supplements: Needed — "This isn’t your grocery store multivitamin." · Primal Queen — "Your body absorbs vitamins best when they come from real food, not synthetic isolates." · snoozeband.co.uk — "supplements, melatonin, and sleep teas rarely move the needle." · wilderglow.com — "That's because most wild yam products cut corners — diluted extract, wild yam buried at the bottom of the ingredient list, and concentrations too weak to matter." · eknest.com — "I spent $500 on supplements." "Nothing worked."
- Against her own failed attempt: Ferritin Fish — "If you've tried iron for your perimenopause fatigue, you probably have a drawer like this."

---

## 5. Step 4 — burned-buyer language in reviews and forums

**Rows counted:** peri/menopausal women only — rows whose `buyer_group` says perimenopause or menopause (stated, suspected, or posted in a peri/menopause community), plus reviews of menopause supplements. DATA.

| Source | Rows (denominator) | Lane's own `burned = yes` tag | My hand-checked count of generalised burned language | Rate |
|---|---|---|---|---|
| Reviews (`B-reviews.csv`) | 432 | 35 | **30** | **6.9%** |
| Forum, non-Reddit (`C-social.csv`: dcurbanmom.com 111, public Facebook groups 97) | 208 | 3 | **5** | **2.4%** |
| Forum, Reddit — **on hold, counted only, not quoted** | 343 | 6 | 11 by tag-or-keyword, not hand-checked | 3.2% |

"Generalised burned language" = she says she has tried many things, nothing works, it is a scam/rip-off/"just another", or she bought as a skeptic or in desperation. A separate, weaker signal — "this one product did nothing / waste of money" with no statement about others — appears in roughly 70 more review rows (24 hand-checked, 46 keyword-only and NOT hand-verified).

**Who the 30 review rows are (DATA):** 20 are 5★ and 8 are 1★ (1 is 4★, 1 unrated). 20 of 30 sit on the seller's own site (AgeMate 7, Rho 5, Bonafide 5, Black Girl Vitamins 2, Cata-Kor 1), where the brand chooses what shows; 9 are Trustpilot, 1 Amazon. 13 of 30 state perimenopause (13 of the 121 rows that state perimenopause = 10.7%).

**Bias to keep in mind:** the review sample was built to over-weight complaints (136 of the 432 rows are 1★), which should push burned language up, yet it is 6.9%. Most of the burned lines are the "I tried everything, then this worked" opening of a happy review on the seller's page. That is the story sellers like to display; it shows the story is familiar, not how common real disbelief is.

**Related tag (DATA, weaker):** `failed_solution` is filled in for 184 of 432 review rows and 74 of 208 non-Reddit forum rows. In reviews the tag often points at the reviewed product itself, so it overstates "she tried other things first".

**The same language inside the ads (DATA):** 45 of 209 ads, from 17 of 59 advertisers, name an older product or fix as having failed. Advertisers are writing the burned buyer into their copy more often than buyers say it themselves in the rows collected.

**Verbatim examples, non-Reddit**

1. "I have had hot flushes for 26 years and have tried Black Clover, Red Clover, Menopace etc etc nothing works only HRT and I cannot take that. Save your money Ladies, just so fed up with people making money out of someone’s misery!!!" — B-0531 · Trustpilot · 1★ · 2021-04-04 · stage not stated in the row (menopause-supplement review) · independent review site · https://www.trustpilot.com/reviews/6069e5fef85d75087047c0c5 · VERBATIM (excerpt of a longer post)
2. "I’ve been going through the menopause for 6 years & have bought numerous products to help but nothing works!!." — B-0548 · Trustpilot · 1★ · 2022-09-14 · menopause_or_post · independent review site · https://www.trustpilot.com/reviews/6321b7127f7a8621ee5b4cac · VERBATIM (excerpt of a longer post)
3. "Been on this stuff for 4 months, I’m tired, bloated, have not lost a pound. Just another way to rip off women!" — B-0570 · Trustpilot · 1★ · 2025-01-29 · stage not stated in the row (menopause-supplement review) · independent review site · https://www.trustpilot.com/reviews/679aa5a63480eabf04284a72 · VERBATIM (excerpt of a longer post)
4. "This feels like just another product targeted to women that falls short." — B-0584 · Trustpilot · 1★ · 2025-08-01 · perimenopause_stated · independent review site · https://www.trustpilot.com/reviews/688cd092dca987e8224e6c0d · VERBATIM (excerpt of a longer post)
5. "My doctor recommended these to help with my severe hot flashes after trying just about everything else on the market for the last nine years, including prescription drugs. Sorry to say that after six months I'm giving up." — B-0692 · hellobonafide.com (Yotpo on-site reviews) · 1★ · 2022-05-05 · stage not stated in the row (menopause-supplement review) · brand-hosted review (the seller controls what is shown) · https://yotpo.com/go/hVqyfVi2 · VERBATIM (excerpt of a longer post)
6. "As a perimenopausal woman and a sucker for instagram marketing, I have (I realised today!) a blue Ikea bag full of supplements, herbal teas and apparently magic potions that all claim to fix whatever it is that I’m going through." — B-0104 · agemate.com (Judge.me on-site reviews) · 5★ · 2026-02-14 · perimenopause_stated · brand-hosted review (the seller controls what is shown) · https://agemate.com/products/daily-longevity-blend · VERBATIM (excerpt of a longer post)
7. "As a 52 year old in perimenopause, I've tried so many supplements to try and help me with my energy levels" — B-0111 · agemate.com (Judge.me on-site reviews) · 5★ · 2026-05-31 · perimenopause_stated · brand-hosted review (the seller controls what is shown) · https://agemate.com/products/daily-longevity-blend · VERBATIM (excerpt of a longer post)
8. "I am on trezepitide and also perimenopausal I have been exhausted for YEARS, nothing helped. The kind of tired sleep will not touch! I ordered this thinking it would go onto the shelf of things I have tried" — B-0288 · cata-kor.com (Judge.me on-site reviews) · 5★ · 2026-02-26 · perimenopause_stated · brand-hosted review (the seller controls what is shown) · https://cata-kor.com/products/nad-advanced-500mg · VERBATIM (excerpt of a longer post)
9. "I’m in perimenopause Maine symptom is fatigue despite being on HRT with estrogen and progesterone nothing seemed to help." — B-0323 · rhonutrition.com (Judge.me on-site reviews) · 5★ · 2025-12-09 · perimenopause_stated;athlete_or_gym · brand-hosted review (the seller controls what is shown) · https://rhonutrition.com/products/liposomal-nad-3-pack · VERBATIM (excerpt of a longer post)
10. "I was skeptical at first thinking this product would just be another gimmick trying to steal my money!" — B-0130 · agemate.com (Judge.me on-site reviews) · 5★ · 2026-11-21 · menopause_or_post · brand-hosted review (the seller controls what is shown) · https://agemate.com/products/daily-longevity-blend · VERBATIM (excerpt of a longer post)
11. "I'm peri and permanently exhausted have tried all sorts but nothing seems to help" — C-0536 · facebook group: HerSpace Perimenopause & Menopause Support Group · no star rating · 2025-02-18 · perimenopause_stated · public forum/group post · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/997249168950303/ · VERBATIM (excerpt of a longer post)
12. "I feel like I've consumed all the BS and tried it all. But at the end of the day, I feel better when I get back to my baseline of no meds no supplements and more mindfulness." — C-0645 · dcurbanmom.com · no star rating · 2026-07-11 · peri_meno_community_unstated · public forum/group post · https://www.dcurbanmom.com/jforum/posts/list/1332023.page#32385498 · VERBATIM (excerpt of a longer post)
13. "I tried every supplement under the sun to no avail" — C-0496 · facebook group: HerSpace Perimenopause & Menopause Support Group · no star rating · 2026-08-03 · peri_meno_community_unstated · public forum/group post · https://www.facebook.com/groups/herspaceperimenopauseandmenopausesupport/posts/1417911393550743/ · VERBATIM (excerpt of a longer post)
14. "Too many people trying to monetize it now." — C-0471 · dcurbanmom.com · no star rating · 2026-09-23 · peri_meno_community_unstated · public forum/group post · https://www.dcurbanmom.com/jforum/posts/list/1341073.page#32737429 · VERBATIM (excerpt of a longer post)

---

## 6. Step 5 — the level, the confidence, and what the rule implies

### Level: 4 (late). INFERENCE from the DATA above.

**For Level 4**
- Upgraded mechanism is the largest bucket by ad (72 of 209) and by advertiser (most-used lead for 20 of 59; used at least once by 23 of 59).
- It holds among ads that are still being paid for: 34 of 93 at 90+ days; 20 of 40 at 180+ days.
- Among ads whose text names perimenopause, it is 58 of 134 (43%), most-used lead for 18 of 43 advertisers.
- 6 of the 10 biggest sellers' landing pages attack an older cause or fix.
- The base mechanism is saturated: "hormones" appears in 99 ads from 36 advertisers, and at least three advertisers now open by saying it is not just hormones.

**Against Level 5**
- Identity leads: 13 of 209 ads, 5 of 59 advertisers, longest run 54 days, none at 90+.
- Where identity does appear on the big sellers' pages (Primal Queen's "Queens", The 'Pause Life's doctor-led community, Black Girl Vitamins), it sits on top of a named cause. Nobody found is selling identification *instead of* a mechanism.
- Generalised disbelief is rare in the buyer rows: 6.9% of reviews, 2.4% of non-Reddit forum posts.

**Against Level 4 — why confidence is only moderate**
1. **The strict reading does not give upgraded mechanism the lead.** On first two lines alone: plain claim 50, upgraded 47, opener 36, mechanism 34, bigger 31, identity 10. Upgraded wins only after resolving openers, and one Primal Queen text supplies 16 of the 25 openers that resolve to it.
2. **On the exact problem, long-running ads are mostly simple claims.** Of the 42 ads that run 90+ days *and* name tiredness or energy in the first two lines: plain claim 19, bigger claim 17, upgraded 5, mechanism 1. Those are WelleCo testimonials, Timeline's "only clinically proven", Happy Healthy You testimonials under the headline "#1 Perimenopause Formula Backed By 6,365+ Reviews", and Walmart/PlusOne menopause patches. Established brands with reviews, a celebrity founder or a patented ingredient are still paying for claim-plus-proof ads. Whether a new brand with none of those can do the same is NOT PROVEN.
3. **Ingestible products only** (168 ads): upgraded 49 leads plain claim 42 and mechanism 34; by advertiser, mechanism (14) beats plain (11) and upgraded (10).
4. **Off-problem long-runners inflate the 90+ upgraded count.** 19 of the 34 are facial hair (nuyubeauty.com 11), joints (Primal Queen Marrow 5) and hair loss (trynutrivance.com 3).
5. **Sampling.** Keyword-built sample, text not video, one coder, six truncated texts.

**How confident the data lets me be**
- Not Level 1–2 as the market's stage: high. 37 of 59 advertisers lead mostly with a mechanism or an upgraded one.
- Not Level 5: moderate to high. Both tests the playbook names (identity leads; burned snippets) come back low. The gap is video hooks and the on-hold Reddit rows.
- Level 4 rather than Level 3: moderate. Upgraded is ahead of plain mechanism in every cut by ad (72 vs 40 overall; 34 vs 15 at 90+ days; 21 vs 19 in tiredness-led ads), but by advertiser the gap is narrow (20 vs 17), and on ingestibles mechanism is ahead by advertiser.

### What the playbook's rule for this level says the lead should be

- §8, VERBATIM: "Level 4: create a BETTER mechanism, or an upgraded version of the previous one."
- §13 step 6, VERBATIM: "Stage 4 → it must be an **upgraded** mechanism that explains why the mechanisms already in the market fall short" (for comparison: "Stage 5 → the mechanism carries the identity rather than leading").

Applied to this market (INFERENCE):
- The lead has to explain why the explanations she has already heard fall short. The one to beat is "it's your hormones" (36 advertisers). A plain "here's the cause" is a Level 3 lead and 19 advertisers already run one.
- Several upgrades are already taken and would not be new to her: cortisol (8 advertisers), nutrient depletion / real-food absorption (14 and 11), iron (Ferritin Fish, 8 ads), blood sugar (Glov), thyroid (betterlifedoctor.com), nervous system (mynumy.nl), cellular dehydration (Loaded Rush). §13 step 6 asks for each candidate to be checked against this "TAKEN" list.
- Proof has to travel with the mechanism. The long-running tiredness ads are proof-led, and three of the ten big sellers' pages open on proof.
- Identity belongs as a supporting layer (as Primal Queen and The 'Pause Life use it), not as the lead. The data do not support leading with identity alone: no identity-led ad in the sample has lasted 90 days.

---

## 7. NOT PROVEN

- That video ads open the same way their text does (spoken hooks not captured).
- That any long-running ad is profitable; run length shows continued spend only.
- That the 209 ads represent the whole US market; they are a keyword-built sample.
- The class of the Needed image ad with no primary text (marked unclear).
- The cause revealed in three truncated story ads (cinabella.com, nourial.com, trynutrivance.com).
- That Bonafide or O Positiv advertise to tiredness.
- The ~46 keyword-only "this product did nothing" review rows (not hand-checked).
- Anything about Reddit beyond the held counts; TikTok was not examined.
- Whether a new brand without reviews or authority can run the plain-claim ads the established brands run.

## 8. Tool use

- Firecrawl: **5 credits** (five public Meta Ad Library pages: Needed, Happy Mammoth, MENO Vitamins, Bonafide, Ferritin Fish; 1 credit each). Limit was about 80.
- WinningHunter: 0 credits (used lane A1's existing capture).
- 14 landing pages by plain public request, all HTTP 200. No login, captcha, bot check or sign-up met or passed.
- Reddit rows were counted and not quoted.

---

## Appendix — all 97 distinct ad texts, classified

Columns: "First two lines" is the strict class; "After reading on" resolves openers. First lines are VERBATIM from the log, cut at 120 characters where marked […].

| # | Advertiser | Ads | Days running (min–max) | First two lines | After reading on | Set against (if upgraded) | Tiredness in first two lines | First line of ad text (verbatim, cut at 120 characters) | Longest-running ad |
|---|---|---|---|---|---|---|---|---|---|
| 0 | amzn.markable.ai | 3 | 74–76 | plain claim | plain claim | — | yes | On sale 🔥Click the "Shop Now" button to buy now - grab it before it's gone. // ✨ Real Talk: I’m post-menopause now, so I […] | https://www.facebook.com/ads/library/?id=2307843550033900 |
| 1 | au.euyansang.com | 1 | 38 | opener | mechanism | — | yes | Menopause Hits Every Woman Differently. Why? | https://www.facebook.com/ads/library/?id=1708327044638134 |
| 2 | avanterahealth.com | 7 | 2–23 | plain claim | plain claim | — | no | Ladies, a pharmacist's take: prescriptions aren't the only option for focus. 💊🚫 | https://www.facebook.com/ads/library/?id=1139846808662964 |
| 3 | betterlifedoctor.com | 1 | 144 | upgraded mechanism | upgraded mechanism | "only menopause" / hormones | yes | Blaming menopause for the weight, the exhaustion, and the brain fog? It might not be only menopause. Your thyroid and ho […] | https://www.facebook.com/ads/library/?id=1030952996521542 |
| 4 | brickhousenutrition.com | 1 | 216 | mechanism | mechanism | — | no | Did you know that creatine is even more important for women than men since our bodies produce 70-80% less of it!? | https://www.facebook.com/ads/library/?id=831465899581139 |
| 5 | buysoluma.com | 1 | 23 | mechanism | mechanism | — | yes | If menopause hit... and suddenly nothing worked anymore, you're not imagining it. For many women, menopause is accompani […] | https://www.facebook.com/ads/library/?id=2392965587775069 |
| 6 | cinabella.com | 1 | 0 | opener | upgraded mechanism | menopause-shelf products she already tried (reveal cut off) | yes | Perimenopause vasomotor symptoms are hot flashes and night sweats. Nobody told me they'd leave me this tired and exhaust […] | https://www.facebook.com/ads/library/?id=2586860625145842 |
| 7 | drinkwildtype.com | 1 | 81 | plain claim | plain claim | — | yes | What if the 3am wake-up was not just something you had to ride out? What if perimenopause did not get to own your nights […] | https://www.facebook.com/ads/library/?id=959766673152541 |
| 8 | eknest.com | 1 | 1 | opener | upgraded mechanism | low-iron explanation; "$500 on supplements" | yes | My husband found me crying in the Target parking lot at 9:47 PM. | https://www.facebook.com/ads/library/?id=1834647491137221 |
| 9 | encha.com | 1 | 18 | plain claim | plain claim | — | yes | Coffee hits different during menopause — and not in a good way. 😵‍♀️ | https://www.facebook.com/ads/library/?id=1124061893449066 |
| 10 | exohwellness.com | 1 | 41 | opener | mechanism | — | no | ✨ Perimenopause belly? Bloating? Feeling like your body is changing overnight? | https://www.facebook.com/ads/library/?id=1050166734754636 |
| 11 | Ferritin Fish | 2 | 27–28 | upgraded mechanism | upgraded mechanism | "just perimenopause" / hormones | yes | Exhausted. Brain fog. Racing heart. Out of breath on your own stairs. | https://www.facebook.com/ads/library/?id=2365433960662598 |
| 12 | Ferritin Fish | 1 | 28 | upgraded mechanism | upgraded mechanism | iron pills | yes | If you've tried iron for your perimenopause fatigue, you probably have a drawer like this. | https://www.facebook.com/ads/library/?id=2220380692220526 |
| 13 | Ferritin Fish | 1 | 27 | upgraded mechanism | upgraded mechanism | hormones / age / stress | yes | If you're in perimenopause and so tired that sleep doesn't touch it, you've probably been told it's your hormones, your  […] | https://www.facebook.com/ads/library/?id=2973460493025786 |
| 14 | Ferritin Fish | 2 | 27 | upgraded mechanism | upgraded mechanism | hormones; iron pills | yes | Perimenopause fatigue gets blamed on hormones. But heavier periods drain iron faster than food can replace it, and the u […] | https://www.facebook.com/ads/library/?id=1859270678411866 |
| 15 | Ferritin Fish | 1 | 27 | upgraded mechanism | upgraded mechanism | iron taken the old way | yes | If you've tried iron for your perimenopause fatigue and it never stuck, it might not have been the iron. It might have b […] | https://www.facebook.com/ads/library/?id=1645368643804349 |
| 16 | Ferritin Fish | 1 | 1 | upgraded mechanism | upgraded mechanism | "a sleep problem" | yes | You went to bed at 10. You slept through. And you still woke up feeling like there's an elephant on your chest. | https://www.facebook.com/ads/library/?id=4033112340317559 |
| 17 | Glov | 6 | 160–161 | mechanism | mechanism | — | no | Are you tired of seeing more hair in your brush than on your head? You're not alone. Perimenopause hair loss is real — a […] | https://www.facebook.com/ads/library/?id=992143547150617 |
| 18 | Glov | 1 | 149 | upgraded mechanism | upgraded mechanism | "your age" | yes | That wall you hit every afternoon isn't your age. It's a blood-sugar swing that's been quietly running your day for year […] | https://www.facebook.com/ads/library/?id=27324573033888982 |
| 19 | Glov | 1 | 70 | mechanism | mechanism | — | yes | Metabolism changes with age, but your afternoons are yours to keep. Women's bodies handle glucose differently through pe […] | https://www.facebook.com/ads/library/?id=1417319383246412 |
| 20 | goodmonk.in | 1 | 47 | mechanism | mechanism | — | yes | 45 ke baad hot flashes, fatigue, low energy, brain fog ya weakness feel ho rahi hai? 👩‍⚕️ | https://www.facebook.com/ads/library/?id=1435969968699887 |
| 21 | happyhealthyyou.com.au | 6 | 108–109 | bigger claim | bigger claim | — | yes | “I’m finally waking up with energy again… | https://www.facebook.com/ads/library/?id=2334355514001636 |
| 22 | healthandher.com | 1 | 126 | bigger claim | bigger claim | — | no | We’re the UK’s No.1 Perimenopause Supplement*, here’s why: | https://www.facebook.com/ads/library/?id=1679147469791391 |
| 23 | hughandgrace.com | 1 | 68 | plain claim | plain claim | — | yes | 3:17am again? Menopause doesn't exactly whisper. Morning and Night Supplements are formulated to support better sleep, m […] | https://www.facebook.com/ads/library/?id=1391505226434122 |
| 24 | im8health.com | 1 | 175 | upgraded mechanism | upgraded mechanism | calories / dieting | yes | Two years of tracking every calorie. Weighing food. Eating in a deficit. Exercising five days a week. And the belly got  […] | https://www.facebook.com/ads/library/?id=1737424370623839 |
| 25 | korijewels.com | 1 | 2 | opener | upgraded mechanism | bloodwork, GP, antidepressant | no | 4 sticky notes in my cabinet. All say "ask doctor." I've been asking for 2 years. | https://www.facebook.com/ads/library/?id=1472077721134024 |
| 26 | lauraposada.com | 1 | 13 | identity | identity | — | no | Nine years ago, Laura Posada was right there: alone, lost, and not knowing what to do about menopause. | https://www.facebook.com/ads/library/?id=2722377984860392 |
| 27 | lauraposada.com | 1 | 13 | mechanism | mechanism | — | no | During menopause, what the body needs in the morning isn’t what it needs at night. | https://www.facebook.com/ads/library/?id=1512557874089298 |
| 28 | Loaded Rush | 1 | 6 | upgraded mechanism | upgraded mechanism | water / electrolytes | yes | To all the perimenopausal women who drink water all day and still feel exhausted and dehydrated… | https://www.facebook.com/ads/library/?id=2157748418214187 |
| 29 | Loaded Rush | 1 | 4 | upgraded mechanism | upgraded mechanism | water / electrolytes / Liquid IV | yes | The number one solution for hydration is not drinking more water, it's not electrolytes, and it's definitely not Liquid  […] | https://www.facebook.com/ads/library/?id=4522905257973708 |
| 30 | lumitylife.co.uk | 1 | 11 | bigger claim | bigger claim | — | yes | Menopause and Perimenopause can feel like a constant battle with your own energy levels. Lumity was created to break tha […] | https://www.facebook.com/ads/library/?id=1168183389027095 |
| 31 | lyndicohen.com | 1 | 37 | opener | upgraded mechanism | diet advice (cut carbs, eat less) | yes | Weight gain, cravings and mood swings during menopause are not your fault. | https://www.facebook.com/ads/library/?id=1023842030642890 |
| 32 | maketimewellness.com | 1 | 39 | mechanism | mechanism | — | yes | Not sleeping well already? Menopause can make it harder. ✨ Our scientific advisor, Dr. Nicole Beurkens, explains how hor […] | https://www.facebook.com/ads/library/?id=4218284481638807 |
| 33 | megelin.com | 1 | 399 | upgraded mechanism | upgraded mechanism | "just stress" | no | Neck and shoulder tension isn’t just from stress… it’s from shifting hormones. | https://www.facebook.com/ads/library/?id=2562786777438577 |
| 34 | mixhers.com | 2 | 44–56 | plain claim | plain claim | — | yes | Menopause support that tastes like raspberry peach. 🍑 | https://www.facebook.com/ads/library/?id=1141360488559516 |
| 35 | mixhers.com | 1 | 16 | plain claim | plain claim | — | yes | Menopause support that tastes like raspberry peach. 🍑 Mixhers Menopause helps reduce hot flashes, support energy, and bo […] | https://www.facebook.com/ads/library/?id=1655059709396747 |
| 36 | mynumy.com | 1 | 43 | upgraded mechanism | upgraded mechanism | sleep hygiene, magnesium, sleep aids | yes | Have you noticed your 3am wake-ups getting worse, even when you're doing everything right? | https://www.facebook.com/ads/library/?id=1854242205733250 |
| 37 | mynumy.nl | 1 | 12 | upgraded mechanism | upgraded mechanism | "just hormones" / another supplement | no | They told me perimenopause insomnia was "just hormones" and handed me another supplement. But after 14 months of racing  […] | https://www.facebook.com/ads/library/?id=29936769675948126 |
| 38 | mypause.com | 3 | 5–11 | plain claim | plain claim | — | yes | What worked at 35 doesn’t always work at 45. | https://www.facebook.com/ads/library/?id=1596098688941190 |
| 39 | nourial.com | 1 | 397 | opener | upgraded mechanism | breathing, meditation, antidepressants ("just stress"); reveal cut off | no | My husband asked if I'd started taking "something" after I didn't lose it on him for leaving a wet towel on our bed. | https://www.facebook.com/ads/library/?id=1337098244559836 |
| 40 | nuropod.com | 1 | 10 | opener | mechanism | — | yes | If you’re physically exhausted but still feel wired when you try to sleep, you’re not alone. So many women describe this […] | https://www.facebook.com/ads/library/?id=1095261856895823 |
| 41 | nuyubeauty.com | 9 | 390–403 | upgraded mechanism | upgraded mechanism | waxing | no | We hope all women over 40 sees this - waxing more often won't fix facial hair. | https://www.facebook.com/ads/library/?id=3208087372682753 |
| 42 | nuyubeauty.com | 2 | 393 | upgraded mechanism | upgraded mechanism | waxing | no | We hope all women sees this - waxing more often won't fix facial hair. | https://www.facebook.com/ads/library/?id=2262358084283935 |
| 43 | opositiv.com | 2 | 8–9 | plain claim | plain claim | — | no | 5 things that saved my perimenopausal sex life 👇 | https://www.facebook.com/ads/library/?id=2660557374419317 |
| 44 | piquelife.com | 1 | 60 | mechanism | mechanism | — | yes | Your skin looks duller. Your hair feels thinner. You're exhausted by 2 PM, struggling to focus and feeling more stressed […] | https://www.facebook.com/ads/library/?id=1106771185073850 |
| 45 | Primal Queen | 3 | 380–388 | plain claim | plain claim | — | no | 𝗘𝗮𝗿𝗹𝘆 𝗕𝗹𝗮𝗰𝗸 𝗙𝗿𝗶𝗱𝗮𝘆 𝗦𝗽𝗲𝗰𝗶𝗮𝗹 🖤 Get 1 Month FREE + 𝟰 𝗙𝗥𝗘𝗘 𝗚𝗜𝗙𝗧𝗦 // "The female-focused beef organ superfoods in Primal Quee […] | https://www.facebook.com/ads/library/?id=614923844979732 |
| 46 | Primal Queen | 5 | 140–217 | upgraded mechanism | upgraded mechanism | single-focus joint supplements | no | Most joint supplements focus on just one thing. | https://www.facebook.com/ads/library/?id=35690803607233778 |
| 47 | Primal Queen | 5 | 49–180 | upgraded mechanism | upgraded mechanism | synthetic isolates / megadoses | no | Not all nutrients are absorbed the same. | https://www.facebook.com/ads/library/?id=1717658362570767 |
| 48 | Primal Queen | 16 | 12–41 | opener | upgraded mechanism | "just eat less" | no | You didn’t suddenly forget how to take care of yourself. So why does it feel like your body changed the rules? | https://www.facebook.com/ads/library/?id=2096746317680299 |
| 49 | raena.com | 1 | 23 | upgraded mechanism | upgraded mechanism | standard annual bloodwork | yes | Hormone testing beyond what your typical annual labs show can give you so much information! Most standard bloodwork give […] | https://www.facebook.com/ads/library/?id=1791830122046992 |
| 50 | ringconn.com | 1 | 22 | opener | plain claim | — | yes | Motherhood is exhausting enough…throw perimenopause into the mix and wowsers!💤 | https://www.facebook.com/ads/library/?id=2436878740472996 |
| 51 | ritual.com | 1 | 73 | plain claim | plain claim | — | no | Shop Perimenopause Health* for hormone-free, science-backed support for women experiencing perimenopausal symptoms.* | https://www.facebook.com/ads/library/?id=1964835917825080 |
| 52 | shop.miracare.com | 2 | 202–211 | mechanism | mechanism | — | no | You’re not “crazy” or “broken”—Mira has cycle answers. | https://www.facebook.com/ads/library/?id=2205998616902642 |
| 53 | shop.miracare.com | 2 | 183–196 | bigger claim | bigger claim | — | yes | Fatigue 😴 Brain fog 😵‍💫 Low sex drive 💔 84% of women over 35 felt relief when they confirmed their fertility stage with  […] | https://www.facebook.com/ads/library/?id=26979758894964911 |
| 54 | shop.miracare.com | 2 | 8–187 | opener | mechanism | — | no | Perimenopause can feel like your brain changed overnight… | https://www.facebook.com/ads/library/?id=975383285298541 |
| 55 | shop.organicburst.com | 1 | 175 | mechanism | mechanism | — | no | OVER HALF THE POPULATION ISN’T GETTING ENOUGH MAGNESIUM. HERE’S WHY 👇⁠ | https://www.facebook.com/ads/library/?id=1274082428187120 |
| 56 | shopbeam.com | 7 | 2–22 | mechanism | mechanism | — | yes | When your hormones change, it can feel like everything changes. 🥲 | https://www.facebook.com/ads/library/?id=1119018994053104 |
| 57 | shopbeam.com | 2 | 1–5 | identity | identity | — | yes | You’ve spent years taking care of everyone else. It’s okay to take care of yourself, too. 💕 | https://www.facebook.com/ads/library/?id=1174135574975395 |
| 58 | shopmetabiotics.com | 1 | 2 | mechanism | mechanism | — | yes | Nobody warned us what perimenopause does to our bodies. | https://www.facebook.com/ads/library/?id=1199557902497078 |
| 59 | slenderflora.com | 1 | 279 | plain claim | plain claim | — | yes | Menopause can feel like a full-body takeover. Bloating, cravings, hot flashes, night sweats, irritability, and low energ […] | https://www.facebook.com/ads/library/?id=919517860720438 |
| 60 | snoozeband.co.uk | 1 | 82 | upgraded mechanism | upgraded mechanism | supplements, melatonin, sleep teas | yes | Nobody warns you that perimenopause will completely wreck your sleep 🥵🛌 | https://www.facebook.com/ads/library/?id=1827067488332612 |
| 61 | store.happymammoth.com | 2 | 45 | mechanism | mechanism | — | yes | Bloated, exhausted, and just not feeling like yourself lately? 😩 | https://www.facebook.com/ads/library/?id=1156831356843038 |
| 62 | The 'Pause Life | 1 | 534 | plain claim | plain claim | — | yes | Meet the Menopause Shake—your all-in-one powerhouse for energy, gut health, and muscle support. Packed with protein, fib […] | https://www.facebook.com/ads/library/?id=1299974174852442 |
| 63 | The 'Pause Life | 1 | 460 | upgraded mechanism | upgraded mechanism | misdiagnoses (fibromyalgia, long COVID, chronic fatigue, anxiety) | yes | When I started researching The New Menopause and listening, really listening, to women on social media, I was struck by  […] | https://www.facebook.com/ads/library/?id=648253681651325 |
| 64 | The 'Pause Life | 1 | 460 | plain claim | plain claim | — | no | I wish I could get all the nutrition I need from my diet every single day—but let’s face it, modern life makes that a re […] | https://www.facebook.com/ads/library/?id=807397881849392 |
| 65 | The 'Pause Life | 1 | 278 | mechanism | mechanism | — | no | ✨ You’ve seen why fiber is a game-changer in perimenopause. Everything from steadying blood sugar to supporting gut and  […] | https://www.facebook.com/ads/library/?id=1627870845022724 |
| 66 | The 'Pause Life | 2 | 83–109 | mechanism | mechanism | — | no | If you are in perimenopause or menopause and struggling with unexplained weight gain, this one is for you. | https://www.facebook.com/ads/library/?id=1078673708140351 |
| 67 | theinia.com | 2 | 1–59 | plain claim | plain claim | — | no | MENOPAUSE MUSCLE RECOVERY JUST GOT A GLOW-UP! ❤️🔥 | https://www.facebook.com/ads/library/?id=1873939010703875 |
| 68 | thepurest.co | 1 | 118 | plain claim | plain claim | — | yes | My menopause routine comes in one easy drink 👀 | https://www.facebook.com/ads/library/?id=2131898207439466 |
| 69 | thepurest.co | 1 | 9 | opener | mechanism | — | yes | 🎶 It's the most wonderful time of the year… | https://www.facebook.com/ads/library/?id=1821163072267498 |
| 70 | thepurest.co | 1 | 5 | mechanism | mechanism | — | no | Menopause can feel overwhelming, so it's natural to look for ways to feel more like yourself again. One option you may h […] | https://www.facebook.com/ads/library/?id=2079413092708793 |
| 71 | thisisneeded.com | 2 | 70–141 | upgraded mechanism | upgraded mechanism | grocery-store multivitamin | no | This isn’t your grocery store multivitamin. | https://www.facebook.com/ads/library/?id=1818924362603453 |
| 72 | thisisneeded.com | 1 | 135 | unclear | unclear | — | no | Perimenopause Multivitamin | https://www.facebook.com/ads/library/?id=1354318490195099 |
| 73 | Timeline | 4 | 26–177 | bigger claim | bigger claim | — | yes | Going through menopause? Support muscle strength, cellular energy, and healthier aging with Mitopure®. The only clinical […] | https://www.facebook.com/ads/library/?id=27693446970266633 |
| 74 | Timeline | 6 | 122–159 | bigger claim | bigger claim | — | yes | Going through menopause? Increase muscle strength, cellular energy, and age healthier with Mitopure®. The only clinicall […] | https://www.facebook.com/ads/library/?id=1019052761100022 |
| 75 | Timeline | 10 | 1–12 | bigger claim | bigger claim | — | yes | Menopause is a new chapter. Support your body with science. As the only pure and patented Urolithin A supplement, Mitopu […] | https://www.facebook.com/ads/library/?id=1620940060051687 |
| 76 | titannutritionlabs.com | 1 | 40 | opener | upgraded mechanism | "the medication attacking your hair" | no | "I'd rather be chubby and pretty than skinny and bald any day." | https://www.facebook.com/ads/library/?id=919756457798204 |
| 77 | try.vahdam.com | 2 | 40–53 | mechanism | mechanism | — | no | Say goodbye to menopause belly fat! 😊 | https://www.facebook.com/ads/library/?id=1623528472025248 |
| 78 | trybloomin.com | 4 | 47–54 | identity | identity | — | no | Menopause took a lot from you. It doesn't get to take this too. | https://www.facebook.com/ads/library/?id=1774165166855886 |
| 79 | trynutrivance.com | 3 | 386 | opener | upgraded mechanism | biotin, Rogaine, birth control (reveal cut off) | no | I'm 42 and my hair is thinning like my grandmother's. My doctor just said "welcome to perimenopause." | https://www.facebook.com/ads/library/?id=1360508905872562 |
| 80 | uk.elavate.com | 1 | 307 | opener | plain claim | — | no | AD After turning 50 last year and starting the perimenopause, I’ve noticed such a change in how my body is feeling. | https://www.facebook.com/ads/library/?id=1521960953266903 |
| 81 | walmart.com | 2 | 120–181 | plain claim | plain claim | — | yes | Hot flashes and low energy can hit hard. Vital Menopause Patches support hot flashes, night sweats, better sleep and mor […] | https://www.facebook.com/ads/library/?id=1517915560121156 |
| 82 | walmart.com | 1 | 163 | plain claim | plain claim | — | yes | Tired of 2am wake-ups? Vital Menopause Patches support hot flashes, night sweats, better sleep and more daytime energy. | https://www.facebook.com/ads/library/?id=1239666825888900 |
| 83 | walmart.com | 1 | 119 | plain claim | plain claim | — | yes | Night sweats can wreck your sleep—and the next day. Vital Menopause Patches support night sweats while you sleep and hel […] | https://www.facebook.com/ads/library/?id=1675340980416594 |
| 84 | well-gummies.com | 3 | 3 | opener | identity | — | no | My husband asked why I was so angry all the time. | https://www.facebook.com/ads/library/?id=1212708541421537 |
| 85 | WelleCo | 1 | 295 | bigger claim | bigger claim | — | no | Imagine trying to fit 45+ premium whole foods into a single meal. You’d need a cart full of organic Barley Grass, Shiita […] | https://www.facebook.com/ads/library/?id=26107201025579338 |
| 86 | WelleCo | 1 | 295 | upgraded mechanism | upgraded mechanism | "feeling your age" / "just taking a vitamin" | no | For the woman over 45, "feeling your age" is often just a symptom of an acidic, nutrient-starved system. When you flood  […] | https://www.facebook.com/ads/library/?id=1695274584772958 |
| 87 | WelleCo | 5 | 106–198 | plain claim | plain claim | — | yes | When perimenopause hit, I was exhausted all the time and just felt so blah. I wanted to try something natural so I went  […] | https://www.facebook.com/ads/library/?id=1483620970177281 |
| 88 | WelleCo | 1 | 198 | mechanism | mechanism | — | yes | Belly fat, poor sleep, brain fog? High cortisol in perimenopause causes this. The Super Elixir helps your body stand up  […] | https://www.facebook.com/ads/library/?id=861093896742360 |
| 89 | WelleCo | 3 | 97–185 | plain claim | plain claim | — | yes | Menopause isn’t the end of feeling like yourself, it’s a new chapter. The Super Elixir™ is a plant-based, all-in-one dai […] | https://www.facebook.com/ads/library/?id=1527681715808671 |
| 90 | WelleCo | 1 | 148 | upgraded mechanism | upgraded mechanism | "just stress" | yes | Tired all day? Meno belly that won't budge? That's not just stress, it's high cortisol. The Super Elixir was formulated  […] | https://www.facebook.com/ads/library/?id=4342440449312784 |
| 91 | WelleCo | 1 | 142 | mechanism | mechanism | — | no | If you're eating well and still gaining weight, high cortisol is probably why. The Super Elixir contains adaptogens that […] | https://www.facebook.com/ads/library/?id=2883496851986245 |
| 92 | WelleCo | 1 | 140 | plain claim | plain claim | — | yes | Noticing more hair in your brush? Energy or mood fluctuations? Night sweats? Our Perimenopause Hair Protocol combines ho […] | https://www.facebook.com/ads/library/?id=1481762316989408 |
| 93 | WelleCo | 3 | 90–108 | plain claim | plain claim | — | yes | Hot flushes, mood swings, low energy, a shorter fuse — perimenopause doesn't come one symptom at a time. The Perimenopau […] | https://www.facebook.com/ads/library/?id=1068578712592079 |
| 94 | WelleCo | 3 | 11 | identity | identity | — | yes | Every stage of a woman's life deserves to be met with care. Elle Macpherson founded WelleCo to share the natural wellnes […] | https://www.facebook.com/ads/library/?id=1837911170826797 |
| 95 | WelleCo | 3 | 4 | plain claim | plain claim | — | no | Final hours of the WelleCo Black Friday sale / Get 35% off your first 3 Super Elixir subscription orders + 20% off store […] | https://www.facebook.com/ads/library/?id=1675799850654087 |
| 96 | wilderglow.com | 3 | 103–104 | upgraded mechanism | upgraded mechanism | diluted wild yam products | no | You've heard wild yam cream can help with hormones. But you've probably never felt it actually do anything. | https://www.facebook.com/ads/library/?id=27359335500333148 |
