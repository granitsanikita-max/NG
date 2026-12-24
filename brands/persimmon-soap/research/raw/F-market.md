# F-market: fact-check of docs 1 to 4 (market side), 23 Dec 2026

Scripts: `check/*.py`, separate from merge.py. Fresh ad searches used: 13 of 15 (Winning Hunter, US, read-only). Ad links: `https://www.facebook.com/ads/library/?id=` + ID.
Winning Hunter cuts most ad text at about 2,180 characters, so any text count is a minimum.

## Counts

| # | Claim | Result | Right fact | Evidence |
|---|---|---|---|---|
| 1 | 1,219 quotes and platform counts | CONFIRMED | 1,224 rows minus 5 suspected promos | counts.py |
| 2 | 94 / 7 / 44 who noticed | COULD NOT CHECK | The CSV has no "who noticed" column. The figures are in C-notes and cover social posts only | C-notes.md |
| 3 | "It is what happens most" (doc1) | CORRECTED | True only of people who posted. People who can't smell themselves would not post, as C-notes warns | C-notes.md |
| 4 | Desire roll-ups 92/54/41/36 | CONFIRMED | Same | counts.py |
| 5 | Own-age split, 86 people | COULD NOT CHECK (count) | From the age column I get 66 people: 20s 2, 30s 2, 40s 19, 50s 7, 60s 21, 70s 13, 80s 2. Middle age 60 agrees | inline script |
| 6 | Buyer groups: self 491, just-in-case 67, partner 93, care worker 25 | CONFIRMED | Same | counts.py |
| 7 | "37 self-buyers mention a husband, 6 a wife"; menopause 56 | COULD NOT CHECK exactly | 34 and 6; menopause 65 on a looser word match. Depends on wording | counts.py |
| 8 | "Only 20 quotes state [gender] (14 women, 6 men)" | CORRECTED | That is reviews only. With social: about 73 women, 15 men (some "woman" tags come from menopause) | B-notes.md, C-notes.md |
| 9 | Awareness 180/203/160/2 | CONFIRMED, label missing | Social posts only. Doc2's list uses the whole bank (182 and 31), so the docs seem to clash | counts.py |
| 10 | "302 quotes say a persimmon product worked", "85 no different" | CORRECTED | About 30 of the 302 and 8 of the 85 are Lume, Mando, PanOxyl or similar. Persimmon only: about 272 and 77 | rest2.py |
| 11 | 36 unwanted-subscription quotes | CONFIRMED | Same | rest2.py |
| 12 | 575 / 316 / 194 / 247 / 204 ad counts | CONFIRMED as word matches | See 17 and 26 for what they mean | wh/tab.out |
| 13 | 42 live / 70 "stores" | CORRECTED wording | 70 and 42 advertiser *domains*. Includes reploedge.com (a Mirai page) and Swedish-language sites; the 70 includes amazon.com and amazon.co.uk | A-longlist.md |
| 14 | Four stores "take most of the traffic" | COULD NOT CHECK | Traffic is NOT PROVEN for most of the list. The four visit figures match | A-longlist.md |
| 15 | "In 891 relevant ads" | COULD NOT CHECK | No saved file gives 891. My filter on the same saved ads: 1,563 relevant, 1,411 US | ads3.py |

## Central claim: "almost nobody runs it"

| # | Claim | Result | Right fact | Evidence |
|---|---|---|---|---|
| 16 | 1 ad shows someone noticing it herself | **CORRECTED (refuted)** | At least 75 US ad IDs from 13 sellers. 42 were live on or after 14 Dec: Kaori 20, Kakiyu 12, Qora 4, Sayaka 3, Trovon 3. The oldest live ones are 33 days old. No ad of this kind has reached 60 days | last.py, table below |
| 17 | "Family pulls away is their biggest message (316 of 575)" | CORRECTED | "From Japan" is bigger (469). The 316 counts any mention of family, a visit or a hug | wh/tab.out, wh/cls.py |
| 18 | None use "I smell like my mother" | CORRECTED | No ad has those exact words, but two sellers ran the idea (Nuvera, Odorable). Both have ended. None found live | full.py, k2.py |

