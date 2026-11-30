# Audit — guide-gk.md lines 255–585 (space through cargo)

Auditor: Reviewer-Auditor (did not write the guide). Method: every number, rule, step and always/never claim checked against the Virginia CDL Manual (DMV 60A) via WebFetch, offsets 0 / 100000 / 200000. Guide not edited.

**Verdict: BLOCK — 5 defects (all small wording/strength fixes; no wrong numbers found).** Every number in the range checked out: following distance, 60/120-day and $2,750/$11,000 penalties, 3.8 s / 4.6 s, midnight–6 a.m., 6 h triples risk, 8–9 h, 100 mi/2 h, 15–20 min nap, 250 / 350–500 / 500 ft, 4/32 and 2/32, 2 h/100 mi tires, 15–50 ft, 14 s / >15 s, 5 mph / 3 s / 40→35, 20 mph off-road, 1 s stab braking, ABS dates 1997/1998/1999 and 10,000 lb, 5 mph ABS lamp, 12 oz / 5 oz / 1.5 oz, .04 (1.3.2), 9.84 in (250 mm), four placards, UN/NA four-digit ID, 50 mi / 3 h / 150 mi, half the cargo weight, one tie-down per 10 ft with a minimum of 2.

## Defects

**1. Line 425: stated more strongly than the manual (2.17.1)**
- Current: `**Go right.** If an oncoming driver drifts into your lane, moving right is best, and still usually best if blocked on both sides: at least you won't push anyone into a head-on.`
- Replace with: `**Go right.** If an oncoming driver drifts into your lane, moving right is best. If you're blocked on both sides, moving right may still be best: at least you won't push anyone into a head-on.`
- Evidence (offset 100000, 2.17.1): "If you are blocked on both sides, a move to the right may be best." The manual says "may", not "usually".

**2. Line 460: stated more strongly than the manual (2.19.2)**
- Current: `then **counter-steer** quickly as the truck comes back on course, or it'll skid the other way (2.19.2).`
- Replace with: `then **counter-steer** quickly as the truck comes back on course, or it may skid the other way (2.19.2).`
- Evidence (offset 100000, 2.19.2): "Unless you turn the steering wheel quickly the other way, you may find yourself skidding in the opposite direction."

**3. Line 492: broader than the manual (2.21.3)**
- Current: `If unsure, especially with hazmat, wait for firefighters.`
- Replace with: `If you're not sure what to use, especially on a hazmat fire, wait for firefighters.`
- Evidence (offset 100000, 2.21.3): "If you're not sure what to use, especially on a hazardous materials fire, wait for firefighters." The manual is talking about which extinguisher to use, not being unsure in general.

**4. Line 528: the manual doesn't say this (2.23.2)**
- Current: `**Shipping papers** for hazmat must be tabbed or kept on top,`
- Replace with: `**Shipping papers** for hazmat must be clearly identified or kept on top of other shipping papers,`
- Evidence (offset 200000, 2.23.2): "you must identify shipping papers related to hazardous materials or keep them on top of other shipping papers." The word "tabbed" does not appear anywhere in 2.23.

**5. Line 579: stated more strongly than the manual, and doesn't match the guide's own body text at line 552 (3.1)**
- Current: `- Cargo checks: first 50 miles, then every 3 hours or 150 miles, and after every break`
- Replace with: `- Cargo checks: within the first 50 miles, after 3 hours or 150 miles of driving, and after every break`
- Evidence (offset 200000, 3.1): "After you have driven for 3 hours or 150 miles." The manual doesn't say "every" for the 3-hour/150-mile check (it does say "after every break"). Line 552 already has this right.

## Fire section: what the manual actually says (the writer's flag)

