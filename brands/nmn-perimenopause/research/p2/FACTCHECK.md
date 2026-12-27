# Fact-check brief (playbook §20 B) — 27 Dec 2026

You are a SKEPTIC. Your job is to REFUTE, not confirm. The playbook's words: "skeptics told to REFUTE, not confirm: the wedge, "the market is real", the authority, the mechanism / science, the economics, AND every historical / heritage / medical / statistical fact that could go into ad copy… Each → CONFIRMED (with URL) or CORRECTED (right fact + URL)."

Scope of the study: US women in perimenopause who are exhausted; no product chosen. Folder: /home/user/NG/brands/nmn-perimenopause/research/p2/ (docs in docs/, evidence in this folder and one level up, quote bank DATABANK.csv, rules in BRIEF.md and STANDARDS.md).

How
- Pull the claims in your scope out of the doc(s): every number, study result, date, competitor fact, count and quote a decision or an ad line could rest on. Prioritise the ones stated most confidently and the ones in "So What" lines and headers.
- For each, go to the PRIMARY source yourself (PubMed via eutils curl, the official page, the ad or store page, or a fresh python3 -I tally of the CSV) and try to break it: wrong number, wrong population (age, country, menopause stage), wrong year, abstract says something narrower, sample too small or self-selected, tool estimate presented as fact, count that depends on how the sample was built, quote not found at its URL or row.
- Verdict per claim: CONFIRMED (URL, what you read) · CORRECTED (the right fact + URL) · NOT VERIFIABLE (what blocked you). Never mark CONFIRMED from the lane files alone.
- Do not edit the docs. Do not go around any block (no logins, captcha solving, bot-check bypass, stealth modes, paid Reddit/social providers). No commit. Keep paid tool use under about 40 Firecrawl credits and report it.

Output: the file named in your task, as a table `# | claim (verbatim from the doc) | doc + section | verdict | right fact / what you read | URL`, then a short list "Corrections the docs must make" in order of how much they change a decision, then "Could not verify". Final report under 200 words: counts of each verdict and the five corrections that matter most.