**Counter-examples, read by hand**

| Seller / page | ID | Start → last seen | IDs | Sentence |
|---|---|---|---|---|
| **Kaori / Fabulous After 60** | 1881733122848163 | 20 Nov → 23 Dec, live | 11 | "The smell is real. I caught it on myself long before anyone said a word." |
| Kaori / Grandma's Glow | 1636680607924308 | 21 Nov → 23 Dec, live | 4 | "I'd catch it on my own cardigan. Musty. Old." |
| Kaori / Fabulous After 60 | 1461513645317166 | 20 Nov → 23 Dec, live | 1 | "I smell it on my own cardigan when I get dressed." |
| Kaori / Grandma's Glow | 1608157914447757 | 21 Nov → 23 Dec, live | 1 | "I pulled my cardigan collar to my nose… There it was." |
| Kaori / Fabulous After 60 | 1068973929533927 | 20 Nov → 23 Dec, live | 3 | "a smell on my collar I couldn't seem to wash off" (mainly a dry-skin ad) |
| **Kakiyu / Michelle Marchesano** | 1525102799495097 | 16 → 17 Dec | 12 | "Then last year I caught it on myself. On the collar of my cardigan, at the end of a shift." |
| Kakiyu / Michelle Marchesano | 1821262079140824 | 6 → 8 Dec | 3 | "Three years ago I smelled it on my own pillow." |
| Qora | 1475924108040650 | 19 → 21 Dec | 4 | "I caught that heavy, waxy, stale-linen smell rising off my own pajama collar and bra band before anybody else in my house ever noticed!" |
| Sayaka / Kimberly Brown | 1848034619468726 | 21 → 22 Dec | 2 | "Then somewhere after 60 I started catching it on myself." Also: "he said I smelled like his Aunt Bea" |
| Aurealface / Julie Larson | 1690568476133649 | 24 Oct → 5 Dec | 8 | "And three weeks ago I smelled the same odor on my own pillow." |
| Aomi / Michelle Harris | 1187316223678979 | 7 → 10 Dec | 3 | "There was a stale, greasy smell on my pillowcase every morning" |
| **Nuvera / Linda Morrison** (parent) | 1060715056949057 | 23 → 26 Sep, ended | 4 | "But my clothes were starting to smell like my mother's living room." |
| **Odorable** (parent) | 1594660254992983 | 16 → 29 Oct, ended | 1 | "It was the same smell. I was 60, and I'd turned into my mother's closet." |
| Odorable (parent, man) | 1700333795141537 | 26 → 29 Oct, ended | 1 | "what I smelled on my own father at that age… I'd started catching it on myself. My own collar." |
| Odorable | 3203654043161261 | 15 → 22 Oct, ended | 1 | "Three times in five years I've caught it on myself." |
| Velnora | 2109524742989797 | 30 Oct → 2 Nov, ended | 1 | "I'd already noticed it on myself: on my robe, on the collar of my good cardigan, and on my pillowcase" |

More of the same, all ended: Torvani 2548060039020487, Covebalm 2251354562457248 and 3694748127342198, Shibumi page 1520822183427562, four more Odorable ads.

## Quotes

| # | Quote | Result | Problem |
|---|---|---|---|
| 19 | Doc2 B-0312, B-0314, B-0510, B-0511, B-0513, B-0502 (twice) | CORRECTED | Lume or PanOxyl reviews, shown without saying so. B-0513 is a starred line |
| 20 | Doc4 B-0305 | CORRECTED | A Lume review about a doctor's YouTube interview, not about soap ads |
| 21 | Doc2 B-0020, B-0398, C-0056 | CORRECTED | B-0020: the soap made them smell. B-0398: the product's scent. C-0056: the daughter told him. None is self-noticing |
| 22 | Doc2 C-0039, C-0043, C-0099 | CORRECTED | About urine smell |
| 23 | Doc2 C-0132, C-0209, C-0499, C-0070 used as "Like" | CORRECTED | In the first two, persimmon soap did it. C-0499 is anti-cologne. C-0070 is about someone with no smell |
| 24 | Doc2 C-0269, C-0007, B-0153 | CORRECTED | They do not support their headings |
| 25 | Doc3 C-0025, C-0296 | CORRECTED | C-0025 crop is broken, and the writer saw no change from the soap. C-0296 is not self-blame |
| 25b | Doc1 quotes; doc4 B-0480, C-0452; most of doc3 | CONFIRMED | Fair |
| 25c | Doc2's auto-picked lists | Partly checked | I read most of the 156 picks. The clear miss is B-0530 (Mando, foot odor) listed as a pain |

