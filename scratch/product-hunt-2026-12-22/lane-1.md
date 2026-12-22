# Lane 1 — WinningHunter Market Explorer (run 2026-12-22)

All revenue figures are WinningHunter ESTIMATES, USD per month, Market Explorer window 1 month, end month 2026-11 (data as of 2026-12-22).
"ads" on a store = WinningHunter average daily active ads. Ad counts = `search_facebook_ads`, `searchkeyword: adtext`, one country, last seen 2026-11-22 → 2026-12-22, `total` (all were `eq`).
AliExpress prices = Firecrawl Alexandria `aliexpress-com products/search`, country GB, GBP, sorted by orders, read 2026-12-22. Store prices = Shopify `/products.json` read 2026-12-22.
WinningHunter calls used: about 70.

## How the tool behaves
- Only 4 level-4 markets exist; level 3 is the working level. Health & supplements has no level 4.
- `list_market_products` only shows products launched in the window, so `list_market_stores` (bestsellers per store) was used to find hero products. `get_market` was NOT called (store lists gave the same top stores and shares).
- Max 2 requests in flight on the plan, shared with other lanes.

## Level-3 markets recorded (id | revenue | stores | avg daily ads | note)
Health: Braces & Supports 925320 | $168.1M | 5033 | 90,158 · Respiratory Aids 805904 | $69.9M | 871 | 11,637 | +41% · Sleep & Snoring 805776 | $68.7M | 1241 | 64,742 · Body Compression Devices 2355472 | $53.9M | 1063 | 33,322 · Electric Stimulators 1004040 | $47.8M | 518 (excluded type) · Hearing Aids 925448 | $42.9M | 438 | 14,120 · Wheelchairs 925192 | $38.2M | 404 | 3,999 · Pain Relief 949512 | $96.8M | 1850 | 19,270 (smoothspine.com 27M) · Pill Dispensers 950664 | $19.0M | 275 · Walking Sticks 1003912 | $8.0M | 259 · Eczema/Psoriasis 949896 | $4.5M | 121 · Antifungals 950408 | $3.6M | 88 (mylunavia.com 2.35M, −36%).
Beauty: Denture Care 875272 | $2.83M | 20 | 863 | +66% · Nasal Cleaning 875400 | $1.78M | 32 | 417 · Personal Care Appliance Accessories 601677 | $21.85M | 67 (myfreebird.com 21.0M head shaver) · Massage Devices 601660 | $24.7M | 381 | 11,281 · Body Beauty Devices 601664 | $14.6M | 294 · Bathing Accessories 853512 | $8.2M | 170 (kakiyucare 2.0M persimmon soap, simabrand 1.9M) · Foot Treatments 601456 | $7.0M | 150 · Manual Massage Tools 700785 | $4.7M | 207 · Body Hair Trimmers 2167824 | $3.4M | 25 · Incontinence Bed Pads 1005064 | $0.31M | 8.
Pet: Stairs & Ramps 813704 | $0.93M | 21 | 568 | +54% · Recovery Collars & Support Braces 804880 | $0.91M | 44 | 576 · Diapers/Pads 815880 (puppypad.co 1.85M + shop.puppypad.co 1.78M) · Boots & Paw Protectors 814856 | $2.0M | 31 · Claw Care 817544 | $1.64M | 64 · Pet Oral Care 817800 | $1.93M · Training & Behavior 818952 (therapetmd.com 14.8M = dog calming diffuser).
Baby: Supporting Belts 893192 | $4.62M | 96 | +25% (top store zumbamboo.com is misfiled pyjamas) · Maternity Pillows 893064 | $2.34M | 74.
Sports: Acupressure & Recovery Mats 9000113 | $14.9M | 66 (blackroll 8.25M) · Hand Strengtheners 994440 | $3.44M (goldengrip.com = arm-wrestling hobby gear) · Balance Training 999816 | $1.88M.
Household/Home: nothing that fits (heated blankets, bathroom gadgets, hot water bottles; general stores).

