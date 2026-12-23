# B-notes: product review half of the data bank

Collected 2026-12-23. 532 rows in B-reviews.csv, 174 from 1-2 star reviews. 489 rows are about persimmon products and 43 are about alternatives (Lume, Mando, PanOxyl, Hibiclens). Every count below is a script tally of B-reviews.csv unless it says otherwise.

**Read this first: these rows were picked, not drawn at random.** I took reviews that say something usable and over-sampled 1-2 stars. Part of the Trustpilot set came from searches on words such as "husband", "smell" and "difference", so it over-counts husbands and odour. The shares below describe this file. They are not market rates.

## 1. Rows per source and star band

| Source | Rows | 1-2 star | 3 star | 4-5 star | No star shown |
|---|---|---|---|---|---|
| Trustpilot, persimmon brands | 150 | 55 | 15 | 80 | 0 |
| Kakiyu store (Judge.me) (seller-hosted) | 114 | 59 | 10 | 45 | 0 |
| Amazon.com snippets (no star shown) | 94 | 0 | 0 | 0 | 94 |
| Sap Skin store (Judge.me) (seller-hosted) | 39 | 12 | 6 | 21 | 0 |
| Walmart, own reviews | 33 | 20 | 2 | 11 | 0 |
| Amazon CA/UK, full reviews | 22 | 1 | 3 | 18 | 0 |
| Amazon CA/UK snippets (no star shown) | 21 | 0 | 0 | 0 | 21 |
| Target, alternatives (syndicated from brand site) | 21 | 3 | 0 | 18 | 0 |
| Walmart, syndicated from swarva.com (seller-hosted) | 16 | 16 | 0 | 0 | 0 |
| Target, alternatives (Target's own) | 11 | 1 | 0 | 10 | 0 |
| Trustpilot, Lume | 11 | 7 | 0 | 4 | 0 |
| **Total** | 532 | 174 | 36 | 207 | 115 |

**Duplicates.** 16 Amazon snippets were dropped because the same review was already held in full. Two pairs of reviews with identical text sit in the raw seller feeds; no text appears twice in the CSV. Repeats of the same review id inside one feed were merged when parsing and were not counted.

**Share of all collected reviews, by star, before picking (whole feed, not a sample)**

| Feed | Reviews | 1 | 2 | 3 | 4 | 5 | Average |
|---|---|---|---|---|---|---|---|
| Kakiyu store | 695 | 60 | 23 | 44 | 78 | 490 | 4.32 |
| Sap Skin store | 260 | 19 | 5 | 24 | 34 | 178 | 4.33 |

## 2. Who the product is for

A row can name two people (for example self and husband), so columns can add up to more than the rows.

| Set | Rows | self | husband_or_partner | parent | gift | other_family_or_dependant | unknown |
|---|---|---|---|---|---|---|---|
| Persimmon products | 489 | 253 (52%) | 48 (10%) | 8 (2%) | 5 (1%) | 7 (1%) | 191 (39%) |
| Persimmon, without Trustpilot (removes the "husband" search bias) | 339 | 164 (48%) | 20 (6%) | 7 (2%) | 2 (1%) | 5 (1%) | 150 (44%) |
| Alternatives | 43 | 39 (91%) | 5 (12%) | 1 (2%) | 0 (0%) | 0 (0%) | 1 (2%) |

Among the 298 persimmon rows that do say who it is for: self 253 (85%), husband or partner 48 (16%), parent 8 (3%).

"Self" is tagged when the reviewer talks about their own skin, smell or use. It does not prove they meant it for ageing smell.

**Keyword check on the whole seller feeds (every review, so no picking bias).** A mention is not the same as "bought for".

| Feed | Reviews | Mentions husband, wife or partner | Mentions a parent |
|---|---|---|---|
| Kakiyu store | 695 | 10 (1%) | 3 (0%) |
| Sap Skin store | 260 | 12 (5%) | 3 (1%) |

## 3. Stated age and gender

| Age signal | Persimmon rows | Alternative rows |
|---|---|---|
| 40-49 | 1 (0%) | 2 (5%) |
| 50-59 | 1 (0%) | 0 (0%) |
| 60-69 | 6 (1%) | 2 (5%) |
| 70-79 | 8 (2%) | 0 (0%) |
| 80+ | 2 (0%) | 0 (0%) |
| calls self older, no age | 29 (6%) | 2 (5%) |
| menopause or perimenopause, no age | 3 (1%) | 14 (33%) |
| age of partner or parent only | 7 (1%) | 0 (0%) |
| unknown | 432 (88%) | 23 (53%) |

| Gender (own words only) | Persimmon rows | Alternative rows |
|---|---|---|
| woman | 10 (2%) | 4 (9%) |
| man | 4 (1%) | 2 (5%) |
| unknown | 475 (97%) | 37 (86%) |

"Woman" needs words such as "old lady smell" about themselves, "female" or "mom"; "man" needs words such as "my wife" plus "old man smell". Saying "my husband" was not taken as proof of gender. Menopause rows are left as unknown gender unless they say so.

## 4. Worked, no difference, worse, kept separate by source

"Worked" means the reviewer says smell got better or that it does the job. Rows about scent, price or delivery only are "not stated".

| Source | Rows | Worked | No difference | Worse | Cannot tell yet | Not stated |
|---|---|---|---|---|---|---|
| Trustpilot, persimmon brands | 150 | 57 | 22 | 2 | 8 | 61 |
| Kakiyu store (Judge.me) (seller-hosted) | 114 | 20 | 21 | 1 | 9 | 63 |
| Amazon.com snippets (no star shown) | 94 | 35 | 9 | 2 | 6 | 42 |
| Sap Skin store (Judge.me) (seller-hosted) | 39 | 16 | 2 | 2 | 4 | 15 |
| Walmart, own reviews | 33 | 4 | 8 | 0 | 2 | 19 |
| Amazon CA/UK, full reviews | 22 | 13 | 0 | 0 | 3 | 6 |
| Amazon CA/UK snippets (no star shown) | 21 | 10 | 3 | 0 | 0 | 8 |
| Target, alternatives (syndicated from brand site) | 21 | 16 | 3 | 0 | 0 | 2 |
| Walmart, syndicated from swarva.com (seller-hosted) | 16 | 0 | 3 | 0 | 0 | 13 |
| Target, alternatives (Target's own) | 11 | 10 | 1 | 0 | 0 | 0 |
| Trustpilot, Lume | 11 | 5 | 4 | 1 | 0 | 1 |
| **All persimmon rows** | 489 | 155 | 68 | 7 | 32 | 227 |
| **All alternative rows** | 43 | 31 | 8 | 1 | 0 | 3 |

Do not turn these into success rates: 1-2 star reviews were over-sampled on purpose. The better guide for Amazon US is its own count of reviews that mention effectiveness, in section 6 (it covers every review, but Amazon's software does the sorting).

## 5. Testing the message: "regular soap can't wash it off, and you can't smell it on yourself"

| What the reviewer says | Persimmon rows | Alternative rows | Row ids (persimmon, first 12) |
|---|---|---|---|
| Regular soap or washing failed first | 6 (1%) | 5 (12%) | B-0140, B-0151, B-0190, B-0191, B-0238, B-0322 |
| Regular soap works, persimmon felt better | 8 (2%) | 1 (2%) | B-0100, B-0110, B-0208, B-0290, B-0353, B-0362, B-0368, B-0377 |
| Smell stayed after washing (any product) | 9 (2%) | 6 (14%) | B-0025, B-0045, B-0118, B-0140, B-0166, B-0183, B-0190, B-0238, B-0349 |
| Says it is the same as ordinary soap | 23 (5%) | 1 (2%) | B-0004, B-0034, B-0051, B-0067, B-0125, B-0163, B-0166, B-0177, B-0178, B-0226, B-0258, B-0280 |
| Says the person could not smell it on themselves, or that only others can | 8 (2%) | 0 (0%) | B-0091, B-0190, B-0241, B-0281, B-0292, B-0293, B-0444, B-0491 |
| Does not know if they have the smell, or thinks they do not | 19 (4%) | 0 (0%) | B-0064, B-0070, B-0071, B-0078, B-0093, B-0107, B-0122, B-0128, B-0138, B-0192, B-0203, B-0204 |
| Told by family | 4 (1%) | 0 (0%) | B-0082, B-0147, B-0183, B-0205 |
| Partner noticed it | 5 (1%) | 0 (0%) | B-0190, B-0205, B-0210, B-0233, B-0235 |
| Asked others if they smell | 5 (1%) | 0 (0%) | B-0064, B-0070, B-0071, B-0078, B-0107 |
| Noticed their own smell | 9 (2%) | 0 (0%) | B-0070, B-0135, B-0146, B-0151, B-0231, B-0245, B-0248, B-0265, B-0365 |
| Judges it by what others say | 10 (2%) | 1 (2%) | B-0070, B-0091, B-0107, B-0183, B-0201, B-0240, B-0241, B-0302, B-0444, B-0445 |
| Bought just in case | 12 (2%) | 0 (0%) | B-0070, B-0071, B-0078, B-0093, B-0107, B-0109, B-0122, B-0138, B-0192, B-0211, B-0241, B-0337 |

Rows with at least one of "could not smell it", "told by family" or "partner noticed": 15 (3%) of persimmon rows. Rows where people noticed their own smell: 9. Both halves of the message have real quotes behind them, but few reviewers raise them unprompted, and some people say they could smell themselves.

## 6. Amazon US listings

Rating, review count, "bought in past month" and price as shown on 2026-12-23 at https://www.amazon.com/s?k=persimmon+soap+for+old+people+smell. "+" is Amazon's own rounding. Rows marked * were also opened as product pages, and the last column comes from the "Customers say" box there (DATA: Amazon's own software sorts these).

| ASIN | Listing | Stars | Reviews | Bought in past month | Price | Effectiveness mentions, positive / negative |
|---|---|---|---|---|---|---|
| B0DP37D91R* | Mirai bar | 4.4 | 3,831 | 20K+ | $19.95 | 888 / 160 |
| B0D4LX75GN* | yoniagood soap, 3-pack | 4.4 | 3,387 | 10K+ | $9.99 | 567 / 86 |
| B0DKFYGB62* | Mirai body wash | 4.4 | 2,899 | 9K+ | $29.95 | 588 / 98 |
| B0GFMMW31V* | NXPPYY soap, 5-pack | 4.2 | 1,288 | 7K+ | $7.99 | 184 / 55 |
| B0GXVQ4C5Y | Soap, 5-pack | 4.3 | 363 | 5K+ | $6.19 |  |
| B0DMVTTHRV* | wigarjur body wash | 4.4 | 1,536 | 5K+ | $9.99 | 192 / 39 |
| B0FW4P17GP | Body wash | 4.4 | 1,249 | 5K+ | $9.99 |  |
| B0GJ6N1VYS* | Swarva soap, 2-pack | 4.3 | 2,057 | 4K+ | $29.99 | 418 / 63 |
| B0FJ2S57DQ | Mirai soap, 4-pack | 4.5 | 442 | 3K+ | $59.99 |  |
| B087VQG6L5* | Mirai bar (second listing) | 4.3 | 1,064 | 2K+ | $22.97 | 210 / 47 |
| B0GY8GMQSZ | Wipes | 4.2 | 228 | 2K+ | $15.99 |  |
| B0DWMRPCYG | GPP soap, 3-pack | 4.4 | 1,046 | 1K+ | $8.99 |  |
| B0FT31T6FL | Morovan soap | 4.4 | 488 | 1K+ | $9.99 |  |
| B0GR85JCT4 | Body wash | 4.5 | 297 | 1K+ | $12.99 |  |
| B0FKSMTXTG | Rememberin body wash | 4.4 | 444 | 1K+ | $29.99 |  |
| B0DB26ZW9J | Soap, 3-pack | 4.5 | 762 | 1K+ | $7.99 |  |
| B0H1MH674F | Soap, 5-pack | 4.3 | 67 | 1K+ | $13.99 |  |
| B0GYNVR48M | Body wash | 4.4 | 1,536 | 1K+ | $13.99 |  |
| B0DMVFMDYX | Body wash, 2-pack | 4.3 | 937 | 1K+ | $9.99 |  |
| B0H69ZG5WC | Soap, 3-pack | 4.5 | 63 | 1K+ | $14.24 |  |
| B0H2MFM73Z | Soap, 2-pack | 4.4 | 403 | 900+ | $9.99 |  |
| B0H8Y1R2P5 | Lurae soap, 2-pack | 4.4 | 211 | 900+ | $17.99 |  |
| B0HJ89YSC3* | "Facoqe Kakiyu" soap, 2-pack | 4.3 | 37 | 800+ | $29.99 | 10 / 1 |
| B0H8Q39MPV | Swarva-type soap, 6-pack | 4.3 | 2,057 | 800+ | $52.99 |  |
| B0CQXWVBX6 | Goat milk soap | 4.4 | 680 | 500+ | $6.99 |  |
| B0HFS2H8QN | Grüne Valerie | 4.4 | 1,843 | 400+ | $24.98 |  |
| B0CRT3C3TC | Healov body wash | 4.4 | 594 | 400+ | $9.99 |  |
| B0C22NF9W8* | Erbaid | 4.3 | 287 | 50+ | not recorded | 24 / 10 |

Across the 9 opened listings: 3,081 positive and 559 negative effectiveness mentions, so 85% positive. Some listings share one review pool (the two Swarva listings both show 2,057, and two body washes both show 1,536), so do not add review counts together. Amazon does not say what counts as an effectiveness mention.

Other Amazon sites, same day: B0DWMRPCYG on amazon.ca 4.5 (995); B005K8MG9U on amazon.ca 4.2 (2,204); B0DP37D91R on amazon.co.uk 4.3 (5,925); B0FL7P8LZV on amazon.co.uk 4.6 (617, 10K+ bought).

## 7. Ratings elsewhere, read 2026-12-23

| Place | Rating | Reviews | Link |
|---|---|---|---|
| Trustpilot, Swarva | 4.1 | 2,746 (1 star 399, 2 star 79, 3 star 115, 4 star 337, 5 star 1,816) | https://www.trustpilot.com/review/swarva.com |
| Trustpilot, Kaori | 4.7 | 899 | https://www.trustpilot.com/review/try-kaori.com |
| Trustpilot, Mirai | 4.3 | 341 | https://www.trustpilot.com/review/miraiclinical.com |
| Trustpilot, Kakiyu | 4.3 | 72 | https://www.trustpilot.com/review/kakiyucare.com |
| Judge.me, Kakiyu store | 4.34 | 1,196 | https://judge.me/reviews/stores/kakiyucare.com |
| Walmart, Swarva | 4.5 | 2,190 | https://www.walmart.com/ip/20493453283 |
| BBB, Lume | 1.51 | 73, plus 73 complaints | https://www.bbb.org/us/ny/new-york/profile/deodorant/lume-0121-87158406/customer-reviews |

- The Kakiyu page advertises "4.8 | 100,000+ Happy Customers". The public review feed for the same store averages 4.3.
- The Swarva reviews I read on Walmart are marked as coming from swarva.com, so that 4.5 is not an independent Walmart score.

## 8. What people complain about

| Objection | 1-2 star persimmon rows | All persimmon rows |
|---|---|---|
| no_difference | 41 (25%) | 73 (15%) |
| unwanted_subscription | 32 (20%) | 36 (7%) |
| dislikes_scent | 28 (17%) | 40 (8%) |
| too_expensive | 23 (14%) | 80 (16%) |
| made_in_china | 22 (13%) | 25 (5%) |
| feels_like_scam_or_false_ad | 20 (12%) | 21 (4%) |
| nothing_special | 18 (11%) | 31 (6%) |
| skin_reaction | 14 (9%) | 25 (5%) |
| slow_or_missing_delivery | 14 (9%) | 16 (3%) |
| ingredients_not_as_claimed | 13 (8%) | 17 (3%) |
| poor_service_or_refund | 13 (8%) | 13 (3%) |
| poor_lather | 12 (7%) | 26 (5%) |
| too_small | 12 (7%) | 27 (6%) |
| no_scent | 11 (7%) | 16 (3%) |
| bar_used_up_fast | 10 (6%) | 39 (8%) |

Base: 163 persimmon rows with 1-2 stars. Most come from Kakiyu and Swarva, so subscription and "made in China" complaints describe those sellers more than the whole market.

## 9. Limits and gaps

- **Amazon US has no 1-2 star rows.** Amazon shows a sign-in wall on single reviews, and I did not log in. The amazon.com rows are the short snippets on the public product pages, with no star or date, so both cells are blank and solidity is SNIPPET. "..." is Amazon's cut. The review links may ask you to sign in. Starred and dated Amazon rows come from amazon.ca and amazon.co.uk.
- **Judge.me rows** link to the store's product page because single reviews have no address of their own. Sap Skin rows for the bar and kits link to the body wash page for the same reason.
- **Walmart and Target rows** link to the review page or product page, not to the single review.
- **BBB:** no usable rows. The Lume page was opened and was mostly off topic. NOT PROVEN that any persimmon brand has a BBB profile (2 searches).
- **Dial and chlorophyll:** no rows. No product page with usable reviews was found in the searches I ran. Mando has 3 rows and none is about ageing smell.
- **Mirai's own store:** 4.64 from 8,717 reviews on Junip, but only the latest 20 can be read, so none were used.
- **Quotes** are copied as written. Line breaks were turned into spaces, and Trustpilot's search-highlight underscores were removed. Seven quotes were cut short to leave out a person's name, one was started later to leave out an order number, and five long reviews were cut to the relevant part. Titles are not in the quotes, except on a few Trustpilot reviews that had a title and no body.
- Tags were set by one reader. Another reader would differ on some rows.
- Alternatives rows were chosen because they talk about lasting or menopausal odour, so they cannot be used to compare how well products work.
