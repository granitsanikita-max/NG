# F1 · PRODUCT SPEC — Dog Lift Harness (CJ SKU CJYD315317002BY)
Agent F1 · 2026-11-28 · every fact carries a source tag; Sources list at the bottom.
Solidity tags: VERBATIM (page opened, wording confirmed) · SNIPPET (search-result text) · DATA (tool estimate) · INFERENCE (reasoning, labelled).

## 0. Blockers / access log
- **CJ product page: BLOCKED (bot check).** `cjdropshipping.com/search/CJYD315317002BY.html` returns HTTP 302 → `frontend.cjdropshipping.com/egg/cj/validation.html` (a validation / bot-check page); CJ's product API answers `"Sorry, you are not logged in"`. Not bypassed (Nikita's rule). Firecrawl search restricted to cjdropshipping.com found no indexed page for this product. [S1]
- **Work-around (VERBATIM):** a US Shopify store that imports the same CJ listing (same title "Walking Rehabilitation Training Aid For Senior Dogs Large-breed Dog Harness", same Sky Blue / Set 1 / Set 2 × M/L/XL variants, images hosted on `cf.cjdropshipping.com` / `oss-cf.cjdropshipping.com`) exposes CJ's own description text + size-chart image. [S2] CJ images downloaded and read: `refs/cjimg/size.jpg`, `refs/cjimg/p1–p7.jpg`, `refs/cjimg/grid.jpg`.
- **CJ shipping time to AU / US: NOT VERIFIED** — needs a logged-in CJ calculator. Only source is Nikita's handoff: CJ shows AUD 13.04 product price for US shipping; "the total is about A$30" landed to AU; ships from China, method "LuWei Ordinary US"; inventory 6,737 (factory). [S0] Prices NOT locked — no economics here (per Nikita).
- AliExpress search results show mostly new-shopper teaser prices (e.g. US$23.59 "Save $39.03" on a US$62.62 list; "New shoppers save…") — **not real prices**, not used. [S9]

## 1. The CJ product (CJYD315317002BY) — what we can verify
| Spec | Value | Tag / Source |
|---|---|---|
| CJ title | "Walking Rehabilitation Training Aid For Senior Dogs Large-breed Dog Harness" | VERBATIM [S0][S2] |
| CJ weight | 394 g (CJ shipping weight) | VERBATIM screenshot [S0] |
| Sizes | M / L / XL | VERBATIM [S0][S2] |
| Colours / variants | "Sky Blue", "Set 1", "Set 2" (sets = bundle images with extra parts) | VERBATIM [S2]; bundle contents NOT visible (INFERENCE from thumbnails only) |
| Material | "Material: Oxford cloth" | VERBATIM [S2] |
| Packing list | "Harness X 1pc" | VERBATIM [S2] |
| Applicable | "Applicable: Outdoor dog walking" | VERBATIM [S2] |
| Image claim 1 | "Male Dog-Friendly — Can pee with it on, straps around rear legs do not interfere with pooping" | VERBATIM image text [S0][S3] |
| Image claim 2 | "Full-Body Support — More evenly distributed force, more comfortable." | VERBATIM image text [S3] |
| Image claim 3 | "2-IN-1 Detachable Design — Detachable rear leg section for use as a regular harness." | VERBATIM image text [S3] |
| Image claim 4 | "Both The Front Or Back Legs — Multiple D-rings and a 3-section design shoulder strap offer more options." ("Weak of front legs" / "Weak of back legs") | VERBATIM image text [S0][S3] |
| Image claim 5 | "4 Handles Suit More Scenarios — Move your furry friend more safely and quickly" ("In the car" / "In the stairwell") | VERBATIM image text [S0][S3] |
| Visible hardware | black side-release buckles on chest/belly/thigh straps (look plastic); metal swivel snap hooks on the shoulder strap; metal O/D-rings on top; padded top handles; mesh-lined rear thigh loops (close-up in "Male Dog-Friendly" image) | INFERENCE from photos [S3] — **buckle material not stated anywhere for the CJ item** |
| Patch | Velcro "BEST FRIEND" patch on back | VERBATIM photo [S0][S3] |

