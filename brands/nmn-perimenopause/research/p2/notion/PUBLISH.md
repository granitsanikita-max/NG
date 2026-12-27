# Publishing one research page to Notion (exact copy, no edits)

The owner has pre-approved these Notion writes. You write real content straight onto an existing, empty Notion page. No drafts, no comments, no suggested edits. Do not touch any other Notion page. Do not commit to git. Do not edit the chunk files.

You are given: a Notion page_id and an ordered list of chunk files. The chunk files are finished, fact-checked research. Your job is transcription, not writing.

## Steps
1. Load tools: ToolSearch `select:mcp__Notion__notion-update-page,mcp__Notion__notion-fetch`.
2. For each chunk file, in order, one at a time:
   - Read the whole file with the Read tool.
   - Call mcp__Notion__notion-update-page with page_id, command "insert_content", allow_async false, NO position (it appends), and content = the file's text copied EXACTLY, character for character.
   - Exact means: same words, numbers, quotes (many are real people's words, typos included), punctuation, curly quotes, dashes, symbols (→ · × ★ § ≥ ≤ –), links, bold markers, table pipes, list markers and indentation, blank lines. Keep every backslash that is in the file (`\$`, `\<`, `\|`): they are deliberate escapes. Do not add escapes. Do not shorten, summarise, tidy, re-order, fix or translate anything. Do not wrap the content in a code fence.
   - Wait for the call to return before sending the next chunk, so the order holds. If a call fails as too large, split that chunk at a blank line into two calls, in order. If it fails for another reason, read the error and retry once; if it still fails, stop and report which chunk.
   - Never send the same chunk twice. If you are unsure whether a call landed, fetch the page and look before re-sending.
3. Verify. Fetch the page (mcp__Notion__notion-fetch, id = page_id). Get the fetched text into a file: if the harness saved the result to a file, use that path; otherwise write the text between <content> and </content> to a file under /tmp/claude-0/s/723280983650/scratchpad/pubcheck/ (create it) exactly as returned. Then run:
   `python3 -I /home/user/NG/brands/nmn-perimenopause/research/p2/notion/verify.py <fetched file> <chunk files in order>`
   It prints a word-level match ratio and each difference.
4. Fix real differences (a dropped, changed, added or duplicated word, number or block) with update-page "update_content" (smallest exact old_str → correct new_str copied from the chunk file) or by inserting a missing block at the right place. Differences that only reflect Notion's formatting (tags, escapes, link doubling, spacing) or your own re-typing of the fetched text in step 3 are not page errors: confirm by looking at the page text you fetched before changing anything. Re-fetch and re-run the check after fixes.
5. Report in under 120 words: chunks sent, final match ratio, how many real differences were found and fixed, anything still wrong, any chunk that failed. Say plainly if the page is not complete.