## Store-level findings
- Denture reline: tryzyara.com $1.575M +53%, ads 425, 4 products, hero "Stop Denture Slipping" $39.99 (compare 49.99) · densurefit.com $665k +105%, ads 90, avg price $67.56, bundles $124.98–229.98 · shopvossi.com $490k, ads 262 · new copycats tryeliks.com, getridgewell.com.
- Leg air compression: pulsio.co.uk $2.84M +75%, ads 866 (compression boots £299.99 in ad; bundles £133–612) · fitkingshop.com $1.0M, ads 8.5 (leg massagers $139.99–169.99, boots to $459.99) · reathlete.com $1.05M +147% (Air C leg massager) · wellbeinn.com $850k (Spanish) · getjolt.fr $475k.
- Dog knee brace: wagwize.com $58.5k, ads 225 (503 page ads; hock brace $49.98, shoulder brace $69.98, custom brace $300–350) · tailwindpets.com get_store_details: $70k–140k est. 30d, AOV $141, store since 2021, 18,159 visits (Sep 2026), US 68% / AU 8%; knee brace $49.95, double $99.90, hinged $149.95; Trustpilot 2/5 on 495 reviews (fit, returns) · zorixey.com single product $119.99, est. $6k–12k/30d, 1,655 visits, 151 page ads · holtpets.com (AU) A$85–139, $10.5k.
- Shoulder/knee heat devices: levidecupp.com $438k, ads 740 (Heated Shoulder Massager $69.99 / 2 for $89.99 / 3 for $119.99; knee device $99.99–199.99) · rejuvacare.com $3.875M but 248 products incl. supplements, so shoulder share unknown.
- Carpal tunnel: kovaria.com $450k, ads 290, TheraWrap $69.98 (compare 139.96), FootRevive $129.98.
- Psoas tools: alethahealth.com $406k (Hip Hook $149–159, Range $99–109, 7 products) · getsomabody.com PsoPeak $69.99 · backmusclesolutions QL Claw $385k.
- Dog calming diffuser: therapetmd.com $14.8M (diffuser $34.99–49; 2x $54.99–68.74; 3x $70–74.99; refills $34–83.20) · pupdose.com diffuser kit $45 (13 products, mostly chews).
- Other stores read: intimaterose.com $1.725M, ads 27.5 (pelvic wand, kegel weights; also supplements) · perifit.co $1.175M · intakebreathing.com $11.5M (magnetic nasal strips) · histrips.com $2.675M · lifevac.uk $960k · novacareus.com $1.25M · cincomshop.com $2.17M, ads 9.4 (hand massager) · hyggear.com $1.875M (toe spacers) · uprightpose.com $1.65M + $1.375M · medcline.com $2.2M +91% (reflux wedge $299–431) · snoozeband.co.uk $4.9M, ads 1127 · pepticool.com $102k, ads 821 (GLP-1 & vial travel cooler $148.99–168.99) · orynwell.com $60k +400% · drhonow.com $418k (MotionCiser $229.99) · petsvetsupply.com $0.41M (K9 Cruiser dog car ramp, bundles $104.95–224.96) · kakiyucare.com $2.0M (persimmon soap $29.99, 12 bars $119.88).
- Foot Treatments top 10: erbolario.com 4.4M (Italian cosmetics, misfiled), ecovia-france 1.225M (foot peel, €22 avg), theheeleraser.com $145k ($24.99) — nothing at $60+.

