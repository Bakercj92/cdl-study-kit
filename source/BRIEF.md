# CDL Study Kit — build brief (data format, question rules, audit protocol)

## What this is
A study kit for the Virginia Class A CDL tests, built in test order. Part 1 = the **DMV General Knowledge (GK) permit test**: 50 questions, 40 correct (80%) to pass.

## The source of truth
- Virginia Commercial Driver's Manual (AAMVA modernized manual, DMV 60A): https://www.dmv.virginia.gov/sites/default/files/forms/dmv60a.pdf  (~527K characters of text)
- Virginia Supplement (DMV 60V): https://www.dmv.virginia.gov/sites/default/files/forms/dmv60v.pdf
- The GK test covers manual **Section 1 (Introduction), Section 2 (Driving Safely), Section 3 (Transporting Cargo Safely)**, plus Virginia-specific rules from the Supplement.
- Section map from a first pass: chars 0–100K hold Section 1 and Section 2.1 through 2.7.1 (Space Ahead). Section 2 continues after 100K; Section 3 follows it; Section 4 (Passengers) comes next and is OUT of scope.

## How to read the manual (important)
Direct downloads from dmv.virginia.gov are blocked in this workspace (403). Use the **WebFetch** tool on the PDF URL with `offset` (100000-character slices). WebFetch answers through a small model that will NOT reproduce long verbatim text (quotes cap near 125 chars), so ask narrow, specific prompts: "list every number, distance, time, rule and definition in subsection 2.6, each with the subsection number and a short exact quote under 120 characters". Make several narrow calls per slice rather than one broad one. Every fact you record must carry a subsection number and a short exact quote from the manual. If the tool paraphrases instead of quoting, mark the fact `[paraphrase]`.

## Hard rules
- **Nothing from memory.** Truck-driving trivia you "know" may differ from this edition. If the manual doesn't say it, it doesn't go in.
- Separate verified (quoted) from paraphrased.
- Plain English; concise. No padding.
- Keep working files inside this repo.

## Roles
- Researchers (parallel by manual slice) → `research/facts-*.md`
- Writers → `source/guide-*.md` + `source/bank-*.json`
- Builder → the page (`source/build/`)
- Reviewer → checks every answer key against the manual itself, not against the fact sheets (`audits/`)

## Data contract (Writer produces, Builder consumes)
`bank-gk.json`:
```json
{
  "test": "gk", "title": "General Knowledge", "passPct": 80, "examLength": 50,
  "topics": [ {"id": "inspection", "name": "Vehicle inspection", "refs": "2.1"} ],
  "questions": [
    {"id": "gk-001", "topic": "inspection", "ref": "2.1.5",
     "q": "question text", "choices": ["A", "B", "C", "D"], "answer": 2,
     "why": "one or two plain-English sentences explaining the right answer",
     "quote": "short exact manual quote (<120 chars) that proves it",
     "audit": "pending"}
  ]
}
```
`answer` is the 0-based index into `choices`. Topic ids double as anchors in the guide: guide headings that start a topic end with `{#topic-id}`.

`guide-gk.md`: plain-English study guide in Markdown. Top: a one-screen overview of the test (format, pass mark, what it covers, the handful of numbers worth memorizing). Below: one section per topic, `## Topic name {#topic-id}`, short prose plus "Numbers to know" lists where the content really is a list.

Future sessions add `bank-ab.json` + `guide-ab.md` (Air Brakes), `bank-cv.json` + `guide-cv.md` (Combination), `bank-hm.json` + `guide-hm.md` (Hazmat), etc. The page build must pick up any bank-*.json / guide-*.md pair without code changes.

## Topic list (fixed — use these ids exactly): topics-gk.json

## Question-writing rules (bank writers)
- Every question tests one fact from the fact sheets, and its `quote` must be a real quoted line from the sheet (not a [paraphrase] line) whenever one exists. If you can only support it with a [paraphrase] line, set `"quote"` to the paraphrase text and add `"weak": true` so the auditor looks harder.
- Copy the sheet's subsection number into `ref`.
- 4 choices (3 is fine when the manual's list has only 3 plausible options; True/False style is fine as 2 choices: "True","False"). Wrong choices must be plausible and clearly wrong per the manual — prefer distractors built from other real numbers/rules in the manual. Never two defensible answers.
- Mirror how the DMV test asks: practical "what should you do" questions and key numbers. Turn the manual's own "Test Your Knowledge" questions into multiple choice when the sheet records their answer.
- Use "All of the above" sparingly (under 10% of your questions) and only when every listed item is in the manual.
- Skip anything the sheets flag as missing/unsupported (e.g. the reason for pocketing the key, GVW/GCW definitions, under-21 BAC, retest waits). Nothing from memory.
- `why`: 1–2 plain-English sentences, the way a knowledgeable friend would explain it. Set `"audit": "pending"`.

## Audit protocol (Reviewer-Auditor)
- Check every question against the MANUAL / SUPPLEMENT ITSELF via WebFetch (use the offset slice that holds the question's `ref`), never against the fact sheets alone. Batch 8–15 claims per WebFetch call, each phrased as a concrete statement, and ask for SUPPORTED / CONTRADICTED / NOT FOUND plus a short exact quote for each.
- For each question verify: (1) the keyed answer is what the manual says; (2) no other choice is also defensible under the manual; (3) the `quote` text actually appears in the manual (near-verbatim is fine); (4) `ref` points to the right subsection; (5) the `why` says nothing the manual doesn't.
- Verdicts per question: PASS · FIX (objective defect with a specific correction — wrong key, second defensible answer, bad quote, wrong ref, why overstates) · DROP (can't be supported by the manual at all).
- Write `audit-<part>.json`: `{"<id>": {"verdict": "PASS|FIX|DROP", "defect": "...", "correction": "exact replacement field values, e.g. {\"answer\": 1}", "evidence": "short manual quote + slice offset"}}`. Write a short `audit-<part>.md` summary: counts, the defects, and any judgment-call annotations (tone, difficulty, coverage) separately from defects.
- Slice offsets: 0 = Sec 1 + 2.1–2.7.1 · 100000 = 2.7.1–2.22.1 · 200000 = end of Sec 2 + Sec 3. Supplement: https://www.dmv.virginia.gov/sites/default/files/forms/dmv60v.pdf
