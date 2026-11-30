# CDL Study Kit (Virginia, Class A)

A phone-friendly study site for the Virginia commercial driver's license tests, built from the official Virginia Commercial Driver's Manual.

**Open it:** https://bakercj92.github.io/cdl-study-kit/

## What's in it now

**General Knowledge** permit test: 157 practice questions in 16 topics, plus a plain-English study guide.

- **Practice by topic.** You get the answer and the reason right away, with the manual section and a short quote.
- **Mock test.** 50 random questions, no hints until the end, and a pass mark of 80% (40 of 50), the same as the real test.
- **Weak spots.** Drills the topics you're getting wrong.
- **Study guide.** The manual in plain English, with the numbers worth memorizing up front.

Coming next, in the order the tests are taken: Air Brakes, Combination Vehicles, Hazardous Materials, the vehicle inspection and air brake check, then backing and the road test.

## Put it on your phone

Open the link in your phone's browser.
- **iPhone (Safari):** Share → *Add to Home Screen*.
- **Android (Chrome):** menu → *Install app* or *Add to Home screen*.

Once it's installed it works offline. Your scores are saved on that device.

## How the answers were checked

Every question was written from the manual, then checked against the manual itself by a separate reviewer. A question only got in if the manual's own words support exactly one right answer. The `audits/` folder has every verdict and every fix. If the site and the manual ever disagree, **the manual wins**.

## What's in this repo

| Folder | What it is |
|---|---|
| `index.html`, `sw.js`, `manifest.webmanifest`, `icons/` | The website itself (one self-contained page, plus what makes it installable and offline) |
| `study-guide/` | The study guides as readable pages |
| `source/` | The question banks (`bank-*.json`), guides, topic list, and the build script that turns them into the page |
| `research/` | Fact sheets pulled from the manual, each fact tagged with its section number and a short quote |
| `audits/` | The answer-key and guide audits |

## Sources

- Virginia Commercial Driver's Manual (DMV 60A): https://www.dmv.virginia.gov/sites/default/files/forms/dmv60a.pdf
- Virginia Commercial Driver's License Supplement (DMV 60V): https://www.dmv.virginia.gov/sites/default/files/forms/dmv60v.pdf

The manual is published by the Virginia DMV and based on the AAMVA model manual. The short quotes here are used for study and point back to the section they come from. This is an unofficial study aid, not affiliated with the Virginia DMV or any school. Check the current manual and the DMV website for official rules.