- **Figure 2.20 (Class of Fire / Extinguisher Type), offset 100000.** As extracted it reads: B or C, Regular Dry Chemical · A, B, C or D, Multi-Purpose Dry Chemical · D, Purple K Dry Chemical · B or C, KCL Dry Chemical · D, Dry Powder Special Compound · B or C, Carbon Dioxide (Dry) · B or C, Halogenated Agent (Gas) · A, Water · A, Water With Anti-Freeze · A or B, Water, Loaded Steam Style · B, On Some A, Foam. The writer was right that this is odd. It credits multi-purpose dry chemical with Class D and puts Purple K under D, which doesn't fit the body text (A:B:C) or Figure 2.21 (Class D needs specialized powders). The table's layout is garbled in extraction, so I can't tell whether the oddity is in the printed manual or comes from the extraction. **The guide correctly doesn't use Figure 2.20.**
- **Figure 2.21 (Class / Type of Fire / How to Extinguish)** straddles the slice boundary. Class A is at the end of offset 100000; Classes B–D are at the start of offset 200000.
  - A: Wood, Paper, Ordinary Combustibles. "Extinguish by Cooling a[nd] Quenching Using Water or Dry Chemicals."
  - B: "Gasoline, Oil, Grease, Other Greasy Liquids". Smothering, cooling or heat shielding with carbon dioxide or dry chemicals.
  - C: "Electrical Equipment Fires". Non-conducting agents such as carbon dioxide or dry chemicals. "DO NOT USE WATER."
  - D: "Fires in Combustible Metals". "Specialized Extinguishing Powders".
- **2.21.3 body text:** "The B:C type fire extinguisher is designed to work on electrical fires and burning liquids." / "The A:B:C type is designed to work on burning wood, paper, and cloth as well." / "Water can be used on wood, paper, or cloth" but not on an electrical fire ("can cause shock") or a gasoline fire ("it will spread the flames"). / "A burning tire must be cooled. Lots of water may be required."
- **Guide lines 494, 499 and 502 match all of this.** The rest of the fire text (lines 486–492) is also supported (2.21.1–2.21.3), apart from defect 3.

## Judgment notes (annotate, don't block)

- **Line 259:** the "30-foot truck at 55 = 4 seconds" example is correct arithmetic, but it's the writer's own example. The manual's own examples are the likelier test items: 40 ft → 4 s and 60 ft → 6 s below 40 mph; 40 ft → 5 s and 60 ft → 7 s above 40 (2.7.1, offset 100000). Consider swapping in "a 40-foot truck above 40 mph needs 5 seconds."
- **Line 345:** the manual gives the cap-removal steps (first stop, step back, then remove) for systems **without** a recovery/overflow tank (2.14.1). Consider adding "(on a system without an overflow tank)". The headline rule ("never remove until cooled") is right as written.
- **Line 470:** the manual says "ABS won't prevent power or turning skids" (2.18.8). The guide only covers the power/drive-wheel half. Consider "...doesn't prevent power (wheel-spin) or turning skids."
- **Line 499:** the class list comes from **Figure 2.21**, not the 2.21.3 text. Consider citing "(2.21.3, Fig. 2.21)".
- **Line 556:** "GCWR is the rating for the whole combination" is a fair plain-English gloss. The manual's actual definition is more technical: the power unit's label value, or the sum of the GVWRs/GVWs of the power unit and towed units, whichever is highest (3.2.1). Fine for this study level. Don't write a bank question that tests the gloss as if it were the definition.
- **Line 580:** the manual uses "should" for the tie-down counts (3.3.2). The guide's "at least" wording is fine.
- **Bank caution (outside this audit's scope):** any bank question built from Figure 2.20 rows (Purple K, multi-purpose = D, foam) can't be supported reliably. Prefer the 2.21.3 text and Figure 2.21.
- **Not flagged, per instruction:** the guide gives no liver rate in 2.22.1, which is correct given the manual's conflicting figures. Also checked and correct: the line 365 placement of "All passenger and hazmat vehicles must stop" (it sits under Advance Warning Signs in 2.15.2), and the 15–50 ft rule applying only when there's no stop line.
