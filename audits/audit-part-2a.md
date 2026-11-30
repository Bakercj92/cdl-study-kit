# Audit part 2a: space, hazards, conditions (gk-201 to gk-230)

Checked against the manual itself (DMV 60A via WebFetch, offset 100000 for 2.7.1 to 2.14.1; offset 0 to confirm the 2.7.1 "Space Ahead" heading). 7 batched claim checks.

**Counts:** 29 PASS, 1 FIX, 0 DROP (30 questions).

## Defects
- **gk-214 (FIX, why overstates):** says ramp speeds are "often set with cars in mind." The manual only says posted ramp speeds "may be safe for automobiles, but may not be safe for larger vehicles or heavily loaded vehicles" (2.8.2). Replacement `why` is in audit-part-2a.json. Answer key, quote and ref are correct.

All 30 keys, quotes and refs check out. The refs were confirmed by subsection title: 2.7.1 Space Ahead, 2.7.2 Space Behind, 2.7.3 Sides, 2.7.4 Overhead, 2.7.6 Turns, 2.7.7 Cross/Enter, 2.8.1, 2.8.2 Hazardous Roads, 2.8.3 Drivers Who Are Hazards, 2.9.4 Phones, 2.9.5 Texting, 2.9.7, 2.10.1, 2.10.3, 2.11.2, 2.11.5, 2.12, 2.13.1, 2.13.2, 2.14.1.

## Judgment calls (annotate only, not blocking)
- **gk-223 distractor "Opening the window and turning up the radio":** 2.11.2 does suggest "Keep cool by opening the window or using the air conditioner" as an alertness tip. The stem's "only safe cure" wording rules it out, so it isn't a second right answer, but a student who half-remembers the window tip could hesitate. Consider swapping it for "Turning up the radio," which the manual never offers as a fix.
- **gk-227 distractor "Apply heavy brake pressure and throttle at the same time":** this sits close to the manual's real technique for *crossing* water (low gear, "Increase engine rpm and cross the water while keeping light pressure on the brakes"). "Heavy" makes it wrong, so it's fine as a trap, but it's worth a line in the guide so the crossing technique and the drying technique don't get mixed up.
- **gk-224 why:** "pull off until it clears." The manual says "until visibility is better." Same meaning, no fix needed.
- **Coverage:** nothing on 2.7.5 Space Below (low-clearance ground, railroad tracks, dips). The ramp/off-ramp and 2.9.4 phone-penalty items are good DMV-style picks.
