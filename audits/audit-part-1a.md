# Audit: bank-part-1, part 1a (licensing, disqualifications, inspection)

Scope: gk-101 to gk-130 (30 questions: licensing 10, disqualifications 8, inspection 12). Every item was checked against the manual (dmv60a, WebFetch offsets 0 and 200000) or the VA Supplement (dmv60v). The fact sheets were not used as evidence.

**Result: 25 PASS, 5 FIX, 0 DROP.** All 30 answer keys are correct, and no question has a second defensible answer. Four of the five defects are in the `why` text, and one is a wrong `ref`.

## Defects (FIX)

- **gk-102**: The `why` says "Class A is about the trailer" and leaves out the GCWR 26,001+ condition. That teaches an incomplete rule. Corrected `why` requires both conditions.
- **gk-108**: The `ref` "VA-Supp: CLP" is wrong. In the Supplement, the 14-day hold rule sits under **CDL Endorsements**, not under Commercial Learner's Permit. The CLP section only says the permit is valid for one year. Change `ref` to "VA-Supp: CDL Endorsements". Two separate fetches gave the same heading, but the PDF's layout could still be throwing that off.
- **gk-111**: The `why` cites ".08% car limit", which the manual never states. It also makes the .08% distractor look legitimate. That fact is removed.
- **gk-127**: The `why` says slow air build-up "points to a problem with the air system". The manual says nothing about what slow build-up means. Replaced with the next manual line (build to governor cut-out, about 120 to 140 psi).
- **gk-129**: The `why` says "Loads settle early". The manual gives no reason for the 50-mile check, in 2.1.6 or in 3.1. Replaced with the manual's own purpose, "to keep the load secure".

Exact replacement values are in `audit-part-1a.json`.

## Annotations (judgment calls, not blocking)

- **gk-105**: The `quote` is only the lead-in line ("The only endorsements that may be added to a CLP are:"), so on its own it doesn't prove P/S/N. The manual confirms P, S, N follows. Fine to keep. A better quote isn't possible because the tool can't reproduce the list.
- **gk-113**: Same pattern: the quote is the lead-in to the one-year list. The manual's list does include "Leaving the scene of an accident involving a CMV."
- **gk-121**: The `why` says "hard to control". The manual says "can make it hard to steer". Optional wording tweak.
- **gk-122**: Optionally add the manual's follow-on line: "...but any defect could be dangerous". That way the student doesn't take away the idea that missing fewer than a quarter of the leaves is fine.
- **gk-114**: "Major first offense" is the writer's phrase, not the manual's. It's harmless because DUI is given as the example. Note: a felony involving controlled substances is a lifetime loss even on a first offense (1.3.2), which the question doesn't touch.
- **Coverage**: Licensing doesn't cover the other 1.4 rules: telling the DMV within 30 days about out-of-state convictions, and the 10-year employment history. Both are in the manual and are fair game for the test. It also doesn't cover the CLP P/S passenger prohibition.