## Competitors

| # | Claim | Result | Right fact | Evidence |
|---|---|---|---|---|
| 26 | "Kaori runs 204 long-running ads about families pulling away" | CORRECTED | I read the saved text of all 49 versions. About 117 of the 204 clearly show it and 17 more loosely do. About 70 do not in the visible text (dating, a nanny, a dog, a yacht) | kaori.py |
| 27 | "Uncopyable test: passes against the biggest spender" | **CORRECTED (fails)** | Kaori already runs self-noticing ads beside its family ads. The 11-ID one opens: "Aging odor is a scare tactic to convince the elderly they stink." | 1881733122848163 |
| 28 | "None of the live US ads sampled" says no subscription | **CORRECTED** | Kaori, 3 IDs, 4 Oct → 23 Dec: "you don't have to sign up for any subscription." Ironbark, 6 IDs, last seen 14 Dec: "One-time purchase." Kakiyu (to 2 Dec) and Bellavia (to 30 Nov) said "No subscription" | nosub.py; 994135933712652, 1680844210497826, 943753254946581 |
| 29 | Swarva, Kakiyu, Sap Skin default to subscription | CONFIRMED | Swarva: "Ships every 60 days at $39.99". Sap Skin checkout: "$59.99 every 2 months". Kakiyu: from the earlier cart walk; the page text alone does not show which box is ticked | offers-raw/, A-offers.md |
| 30 | Kaori policy is unused only | CONFIRMED, add context | Policy: "unworn or unused". But its product page promises a full refund if "not satisfied" within 60 days, so the two conflict | offers-raw/try-kaori.com* |
| 31 | Kakiyu refunds used bars | CONFIRMED | "You do not ship anything back. Keep the bar" | Kakiyu refund policy |
| 32 | 3 for $39.99, 6 for $59.99 are common | CONFIRMED | Swarva and Sap Skin charge exactly that | offers-raw/ |
| 33 | "Brand stores charge $8.33 to $21.97 a bar" | CORRECTED | $8.33 to $29.99 (Kakiyu single bar) | Kakiyu page |
| 34 | "Sellers… make $0.7M to $2.6M a month each" | CORRECTED | The four biggest only. Sap Skin is $125-200K, Hadaki $16-23K | A-competitors.md |
| 35 | Pre-0 KPI arithmetic | CONFIRMED | 38.79, 58.19, 30.79, 46.19, 26.79, 40.19 | recalculated |
| 36 | "After about $300: 8 or more sales, scale" (doc4) | CORRECTED | 8 sales is $37.50 each. With a $20 landed cost, 6-bar break-even is $38.19 and doc1's kill line is $26.19. 12 sales meets the kill line; 15 meets the scale line | doc1 KPI table |
| 37 | Mirai ran "it comes back" from 29 Sep, mostly stopped | CONFIRMED | 1 of 11 such IDs seen since 14 Dec | last.py |
| 38 | Kaori ran "it comes back" since 16 Sep; control ad since 9 Oct | CONFIRMED | Same. The control ad's record names no country | k2.py, full.py |
| 39 | Trends 9.3 / 51.6 / -37%, Meta 4,303, Mirai 3,831 ratings, Kakiyu 4.3 from 695 | CONFIRMED against our notes | I did not re-pull them live | E-demand.md, A-competitors.md, E-audit.md |
