# Writer brief — one doc of the four (27 Dec 2026)

You WRITE one research doc from evidence already collected. You do not collect new evidence, except to open a source URL when you need to confirm a quote or number you are about to use.

Read, in this order, all in /home/user/NG/brands/nmn-perimenopause/research/p2/:
1. BRIEF.md (scope: one problem, NO product), STANDARDS.md (the playbook's rules for every section), SPINE.md (the lead's decisions, corrections and confidence flags).
2. The verbatim playbook text for each of your sections: sec/<n>.md. Every heading, bullet and sub-bullet in those files is a requirement. Also the rows for your sections in step1-ledger.md (columns: id | verbatim text | kind | section | output doc | status | where).
3. The evidence files named in your task, plus DATABANK.csv (1,353 rows: B2-… product reviews, P2C-… discussion) and DATABANK-counts.md (script tallies of every tag: all / discussion / reviews / perimenopause-stated).

How to write
- Follow the playbook section by section, in page order, line by line. For every line: the answer + the evidence + where the playbook asks, a closing **"So What → do this"** line. List sections give the FULL set with counts, highest first, never one or two examples.
- Every pain, desire, objection, failed solution, trigger, misconception, belief and emotional state is ranked by a real count from DATABANK.csv (re-tally with python3 -I if you need a cut the counts file lacks; say how you counted). Show discussion and review counts separately; never rank on brand-hosted reviews alone.
- Every quote is VERBATIM from a lane file or the bank, with its row id or URL. Never invent, tidy or merge a quote, a number, a competitor or a run length. Every claim carries a source tag [S1], [S2]… matching a numbered Sources list at the end of your doc (URL · platform · date read), and a solidity label: VERBATIM · SNIPPET · DATA · INFERENCE. Keep INFERENCE rare and labelled. Missing evidence = "NOT PROVEN" + what was searched.
- Report evidence against as fully as evidence for. Carry the confidence flags from SPINE.md onto the rows they apply to.
- Product is NOT chosen: handle product-dependent lines exactly as SPINE.md "Fixed inputs" says.
- Health wording: describe what studies found; never write that anything treats, cures or prevents a condition; never tell anyone to skip medication.
- Plain English, 5th–8th grade reading level for anything in her voice. Phone-friendly: a big header per section (## §n · name), smaller headers for sub-parts, short blocks; tables only where the playbook asks for columns, max 4 columns.
- Start the doc with: title, a "Top 5 takeaways" heading with the line "(written by the lead after the fact-check)", then "Conflicts with the spine" (or "none").
- Do not use "she" as proof of gender: follow the data and say what is proven.

Output
- Your doc: docs/<DocN>.md. Your coverage file: docs/<DocN>-ledger.md with one line per ledger row of your sections: `L### | done | <section header where it is satisfied>` or `L### | blocked | <reason>`. A row you cannot satisfy is "blocked" with the reason, never silently done.
- No git commit, no other files, no launching agents. Final report under 200 words: sections written, rows done/blocked, conflicts with the spine, anything the evidence could not support.