### CJ size chart (VERBATIM from CJ's own size image [S3])
"How to Choose the Right Size? … If your dog is between sizes, we recommend choosing the larger one." Model "Fluffy", fitting size L, "Weight: 28KG/62LB" (A 46 cm, B 76 cm, C 50 cm, D 67 cm).

| Size | A Neck girth | B Chest girth | C Back length | D Upper thigh |
|---|---|---|---|---|
| M | 17–20 in / 43–51 cm | 24–29 in / 60–73 cm | 17–20 in / 43–50 cm | 18–26 in / 45–66 cm |
| L | 19–23 in / 48–58 cm | 27–34 in / 68–86 cm | 19–23 in / 48–58 cm | 19–28 in / 48–71 cm |
| XL | 23–27 in / 58–68 cm | 32–39 in / 81–99 cm | 21–27 in / 53–68 cm | 20–30 in / 51–76 cm |

- **Weight limit per size: NONE STATED** by CJ (only the 28 kg model in size L). [S3] → flag: we cannot claim "holds up to X kg" without supplier confirmation.
- **Fit risk for the core ICP (INFERENCE):** XL tops out at 99 cm chest. Big GSDs / Labs ~40–45 kg can sit at or above that; Help'Em Up sells an XL for 125–225 lb dogs and a Large for 80–125 lb [S5]. Buyers on the Amazon twin report both "runs a little large" and "sizing chart is not accurate… size up" [S4]. → ask the supplier for a weight range per size + whether an XXL exists (the Amazon twin sells XX-Large [S4]).

## 2. The Amazon twin — LAFOTY (this is Nikita's "Amazon US$94–102" harness)
**Identity match (INFERENCE, strong):** same size chart to the inch (M/L/XL neck/chest/back/thigh identical), same image set and headline claims ("Male Dog-Friendly", "Weak of front legs / back legs", "4 Handles", "BEST FRIEND" patch — a Facebook post of the Amazon images reads "BESTINIEND Weak of front legs… 4 Handles… Male Dog-Friendly Can pee withi on, straps around…") [S4][S6]. CJ's listing appears to be the same factory design (or a copy) of LAFOTY model GFZD.
| Spec | Value | Tag / Source |
|---|---|---|
| Title | "Lafoty Dog Lift Harness for Large Male Dogs, 2-in-1 Detachable Support Harness, Full Body Carrying with 4 Handles, Dog Sling for Large Dogs Hind Leg Support" | VERBATIM [S4] |
| Rating / volume | "4.6 out of 5 stars (565)", "200+ bought in past month", BSR #15,759 Pet Supplies, #178 Dog Vest Harnesses | VERBATIM [S4] (matches handoff) |
| Price (28 Nov 2026, Cyber Monday −15%) | M US$84.96 (typ. $99.95) · L $93.46 ($109.95) · XL $101.96 ($119.95) · XXL $110.46 ($129.95) | VERBATIM [S4] |
| Sizes | M, L, XL, **XX-Large** (CJ has no XXL) | VERBATIM [S4] |
| Sling (shoulder strap) length | "Sling Length (in) 33 – 55" all sizes (≈ 84–140 cm) | VERBATIM [S4] |
| Material | "Polyester" | VERBATIM [S4] (CJ says Oxford cloth = a polyester/nylon weave) |
| Closure | "Closure Type: Buckle" | VERBATIM [S4] — metal vs plastic NOT stated |
| Weight range | "Weight Range: 25+ kg", "Dog Breed Size: Large, Medium" | VERBATIM [S4] — no per-size limit |
| Item weight | "0.97 kg" (XL) · package 13.5 × 7.68 × 3.62 in; 2.14 lb | VERBATIM [S4] — note CJ lists 394 g → **mismatch, ask supplier (lighter build or partial set?)** |
| Care | "Product Care Instructions: Hand Wash Only" | VERBATIM [S4] |
| Included | "Detachable lift strap, Dog Lift Harness, Hind leg support piece" | VERBATIM [S4] |
| Handles / straps | "4 strategically placed handles (front and back)… The 6 adjustable straps help distribute force evenly" | VERBATIM [S4] |
| Male design | "lift handles that don't interfere with male genitalia, allowing your dog to pee… rear leg straps are positioned to avoid interference with pooping" | VERBATIM [S4] |
| 2-in-1 | "The rear leg support can be detached to be used as a regular harness" | VERBATIM [S4] |
| Weight honesty line | "While it may be slightly heavier than regular harnesses, the shoulder straps are built to evenly distribute weight" | VERBATIM [S4] |
| Warranty | "2-year warranty" | VERBATIM [S4] |
| First available | "November 15, 2024" | VERBATIM [S4] |
| Seller | LAFOTY-US, Fulfilled by Amazon | VERBATIM [S4] |
| "Customers say" (Amazon AI summary) | Quality 80 (78+/2−) · Lifesaver 48 (48+) · Functionality 47 (42+/5−) · Stability 32 (30+/2−) · Comfort 26 (21+/5−) · Value 25 (19+/6−) · **Fit 68 (41+/27−)** · **Ease of use 41 (26+/15−)** | VERBATIM [S4] |
| Buckles (review) | "one noting that the buckles and materials are super sturdy for the price" | VERBATIM (Amazon summary) [S4] |

