# Audit — guide-gk.md lines 1–254 (Reviewer-Auditor)

Scope: overview, "Numbers worth memorizing", licensing, disqualifications, inspection, basic control, shifting, seeing/communicating, speed. I checked every number, rule, step and "always/never" claim against the manual (dmv60a.pdf, offsets 0 / 100000 / 200000) and the Virginia Supplement (dmv60v.pdf) through WebFetch. The "50 questions, 40 to pass" figure on line 3 is labeled as coming from the school/DMV, so I accepted it.

Verdict: **BLOCK, 5 defects.** Everything else checked out, including all 20 items in the memorize list, every section number cited, and every VA Supplement claim.

## Defects

**1. Line 80: wrong trigger for the personal-vehicle rule (1.3.7)**
- Current: `An alcohol, drug or felony conviction in your car costs the CDL **one year**; a second in either vehicle is **life**.`
- Replace with: `If your car license is revoked or suspended for an alcohol, drug or felony violation, you lose the CDL for **one year**; a second conviction in either vehicle is **life**.`
- Evidence (offset 0, 1.3.7): "due to alcohol, controlled substance or felony violations, you will lose your CDL for 1 year." / "If you are convicted of a second violation in your personal vehicle or CMV you will lose your CDL for life." In the manual, the one-year loss follows from losing the personal license, not from a conviction alone.

**2. Line 124: parking-brake check leaves out the trailer step (2.1.5, Step 7)**
- Current: `Parking brake: set it on the power unit only, low gear, pull gently against it.`
- Replace with: `Parking brake: set it on the power unit only (trailer brake released), low gear, pull gently against it; then repeat for the trailer with its brake set and the power unit's released.`
- Evidence (offset 0, 2.1.5): "Set parking brake (power unit only)" / "Repeat the same steps for the trailer with trailer parking brake set and power unit parking brakes released". the student is testing in a Class A combination, and as written the line reads as the whole check.

**3. Line 188: "main way" is not in the manual (2.4.2)**
- Current: `**Mirrors** are your main way to see sides and rear.`
- Replace with: `Check your **mirrors** regularly to see what's beside and behind you.`
- Evidence (offset 0, 2.4.2): "It's important to know what's going on behind and to the sides." Then "Check your mirrors regularly". The manual never calls mirrors the main way to see.

**4. Line 202: "up to 500 feet" misstates the hill/curve rule (2.5.2)**
- Current: `- Behind a hill or curve: move the rear one back, up to **500 feet**`
- Replace with: `- Hill, curve or anything else hiding the truck within **500 feet**: move the rear device back beyond it`
- Evidence (offset 0, 2.5.2): "Back beyond any hill, curve, or other obstruction that prevents other drivers from seeing the vehicle within 500 feet." The 500 feet is a sight distance. It is not a maximum distance for placing the device.

**5. Line 234: hydroplaning, the 30 mph figure is tied to the wrong water condition (2.6.2)**
- Current: `It can happen as low as **30 mph**, with not much water, especially with low tire pressure or worn tread.`
- Replace with: `It doesn't take much water, and with a lot of water it can happen at speeds as low as **30 mph**. It's more likely with low tire pressure or worn tread.`
- Evidence (offset 0, 2.6.2): "It does not take a lot of water to cause hydroplaning." / "Hydroplaning can occur at speeds as low as 30 mph if there is a lot of water." The current line puts the two sentences together the wrong way round.

## Judgment notes (annotate, not block)
- Line 96: "pre-trip". The manual's 2.1.2 names the three types "Vehicle Inspection", "During a Trip" and "After-trip Inspection and Report". "Pre-trip" is the common name, so it's fine, but the DMV test may word it the manual's way.
- Line 186 (and 199): the manual says "about one block" at "lower speeds", not "in town". It's a close paraphrase.
- Line 194: "In dim light" matches the manual only loosely. The manual says "At dawn, dusk, in rain, or snow" (2.5.2), which is more specific and likely to be how the test asks it.
- Lines 20 / 126: 3.1 also requires a cargo re-check "After every break you take during driving." The cargo topic probably covers this, but the memorize list could add it.
- Line 122: in the manual, the walk-around starts with light checks at the front and turning on the right turn signal before the left-front checklist. This is a minor ordering detail.
- Length and tone: tight and plain-English throughout, with no padding found.

## Add-on: revised bank questions
- **gk-102: PASS.** The key "10,000 pounds" matches 1 intro: "Any combination of vehicles with gross combination weight rating (GCWR) of 26,001 or more pounds falls in Group A" + "provided the GVWR of the vehicle(s) being towed is more than 10,000 pounds." 5,000, 16,000 and 26,000 are each clearly wrong, so there is one defensible answer. The quote is near-verbatim and the ref is right.
- **gk-129: PASS.** The key matches 2.1.6: "within the first 50 miles of a trip and every 150 miles or every three hours (whichever comes first)." The new choice D (25 mi / 100 mi / 2 hr) is not what the manual requires, so there is one defensible answer. Annotation only: D is a stricter schedule, and a very literal reader could argue that checking that often still "complies". The stem asks when you *must* check, which rules this out, so I'm not blocking. It would be airtight if D used a looser schedule (e.g. "within the first 100 miles, then every 200 miles or 4 hours").