## Meta ad counts (adtext, last seen 22 Nov–22 Dec 2026)
| keyword | GB | AU | US | top advertisers seen |
|---|---|---|---|---|
| leg massager | 63 | 76 | 305 | GB: Cajatesoro, Ottostuart £39.99, Charnent £29.99 · AU: ReliefHunt A$113.96 (7 ads, 7 Nov–21 Dec), EverEase A$233.90 · US: ReAthlete (14) |
| compression boots | 230 | 192 | – | GB: Pulsio (1,156 page ads), Anaconda, MyoMaster · AU: The Recovery Guys A$599 |
| denture reliner | 91 | 66 | 494 | GB: Shimmer07 £15.99, Kovando $67, RidgeWell · AU: Spainho $12.99, Kovando · US: Zyara $39.99 (10) |
| denture (all) | 3,002 | 2,778 | – | adhesives, cleaners; DenSureFit 17 ads in AU/CA/US |
| dog knee brace | 19 | 80 | 129 | GB: ZoRixey, Holt Pets · AU: ZoRixey (17), Sweet Home A$89.99 · US: Wag Wize, Tailwindpets (ad live 13 Apr–17 Dec), ZoRixey |
| shoulder massager | 231 | 862 | – | mostly neck-and-shoulder massagers; Wisemed, Lecoinshop |
| frozen shoulder | 425 | 1,540 | – | Kinetics Brace $45, Endless Slumber £88 shoulder brace (15 ads, 21 Dec), menopause supplement pages |
| carpal tunnel | 731 | 1,785 | – | Kovaria (advertorial live 6 May–20 Dec), Callixe (1,699 page ads), nurturia |
| psoas | 12 | – | – | Somabody PsoPeak (22 Jun–29 Nov, AU/GB), Warrior At Dawn ball $25.95 |
| calming diffuser | 254 | 168 | – | PupDose on two pages (736 and 826 page ads), live 2 Oct–20 Dec |
| dog ramp | 392 | – | – | Sakertool, small dropship stores |
| leg exerciser | 3 | – | – | Ideal World electric stepper £119.99–124.99 |
| knee massager | 2,308 | – | – | many |
| pelvic floor | 5,064 | – | – | Perifit £139, INIA, Jude |
| bunion | 3,354 | – | – | Treatmedy, Kintoe, Sameo |
| choking | 14,203 | – | – | broad word; myoxyflow, anti-choking device clones $27–33 |
| persimmon soap | 1,327 | – | – | Odorable, Ironbark, HerSync, Kakisato |
| nasal strips | 1,631 | – | – | Histrips (3,611 page ads), Wisemed |
| pee pad | 2,061 | – | – | PuppyPad (1,550 page ads) |

## AliExpress single-unit prices (GB storefront, GBP)
- Cordless heated air-pressure calf wrap: £21.09 free shipping (563 sold, 4.6); £18.79 (1,000 sold); £27.59–33.69. Whether a listing is one wrap or a pair was not confirmed. Full-leg boot system £98.99–105.59 free shipping (308–505 sold, 4.7–4.9). 6-mode boot £58.39–63.21.
- Dog knee brace: with 4 metal stabilisers £21.29 free shipping (92 sold, 4.4); torn-ACL brace £20.79 (84 sold); basic wrap £6.61 (445 sold). Dual-leg hinged harness not searched specifically.
- Denture reline cushion (thermoplastic/silicone): £8.92–10.39 (355–1,000 sold, 4.4–4.6).
- Heated vibrating shoulder brace: £14.49–20.09 (491–735 sold, 4.3–4.9).
- Heated vibrating wrist brace: £9.29–13.09 (8,000 sold, 4.6). Hand massager with air compression: £36–43.
- Electric seated leg exerciser: £61.99–121.39, 1–18 sold each.
- Dog/cat pheromone diffuser: £3.36–9.79; 4-in-1 diffuser set £14.72–15.59 free shipping (516–521 sold).
- Psoas muscle release tool: £9.09 (1,000 sold, 4.6).

## Candidates (ranked)
1. Cordless heated air-compression leg massager — strongest: three stores over $1M, counts under 400 in GB, AU and US.
2. Dog knee (cruciate) brace — emptiest ad market (GB 19); proof is real but small.
3. Soft denture reline kit — best growth; needs a bundle to clear $70 and a regulatory check.
4. Heated vibrating shoulder brace for frozen shoulder — GB only.
5. Psoas / hip-flexor release tool — GB 12 ads; proof thin.
6. Dog calming diffuser with refills — huge proof store; one advertiser owns GB/AU.
7. Carpal-tunnel heated wrist wrap — proven but mid-crowded and close to the rejected hand glove.

## Rejected
Persimmon soap, nasal strips, pelvic floor trainers, knee massagers, bunion/toe spacers, anti-choking device, washable pee pads (all over 1,300 GB ads); dog ramp (bulky); seated leg exerciser (landed cost over half the price); sleep headphones (one brand owns UK); reflux wedge (bulky, $299+); air-compression hand massager (same as the glove the client tried); GLP-1 travel cooler ($102k on 821 daily ads); foot treatments and antifungal pen (under $30, antifungal store −36%); hearing aids, head shaver, posture trainer (not counted; regulated or single-brand).

## Not checked
US counts for shoulder, carpal tunnel, psoas, calming diffuser; AU for psoas; CJ Dropshipping; Amazon listings; landed cost with VAT/duty; UK/AU device rules for denture reline and compression; store-level reads of Hearing Aids, Wheelchairs, Eczema/Psoriasis, Body Beauty Devices; `get_market`.