## 3. Help'Em Up (main competitor) spec — for comparison
| Spec | Value | Tag / Source |
|---|---|---|
| Price | from "$80.00 USD" (XS); handoff says US$80–125 across sizes | VERBATIM [S5] / [S0] |
| Reviews | "4.6 · 1,178 reviews" | VERBATIM [S5] |
| Sizes **by dog weight** | XS 10–25 lb · S 25–45 lb · M 45–80 lb · L 80–125 lb · XL 125–225 lb | VERBATIM [S5] |
| Sizing rule | "your dog's total weight will determine what size they need. Tip: If your dog's weight is between sizes, we recommend sizing down." Mix & Match front/rear sizes for atrophied rears / barrel chests | VERBATIM [S5] |
| Rear piece | Patented "Hip Lift"; two options: **Conventional** "*For all Female Dogs & 80% of Male Dogs" / **U-Band** "**For male dogs set further back" ("For 20% of male dogs, the tip of the penis starts further back…"); U-Band not in XS | VERBATIM [S5] |
| Design | "2 piece full-body lifting harness", "10 adjustment points" (elsewhere on page "11 adjustment points"), "Veterinarian recommended", "Fear Free Certified", "Machine washable" | VERBATIM [S5] |
| Toileting | "The support straps between your dog's hind legs are held apart by their tail, giving full clearance for defecation." | VERBATIM [S5] |
| Rear alone? | "No… the Hip Lift (the back half) needs to connect to the front half to stay in place, otherwise it can slip off and cause an injury." | VERBATIM [S5] |
| Washing | "can be machine or hand washed… air drying (dryers tend to dry out the neoprene over time)"; now ships with a wash bag | VERBATIM [S5] |
| Shoulder strap | NOT included — sold as add-on "Walking Leash/Shoulder Strap $29.00" (was $34); Walking Handle $25; Walking Loop Handles $22.50 | VERBATIM [S5] |
| Guarantee | "1-Year Warranty", "14 day size exchange", "Free Unlimited Returns" | VERBATIM [S5] |
| Shipping | US orders ship from Aurora, CO; "International orders ship from Aurora, CO and all import fees + taxes are the responsibility of the buyer" | VERBATIM [S5] → AU buyers pay import + intl shipping (no AU warehouse) |
| Promo (28 Nov) | "Black Friday Sale: 15% off sitewide through Dec 2" | VERBATIM [S5] |
| Weak point (review) | "Broken clip — Somehow the clip fell off while on a walk on the rear assembly… the clip is sewn into the ring. what a waste." (William B., 10/28/2026) | VERBATIM [S5] |
| Sizing complaint (review title) | "Your sizing recommendations are off. My dog is 128-130lbs. The extra is way too big." | VERBATIM [S5] |

