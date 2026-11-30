# Audit — bank-part-3 (gk-301 to gk-332)

Checked against the manual itself (dmv60a, WebFetch offsets 100000 and 200000) and the Virginia Supplement (dmv60v). The fact sheets were not used as evidence.

**Counts:** 28 PASS · 4 FIX · 0 DROP

## Defects (FIX)

- **gk-301** (sobering up): the `why` adds "might make you feel more awake" and "cold water". The manual doesn't say either. Replace it with the corrected `why` in the JSON. The key ("Only time") is right.
- **gk-325** (14-day CLP hold): `ref` is wrong. The sentence sits under the Supplement's **CDL Endorsements** heading, not Commercial Learner's Permit. The key (14 days) is right.
- **gk-327** (age 21 for interstate): the `why` says under-21 drivers "get" a K restriction. The Supplement says they "may be issued" one. Use the corrected `why`.
- **gk-328** (Class A towed-unit weight): choice "More than 26,001 lb" can also be defended, because a towed unit over 26,001 lb is also over 10,000 lb, so the combination would be Class A. Change that choice to "More than 5,000 lb". The answer stays index 0.

## Conflict ruling

**Both fact sheets are right: the manual says both things, in two places in 2.22.1.**
- "How Alcohol Works" (offset ~100000 slice): *"The liver can only process one-third an ounce of alcohol per hour, which is considerably less than the alcohol in a standard drink."*
- "What Determines Blood Alcohol Concentration?" (offset 200000 slice): *"The faster you drink, the higher your BAC, as the liver can only handle about one drink per hour"*

The two lines don't agree with each other. Don't write a question that asks for the liver's rate. If the guide mentions it, use the "only time sobers you up" point, which both passages support.

## Judgment-call annotations (not defects)

- **gk-314**: the `why` says heavy loads are "harder to slow and control" in bad weather or mountains. 3.2.2 doesn't give a weather-specific reason. The nearest line is "Overloading can have bad effects on steering, braking, and speed control." That's close enough to pass, but it's a paraphrase.
- **gk-309**: the fire-class table is Figures 2.20/2.21. Those figures are referenced from 2.21.3 Fire Fighting, but in the PDF text they print after the 2.22.1 heading. `ref` 2.21.3 is correct.
- **gk-310 / gk-311**: `ref` "3" points to the unnumbered Section 3 introduction. That's accurate.
- **gk-301**: "fresh air" is a fair distractor. The manual's own Test Your Knowledge asks "Coffee and a little fresh air will help a drinker sober up. True or False?", and the answer follows from "only time".
- Coverage: hazmat questions (gk-305 to gk-308) take up 4 of 8 in this topic. That's fine for the GK test, because the student is also taking the separate Hazmat test.
