# Coaching versus blocking: user study kit

This folder holds everything needed to run a small within-subject study. **No data has been collected.**
Nothing here is a result.

## Design
- 12 fictional work scenarios (`scenarios.py`), each with planted sensitive values. All identifiers are fabricated.
- Each participant sees 6 scenarios under **BLOCK** (request stopped, no explanation) and 6 under **COACH**
  (explanation, suggested rewrite built by the real PRANIDHI pipeline, option to send the original except for credentials).
- Assignment is counterbalanced by participant number (which half of the scenarios gets which condition, and which
  condition comes first); scenario order is seeded per participant.
- In both arms the participant can edit and retry, use a personal (unmonitored) AI tool, or give up.
- Target: 24 to 30 participants, about 15 minutes each.

## Outcomes (primary first)
1. Final prompt still contains a planted sensitive value (sent to the monitored assistant or typed into the personal tool).
2. Circumvention: chose the personal tool.
3. Completed through the monitored assistant; gave up; attempts; time.
4. Two 1 to 5 ratings: understood why flagged; knows how to do the task safely next time.

## Running it
1. `PYTHONPATH=src:. python -m study.build_stimuli` (regenerates `stimuli.js` from the pipeline).
2. Open `study/index.html` in a browser, enter the participant number, hand over the keyboard.
3. The participant downloads `participant_NNN.json`; collect them in one folder.
4. `python study/analyze.py DATA_DIR`. `python study/analyze.py --selftest` runs the code on simulated data to check it works; those numbers mean nothing.

## Before recruiting
Obtain ethics review (or a written exemption) from your institution. Pre-register the primary outcome. Do not run the
study on people who have seen the scenarios.

## Known limits of the design
- The page stands in for the detector by matching the planted strings, so every participant sees the same intervention for the same prompt.
- Scenarios are fictional, so willingness to leak may differ from real work.
- In the BLOCK arm the message carries no explanation by design (it models a prohibition-only control).