## 4. Head-to-head (decision table)
| | CJ item (ours) | LAFOTY (Amazon) | Help'Em Up |
|---|---|---|---|
| Handles | 4 + detachable shoulder strap [S3] | 4 + detachable lift strap [S4] | 2 top handles; strap is a US$29 add-on [S5] |
| Male-dog rear | open rear thigh loops, "male dog-friendly" [S3] | same [S4] | Conventional vs U-Band choice [S5] |
| Sizing basis | girth only, M–XL, no weight limits [S3] | girth, M–XXL, "25+ kg" [S4] | dog weight, XS–XL up to 225 lb [S5] |
| Biggest size | XL chest 81–99 cm [S3] | XXL (measurements not in table) [S4] | XL 125–225 lb [S5] |
| Washing | not stated (CJ) | hand wash only [S4] | machine washable + wash bag [S5] |
| Warranty | none stated | 2-year [S4] | 1-year + 14-day size exchange [S5] |
| US price | — (not locked) | US$85–110 sale / $100–130 list [S4] | from US$80 [S5] |
| Weight (product) | 394 g CJ [S0] | 0.97 kg [S4] | not stated |

**So What → do this:** (1) Ask the CJ supplier in writing for: weight limit per size, buckle material (plastic vs metal), whether an XXL exists, why 394 g vs Amazon twin's 0.97 kg, washing instructions, and AU shipping time + method — none of these are verifiable now. (2) Copy-safe claims today: 4 handles, detachable shoulder strap, detachable rear section (2-in-1), male-dog-friendly rear straps, front-or-back-leg support, Oxford cloth, M/L/XL by girth. (3) Do NOT claim a kg limit, "metal buckles", "machine washable" or "vet-recommended" until confirmed. (4) Sizing is the #1 product risk (Amazon twin: Fit 27 negative of 68) → a measure-first size guide + easy size exchange is mandatory.

## Sources
- [S0] Nikita's handoff + CJ screenshots — `/home/user/NG/brands/dog-lift-harness/brain/00-HANDOFF-nikita-2026-11-28.md`, `brain/cj-listing-*.webp` · internal · 2026-11-28 · VERBATIM
- [S1] https://cjdropshipping.com/search/CJYD315317002BY.html → 302 to https://frontend.cjdropshipping.com/egg/cj/validation.html (bot check) · CJ · 2026-11-28 · BLOCKED
- [S2] https://www.gardenstatepetcenter.com/products/walking-rehabilitation-training-aid-for-senior-dogs-large-breed-dog-harness · Shopify reseller of the CJ listing · 2026-11-28 · VERBATIM
- [S3] CJ CDN images from [S2]: size chart https://oss-cf.cjdropshipping.com/product/2026/09/11/02/66789c70-3b0a-4bef-b753-c314c7f0077c.jpg ; product images https://cf.cjdropshipping.com/quick/product/764f8587-f12b-4247-93f3-4f076a50f126.jpg (+6 more in [S2]) · 2026-11-28 · VERBATIM (read as images)
- [S4] https://www.amazon.com/Harness-Detachable-Support-Carrying-Handles/dp/B0DN4TKJ3Z · Amazon US · LAFOTY · 2026-11-28 · VERBATIM (scraped page incl. "Customers say")
- [S5] https://helpemup.com/products/help-em-up-harness · Help'Em Up · 2026-11-28 · VERBATIM
- [S6] https://www.facebook.com/groups/OCOFM/posts/27432706092986480/ · Facebook group post · SNIPPET
- [S9] https://www.aliexpress.com/w/wholesale-dog-lifting-harness-xl.html · AliExpress search · 2026-11-28 · VERBATIM (teaser prices, not used)
