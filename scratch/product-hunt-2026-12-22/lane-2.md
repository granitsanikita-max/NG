# Lane 2 — long-running Meta ads from small and mid-size advertisers
Run date: 22 Dec 2026. All numbers below come from tool results in this run. "Estimate" = WinningHunter's own revenue/traffic estimate.

## Method actually used
- Tools: WinningHunter `search_facebook_ads`, `find_winning_products`, `get_store_details`; store product JSON by curl; Firecrawl Alexandria `aliexpress-com products/search` (country GB, prices in GBP); FX from open.er-api.com (22 Dec 2026: 1 USD = 0.7825 GBP = 1.5414 AUD = 0.9346 EUR).
- About 107 WinningHunter calls used (limit ~120).
- Niche sweeps (AU first, then GB/US partly): page_type products, sort longestrunning, min_days_running 60, last seen 2026-12-08..2026-12-22, max_active_ads 200, min_price 45, language en. `min_days_running` and `ad_score` were NOT tier-gated. Niche sweeps were very noisy (old irrelevant ads, min_price not always applied), so most leads came from keyword sweeps (searchkeyword adtext) with the same filters plus max_days_running 500, countries AU,GB,NZ (US for two sweeps, GB only for one).
- Keyword sweeps run: arthritis, elderly, incontinence, neuropathy, swelling, senior dog, old dog, embarrassing, my mum, eczema, knee pain, menopause, tinnitus, dry eye, red light therapy, circulation, posture, hemorrhoids, heavy legs, pelvic floor, psoriasis, pain (GB), my dog (US), seniors (US). "fungus" and "sweat" timed out (not obtained).
- Ad counts (saturation): `search_facebook_ads`, searchkeyword adtext, one country, last seen 2026-11-22..2026-12-22, read `total`. All totals came back as exact (`eq`).
- Deviation to note: for dog red light I counted keyword "red light therapy" inside pet niches (PS,DC) because the plain phrase "red light therapy dog" matched only 1 ad in GB. "dry eye" is a condition keyword, so it also counts eye-drop and clinic ads.

## Niche code map (from include_filter_reference)
HT Health · BY Beauty · SK Skin Care · PS Pets · DC Dog · CT Cat · HE Household · BM Baby & Maternity · FT Fitness · PB Problem-Solving Everyday Life · MG Mens Grooming · HH Hair Care · SP Supplements · GG Gadgets · FW Footwear · CG Fashion · HI Home Improvement · SF Self Defense/Safety · KS Kids · OR Organic (58 codes in total).

