# Audit part 2b: rail-crossings, mountain, emergencies, crashes-fires

Scope: 36 questions (gk-231 to gk-266) from bank-part-2.json. Each was checked against the manual itself (DMV 60A) through WebFetch at offset 100000 (sections 2.15 to 2.21), plus offset 200000 for the fire-class table. The fact sheets were not used as evidence.

**Counts: 35 PASS, 1 FIX, 0 DROP**

## Defects

- **gk-248 (FIX, `why`):** The explanation borrows the reason for a different situation. "You won't force anyone into the opposing lane and a possible head-on crash" is the manual's reason for moving right when you are *blocked on both sides*. For an oncoming driver who has drifted into your lane, the manual gives a different reason: that driver will naturally swerve back into their own lane. The keyed answer (move right) is correct. Only the `why` needs replacing (exact text is in the JSON).

## Checked and confirmed (no defect)

- Every subsection ref checked out. gk-245's ref "2.16" is correct: the brake-fade line sits in the 2.16 introduction, before 2.16.1.
- Every key number matched the manual: 14 s for a single track and more than 15 s for a double track; 15 to 50 ft; 5 mph below safe speed (40 to 35 mph); about 3 seconds of braking; about 20 mph before braking on the shoulder.
- gk-263: gasoline is Class B in the fire table (offset 200000), so B:C covers it. The keyed answer, wood/paper/cloth, is the only choice B:C is not designed for.

## Judgment-call notes (not defects; for the student or the Writer)

- **gk-251:** The manual says pumping "*sometimes*" builds enough pressure, and the quote drops that word. The `why` says "can build", which keeps the hedge, so I passed it. If you want, put "Sometimes" back at the start of the quote.
- **gk-233:** The manual never describes the crossbuck's color or shape. That only matters for the distractor "White X-shaped crossbuck", which is still clearly wrong because it isn't the advance warning sign. No change needed.
- **gk-237:** This is an "All of the above" question. All three items are in the manual's list (2.15.6), so it's allowed. Keep an eye on the bank-wide count against the under-10% rule.
- **gk-236:** The `why` says "call 911". The manual says "Call 911 or other emergency number", so this is fine.
