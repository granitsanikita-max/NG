# UK clinic prices: the £-per-year frame anchor (P1B, collected 2026-12-19)

**Use:** this is the "what the clinic route costs you a year" anchor that the cream is set against. It is a **price** comparison only. Never write or imply that the cream gives results equal to injections (see AGENT-COMMON). Do not use POM names (Botox®) in our ads.

**Method:** curl of each clinic's public price page (raw copies in `data/raw_p1b/web/`), plus Save Face durations and costs. NHS botulinum-toxin and dermal-filler pages now 404 or redirect to the general cosmetic page (❌). BAAPS and JCCP home pages were fetched, but neither publishes prices (they are registers and complaints bodies). Which? was not fetched (gap).

## 1 · Raw price points (VERBATIM from the price pages)

| Clinic (location type) | Anti-wrinkle 1 / 2 / 3 areas | Lip filler | Cheek / other filler | Profhilo | Polynucleotides | Other skin boosters | Source URL |
|---|---|---|---|---|---|---|---|
| **sk:n** (national chain) | Nurse £160 / £190 / £220 · Doctor £240 / £330 / £420 · course of 3 (nurse) £450 / £525 / £600 | Juvederm Smile 0.5 ml £200 · Ultra 3 £250 | Volux / Volift etc. £275 · tear trough £375 | Face £300 · course of 3 £845 | Ameela £275 · course of 2 £530 · course of 3 £750 | Skinvive 1 ml £275 · thread lift from £599.50 | https://www.sknclinics.co.uk/pricing/ |
| **Harley Street Skin Clinic** (London, premium) | £250 / £325 / £375 (4 areas £425) | 0.5 ml £295 · 1 ml £425 | Cheeks £425 · tear trough £695 | £395 · course of 2 £760 · Structura £495 | Eyes / Face £395 | Exosomes £495 · microneedling £295 · consultation £95 | https://www.harleystreetskinclinic.com/pricelist/ |
| **Cosmedics** (London, doctor-led) | "from £275" | "from £420" | — | 1 session 2 ml £475 | "from £395" | — | https://www.cosmedics.co.uk/skin-treatments-prices/ |
| **WY Skin Clinic / Waterhouse Young** (London) | "from £245 for 1 area, £335 for 2, £395 for 3 areas" | "from £375" | — | £375 ("Two sessions are required") | "from £275" ("Two or three sessions, two weeks apart") | Skin boosters from £275 | https://wyskinclinic.com/treatment-pricing/ |
| **Shore Skin** (regional, independent) | £180 / £230 / £280 (+£50 per extra area; "Glow-Tox £250") | Lips (0.55 ml) £180 | First 1 ml syringe £290, further 1 ml £200 (cheeks, temples, chin, jawline…) | "Initial loading protocol £370 … 2 x 2ml Profhilo treatments 4 weeks apart" · "Single maintenance treatment £200" | "Initial loading protocol £650 … course of 3 treatments spaced 3 weeks apart" · maintenance £200 "1 treatment at 6 months" | Skinvive £500 ("1 treatment at 9 months") · Sunekos loading £650, "6 monthly maintenance" | https://shoreskin.co.uk/pricing/ |

**Offers seen in GB Meta ads (DATA, Meta Ad Library connector, 2026-12-19; log in `data/p1b_metalib_log.md`):**
- The Tweakments Clinic Glasgow: "Glow Rescue Just £149 (Reg £250)", "Rewind 10 Years in One Session. £299."
- The BH Clinic: "Anti-Wrinkle Beauty Package - Just £225! (Usually £400)"
- Halcyon Medispa: "Christmas Glow Offers From £175"

## 2 · How long it lasts and how often it is topped up (VERBATIM)

| Treatment | Duration / top-up quote | Source |
|---|---|---|
| Anti-wrinkle (toxin) | "typically last between three and four months. Some people may experience results for as little as two months, while others notice benefits for up to six." | https://www.saveface.co.uk/en/blog/post/how-long-does-botox-last |
| Lip filler | "lip filler injection last for 6-18 months" | https://www.saveface.co.uk/en/page/lip-enhancement |
| Profhilo | "last for approximately 6 months" | https://www.saveface.co.uk/en/page/profhilo |
| Polynucleotides | "can last between six months to a year … maintenance treatments are recommended every 6 to 12 months … prices typically range from £250 to £500 per session" | https://www.saveface.co.uk/en/page/polynucleotides |
| Polynucleotides, courses | "from £135 for the eye area, with full-face courses (usually three sessions) ranging between £365 and £540" | https://www.saveface.co.uk/en/blog/post/best-regenerative-injectables-polynucleotides-sculptra-radiesse-profhilo-microneedling |
| Radiesse / Sculptra | Radiesse lasts 12–18 months; Sculptra £430 per vial; Profhilo Structura £225–£410 per session | same Save Face article |
| Cheek filler | **No duration source collected** (gap). Do not use a number. | — |

## 3 · Real people's spend (VERBATIM, Save Face article)

Source: https://www.saveface.co.uk/en/blog/post/the-young-women-racking-up-debt-in-pursuit-of-the-perfect-face
- "Getting Botox on my forehead costs me £400 every time but I can't not have it … every four months"
- "costs her over £1,000 a year"
- "around £180 a time … spent over £2,000"
- "cost varies from around £100 to £350 per treatment"

Fresha (SNIPPET from search, not opened): "Anti-wrinkle injections typically cost between £30 and £395 per area." Treat as a weak source.

## 4 · £ per year: clinic route vs cream (INFERENCE, using the prices and durations above)

| Route | Per session (low–high from §1) | Sessions per year (from §2) | **£ per year** |
|---|---|---|---|
| Anti-wrinkle, 1 area | £160–£250 | 3–4 (every 3–4 months) | **£480–£1,000** |
| Anti-wrinkle, 3 areas | £220–£420 | 3–4 | **£660–£1,680** |
| Lip filler (~0.5–1 ml) | £180–£425 | 0.7–2 (lasts 6–18 months) | **~£120–£850** |
| Profhilo, year 1 | loading £370 (Shore, 2 sessions) to 2 × £395–£475; then ~1 maintenance (£200–£475) at about 6 months | 3 | **~£570–£1,425** |
| Polynucleotides, year 1 | loading course £650–£750 (Shore, sk:n), + 1 maintenance (£200–£275) | 3 + 1 | **~£850–£1,025** (HSSC at £395 each: ~£1,580) |
| Skinvive | £275–£500 | ~1.3 (every 9 months, per Shore) | **~£365–£670** |
| A typical "tweakment stack" (3-area toxin plus Profhilo) | — | — | **~£1,230–£3,100** |
| **Our cream** (Selfnamed Peptide Ageless AM/PM 50 ml) | our cost £10.50 ex VAT (handoff); retail price not set yet | assume 1 jar a month (pot life is an assumption; F1 to confirm) | **12 × retail price.** At £30–£45 a jar that is £360–£540 a year. |

**Framing note (compliance):** state it as a cost comparison only, for example: "A three-area toxin plan runs £660–£1,680 a year at UK clinics (sk:n, Harley Street Skin Clinic, Shore Skin price lists)." Never say "same results", "Botox in a jar" or "replaces injections". S1 owns the ASA/CAP wording.