## Leads from the sweeps (advertiser | days running | price | active ads on page)
- Dementia / reminder clock: Simply Big (simplybig.com.au) 1,099d and 1,075d, A$149 7" / A$159 10" (product JSON), 190 active ads; Big Buttons NZ 384d; Tech For Independence (techforindependence.co.uk, 21 active ads) runs the same copy in GB.
- Dog red light: Luma Pet (lumapet.co) pad US$79, 185d, 68 active ads, plus persona pages (Hannah's Dog Journal 109, Vet. Audrey Wystrach 92, Life With Emma & Pup 66, Grace And The Dogs 67) landing on dogspinehealth.com / ivddprevention.com / dogspinecare.com. AU: Dundies (dundies.com.au, 19 active ads) coat/strap/mat A$157–499.99. GB: Fur and Solace coat £249.99 (2 active ads). US: Thalia wrap $79.99, Vtiisamao belt $79.90, VitaPaw leg wraps, Kala Beddie bed $399.99, Mito Red Light.
- Bath-tap filter: Tubo (trytubo.com) 368d, 142 active ads, kids' eczema angle; others seen in counts: Happy Filter (happyfilter.com.au, 15), Bublo (trybublo.com, 6), Kinder Filter (kinderfilter.com, 4), Evolved H2O (52), Santevia (1,380).
- Men's incontinence boxers: Orykas $49.90 (JSON) via page "The Men's Wellness Report" (39 active ads) 247d / 233d; main Orykas page 1,290 active ads (ad copy claims "123,000 men trust us"); "neslemy" boxers on serendipityman.com $47.99 (ad field) 337d; Threaded Armor $58.95 86d; Lil Helper pads 117d; Perifit kegel trainer $179 151d.
- Dry-eye heated / steam mask: Eyemos $55 (ad field) 354d, 14 active ads; Yoli MenoRelief eye mask 278d, 115 active ads, US$69.99–101; Beminda Steam Therapy Pro $99.99 (JSON) 93–149d, 163 active ads.
- Red light belly belt: Capriccio Firmly $99 (JSON) 201–240d, 35 active ads; Neurelio Torava 416d, 23 active ads.
- Neck traction: KyroLabs Cerviflex $179 manual / $199 automatic (JSON) 364d, 86 active ads; Neck Right Pro+ A$129, 238d, 15 active ads (ad copy claims "40,000+ happy customers"); Flexhealth NeckRevive massager $79.95 211d.
- Hand massager: Neurivo (neurivolab.com) $89.99 (JSON) 86–98d on pages with 10–82 active ads.
- Others: OneCompress bamboo socks $70 342d / foot sleeves $49 147–383d (several persona pages); NuSoothe compression tights A$63 488d; Lymflotion wraps $54.99 214d; Cryo Remedy sleeves A$79.95 135d; Ecovibes ionic dry body brush A$79.90 496d / 405d (19 active ads); Kovaria TheraWrap wrist wrap $69.98 421d; Zhikr plush prayer mat $69.95 444d; ErgoSalah prayer mat €74.95–93.95 306d; Optilife Bunion Fix $69 488d; TryVeloma antifungal soap A$60 112d; Mirai Clinical persimmon soap $19.97 381d; Dazy Dog senior-dog bed 188d; MrFluffyFriend dog sofa $79–179 121d; PawfectPawz nail grinder A$64.95 262d; Canine Corner Barkbuddy A$59.99 264d; Hunters Doggy Shop QuietPaws A$84.90 350d; Handly car-door handle A$49 195d; Seayesy toilet rails $179.99 94d; Fresche menopause cooling pyjamas A$179 270d; BellyBands pregnancy band A$129 272d; Selfawear grounding mat A$177 212d; GroundingWell sheets $99.90 ~102d; Nomisk Maia period heat pad $99 398d; ReliefWave Pro $300 476d; Formastate spinal system £119 246d; Jangebot tablet floor stand $84.95 360d; RespioCare anti-choking kit $109 430d; TopSmile ultrasonic tooth cleaner A$64.99 243d; HemHealer $199.99 80d.

## Ad counts (30 days to 22 Dec 2026)
| keyword | GB | AU | US |
|---|---|---|---|
| dementia clock | 8 | 54 | 13 |
| bath filter | 66 | 82 | 80 |
| incontinence underwear | 28 | 84 | 206 |
| red light therapy (pet niches PS,DC) | 272 | 201 | 247 |
| red light therapy dog (plain phrase) | 1 | – | – |
| dry eye | 660 | 859 | not counted |
| red light belt | 107 | not counted | not counted |
| c-section scar | 161 | – | – |
| neck traction | 127 | 167 | not counted |
| hand massager | 242 | 328 | not counted |
| body brush | 246 | 492 | – |
| neuropathy socks | 23 | 22 | – (matches were supplement/cream ads) |
| carpal tunnel | 731 | 1,785 | – |
| prayer mat | 1,054 | 1,027 | – |
| persimmon soap | 1,327 | – | – |
| jock itch | 1,387 | 1,736 | – |
| anti-choking | 1,590 | – | – |
| knee massager | 2,308 | 2,152 | – |
| bunion | 3,362 | – | – |
| nail grinder | 3,244 | 14,120 | – |
| barking / anti barking | – | 4,663 / 24 | – |

## Store estimates (WinningHunter get_store_details, 22 Dec 2026)
- lumapet.co: est. revenue Sep 2026 $250–430k, Oct $610k–1.1M, Nov $310–520k; visits Nov 64,433 (Oct 111,959); created Aug 2025; 4 products (pad $79, joint wrap $79, cat pad $79, battery $39); AOV est. $65.67; traffic US 74%, AU 12%; Trustpilot 405 reviews, 4.5 (complaints: battery life, pad too large/inflexible, unstable on larger dogs, uncertain results, delivery times).
- simplybig.com.au: est. revenue Sep 2026 $65–110k, Oct $6–10k, Nov $18–30k; visits Nov 3,794 (Feb 20,079); created Sep 2022; #1 bestseller Reminder Clock A$149; XL clock A$199; AOV est. $128.64; ships AU, GB, NZ.
- trytubo.com: est. revenue Nov 2026 $52–85k; visits Nov 12,501 (Jun 43,000); created Mar 2024; Tubo 2.0 Bath Filter $96.99, replacement filter $49, 4-pack $99.99; AOV est. $52.18; traffic US 65%, CA 15%, AU 7%.
- beminda.com: est. revenue Sep 2026 $110–190k, Nov $33–51k; visits Nov 7,401; Trustpilot 261 reviews, 3.5 (leaks, stops working, "little or no improvement").
- yolibrand.com: est. revenue Nov 2026 $22–38k, Oct $8–15k; visits Nov 3,516; 100% US traffic; created Jun 2025.
- shopcapriccio.com: est. revenue Nov 2026 $18–35k, Sep $5–12k; visits Nov 11,542 (Jan 2026 110,607); belt $99; AOV est. $95.75; 100% US traffic; Trustpilot 29 reviews, 3.0 (not received, unresponsive service, defective).
- eyemos.com: not found in WinningHunter. orykas.com, neurivolab.com, kyrolabs.co, neckright.com.au: not checked.

## AliExpress single-unit prices (GB storefront, GBP, 22 Dec 2026, page 1)
- Pet red light pad £23.49–25.89 incl. shipping (278–358 sold); pet belt wrap £25.89 (180 sold); dog leg/hip wraps £17.01–57.39 (low sold counts).
- Dementia day clocks: 7" £21.59–30.49 (shipping not shown); day/date clock £28.89 incl. shipping (15 sold); 10.1" £33.89 incl. shipping (27 sold); 12-alarm medicine reminder clock £27.09 (6 sold).
- Bath/tub tap filter: £13.59 incl. shipping; £15.96 (shipping not shown); sold counts not shown.
- Men's incontinence boxer: £8.92 (1,000 sold), £8.31 incl. shipping (731 sold).
- Heated eye mask for dry eye: £5.40 (4,000 sold); cordless £13.49 (1,000 sold); USB steam £17.19–17.29.
- Red light belt 660/850nm: £17.29 (4,000 sold), £18.97–20.57 (2,000 sold), 120-LED £22.17 (901 sold).
- Inflatable neck traction collar: £6.30 (1,000 sold), 3-tube £10.69–11.69 (173–532 sold), 5-airbag £35.29 incl. shipping (533 sold).
- Hand massager heat + air compression: £15.94–17.62 (4,000–5,000 sold). Thick prayer mat: £7.34–9.69. Copper dry body brush: £6.30–7.30 (243–398 sold).

## Verdicts
Strongest: dog red light pad/wrap; dementia reminder clock; bath-tap filter with cartridges. Next: men's incontinence boxers; heated dry-eye mask. Weaker: red light belly belt; neck traction device.
Rejected: see hand-back list (knee massager, bunion, jock-itch soap, persimmon soap, carpal tunnel wrap, prayer mat, anti-bark, nail grinder, anti-choking, hand massager, copper brush, compression wear, dog bed, cooling pyjamas, grounding, one-off senior aids).

## Not obtained
- Keyword sweeps "fungus" and "sweat" (60s timeouts).
- Product JSON blocked or failed for eyemos, bigbuttons, neslemy/serendipityman, aurevia, airovie, zhikr, respiocare, tubo, optilife (prices for those come from WinningHunter ad fields only).

## Raw running notes
# lane 2 running notes (22 Dec 2026)
niche codes: HT Health, BY Beauty, SK Skin Care, PS Pets, DC Dog, CT Cat, HE Household, BM Baby, FT Fitness, PB Problem-Solving, MG Mens Grooming, HH Hair, FW Footwear, SP Supplements, GG Gadgets
counts so far (adtext, 22 Nov-22 Dec): dry eye GB 660 AU 859; dementia clock GB 8 AU 54 US 13; incontinence underwear GB 28 AU 84; knee massager GB 2308 AU 2152; nail grinder AU 14120 GB 3244; prayer mat GB 1054; bath filter GB 66 AU 82; anti barking AU 24 / barking AU 4663; body brush AU 492 GB 246; anti-choking GB 1590
stores: yolibrand.com est rev Nov-2026 $22-38k, Oct $8-15k; beminda.com est Sep-2026 $110-190k, Nov $33-51k, 261 TP reviews 3.5; eyemos.com not found in WH
bunion GB 3362 (Treatmedy act356, Kintoe act618) -> saturated reject
jock itch GB 1387, AU 1736 (Veloma network of pages act1951/1130/396/183; Looma act410; Clairon act317) -> saturated reject
c-section scar GB 161 (Naydaya balm act202; babybub; lingerie) 
"red light therapy dog" GB 1 (Fur and Solace red light dog coat, act2, started 2026-11-28)
WH calls used ~87 after these
hand massager GB 242 (Neurivo pages: Neurivo act40, Healthy Hands Studio act82, Carolyn Scott act10; Moonbeamt UK act27; Guecea act160; Ottostuart act228; Blue Emi act282)
incontinence underwear US 206 (Wearever act50, Carerspk act84, Orykas act1290, Alphacone act5)
bath filter US 80 (Santevia act1380, Bublo trybublo.com act6, Kinder Filter kinderfilter.com act4)
"red light therapy" + niches PS,DC (pet): AU 201 (Dundies dundies.com.au act19 A$157-499.99 dachshund/IVDD; Luma Pet act68; Capillus; Horseware), GB 272 (Luma Pet persona pages: Hannah's Dog Journal act109, Vet. Audrey Wystrach (Bennett) act92, Life With Emma & Pup act66, Grace And The Dogs act67, Luma Pet act68 -> dogspinehealth.com, ivddprevention.com, dogspinecare.com; Fur and Solace coat £249.99 act2), US 247 (Luma Pet pages; Thalia thaliapet.com red-light-wrap $79.99 act19; Vtiisamao pet belt $79.90 act3; VitaPaw leg wraps act7; Kala Beddie $399.99; Mito Red Light act61; BetterWild act3080 supplement advertorial)
STORE lumapet.co (get_store_details 22 Dec): est rev Sep-2026 $250-430k, Oct $610k-1.1M, Nov $310-520k; visits Nov 64,433, Oct 111,959; created Aug 2025; 4 products: Red Light Pad $79 (compare 155), Joint Wrap $79, Pad for Cats $79, External Battery $39; AOV est $65.67; traffic US 74% AU 12%; Trustpilot 405 reviews 4.5 (complaints: battery life, pad too large/inflexible, unstable on larger dogs, uncertain results, delivery times); ships AU CA GB US
WH calls ~93
STORE trytubo.com (get_store_details 22 Dec): est rev Nov-2026 $52-85k; visits Nov 12,501, Oct 9,037, Jun 43,000, Jan 27,566; shop created Mar 2024 (CA, Sherbrooke QC); 28 products; Tubo 2.0 Bath Filter $96.99 (compare 161.99), Replacement Bath Filter $49, 4x Replacement (2yr supply) $99.99, Go Shower Filter $85, Bubble Pods $24.99; AOV est $52.18; traffic US 65% CA 15% IN 11% AU 7%; Trustpilot 11 reviews 4.0
WH calls ~94
STORE simplybig.com.au (get_store_details 22 Dec): est rev Sep-2026 $65-110k, Oct $6-10k, Nov $18-30k; visits Nov 3,794, Feb 20,079, Apr 17,665; shop created Sep 2022 Melbourne; 37 products; #1 bestseller Reminder Clock (40 reminders) A$149 (compare 289), XL Reminder Clock (custom reminders) A$199, Seniors 4G phone A$249, Instant hot water dispenser A$189; AOV est $128.64; ships AU GB NZ; traffic AU 63%
WH calls ~95
carpal tunnel GB 731, AU 1785 (Kovaria persona pages Dr Michael James act394, BioHealth Journal act232; Callixe act1699; Comforly heated wrist brace A$69.99 act16) -> crowded, reject red light wrist wrap
hand massager AU 328 (Neurivo pages: Hand Health Uncovered act24, Neurivo act40, Carolyn Scott act10, Healthy Hands Studio act82; Blue Emi act282)
neuropathy socks GB 23 / AU 22 (phrase matches are supplement/cream ads, not sock sellers) -> phrase too narrow; OneCompress (bamboo socks $70 342d act175; foot sleeves $49 147-258d on pages Helen Whitman act114, I Love Family act75, Barbara Baker act47)
WH calls ~100
FX (curl open.er-api.com/v6/latest/USD, updated 22 Dec 2026 00:02 UTC): 1 USD = 0.7825 GBP = 1.5414 AUD = 0.9346 EUR
ALIEXPRESS (Firecrawl Alexandria aliexpress-com products/search, country GB, GBP, 22 Dec 2026; page 1; first batch sort=orders, second batch default sort + title filter):
- dementia day clock: 7" £21.59-30.49 (shipping not shown); "Dementia Clocks for Seniors, Digital Clock with Day and Date" £28.89 incl shipping (sold 15); 10.1" w/ date+day £33.89 incl ship (sold 27); 12-alarm medicine reminder calendar clock £27.09 incl ship (sold 6); WiFi 7/10.1" calendar/photo frame dementia clock £46.59 incl ship (sold 69, 4.9)
- bath tub/tap filter: "Bath Bathtub Shower Water Filter for Tub Faucet Hard Water Softener Chlor.." £15.96 (ship not shown); "Quanyuan Bath Shower Filter ... Baby Bathing Chlorine Rem.." £13.59 incl ship (sold n/a)
- pet red light pad: "Veterinary use Red light LED therapy ... Pet dog pa.." £25.89 incl ship (sold 358, 4.7), £23.49 (sold 278); "Pet Care Home Use Infrared Red Light Therapy Belt Wrap for Dogs Cats" £25.89 (sold 180, 4.9); dog leg/hip wraps £17.01-57.39 (88-LED hip & leg brace £41.29 sold 12; leg wrap £32.49 sold 10)
- men's incontinence boxer: £8.92 (sold 1000, 4.7), £8.31 incl ship (sold 731, 4.5)
- heated eye mask dry eye: £5.40 (sold 4000, 4.7); cordless 3-level £13.49 (sold 1000, 4.6); USB steam £17.19-17.29
- hand massager heat + air compression: £17.62 incl ship (sold 5000, 4.9), £15.94 (sold 4000), £41.49 (sold 5000)
- thick prayer mat: thickened sponge £9.69 (sold 955), plush flannel £7.34 (sold 1000) [not confirmed memory-foam/orthopedic]
- copper ionic dry body brush: £6.30 (sold 243), £7.30 (sold 398), £6.51 (sold 53), £12.79 (sold 2)
- red light belt 660/850nm: £17.29 (sold 4000), £18.97-20.57 (sold 2000), 120-LED £22.17 (sold 901)
WH calls ~100
persimmon soap GB 1327 (Odorable act734, Kakiyu, Kakisato, HerSync, Ironbark) -> saturated reject
red light belt GB 107 (Capriccio act35 $99; INIA EMS+red light belt act544 $169.99)
STORE shopcapriccio.com (get_store_details 22 Dec): est rev Nov-2026 $18-35k, Sep $5-12k; visits Nov 11,542, Jan-2026 110,607, Dec-2025 106,856 (falling); Firmly red light belt $99 (compare 239), Core Care Kit $129, neck collar $79, arm wrap $89, legs $109; AOV est $95.75; traffic 100% US; Trustpilot 29 reviews 3.0 (not received, unresponsive service, defective, costly returns to China); ad copy claim "Over 16,000 Firmly belts went out last holiday season"
WH calls ~104
prayer mat AU 1027 (Sajada act407, ErgoSalah act80) -> crowded reject
neck traction GB 127, AU 167 (mostly general-store pages selling over-door traction kits £22.99-29.99: Gentlume act594/497, Novtris pages act1117/2572, Slimdescent act730, Nookvely act1224, Indetailwith act2048; brands: Halipax $195.95 act217, Callixe $129 act1699, Better Body Co Neck Rx Pro 2.0 $291 act13, Narpuk $81 act1)
WH calls ~107
