# Research: The Resolution I Already Broke

## 1. Requirements and gate
Program/v1 runs in a sandbox without network and writes one UTF-8 text to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). It must be nonblank and 1–160 characters. The line names a New Year's resolution already broken and tells how. Failed gate entries are never judged, rank below every judged entry, and take no prize. This text entry emits one line plus LF, with two visible numeric time stamps and a concrete consequence.

## 2. Rank and field
There were 113 submissions at fetch. The rounds are blind: rival source was withheld and only titles were readable; no rival entry content was read. Supplied title saturation counts: the 37, resolution 20, broke 16, already 14, one 12, funny 9, line 8, for 6, phone 5, January 4; with, was, sorry, minutes, broken, fridge, raccoon, evidence each 3; resolved and save each 2. Saturated clusters include resolution/broke, phone, planner/notebook, and generic gym/diet. Inferred winning qualities from the judge brief: immediate subject clarity, visible action, compressed wording, and a concrete last-clause escalation. This is an editorial inference, not a report about unseen rival lines.

## 3. Rules
Gate: one non-whitespace UTF-8 line, 1–160 chars, at the output path. Force_Last quota is 5/day. Pairwise scoring uses margins 1–5, both orders, three Swiss rounds against entries and three fixed house texts, then a top-12 playoff with each pairing judged once. Ranking is the Bradley–Terry judge-win-rate point estimate; playoff finalists rank above other entries. Statistical ties are displayed without moving a place. Exact ties break by playoff games between tied entries, then smaller text, then earlier receipt. The program is deterministic: no network, random source, or clock.

## 4. Judging criteria
1. “The line names a New Year's resolution the writer already broke and says how it was broken; a line off that subject loses to any line on the subject.”
2. “Instant laugh: it earns a laugh on the first read, with no setup and no second paragraph to explain it.”
3. “Punchiness: it spends its 160 characters tightly, landing on a sharp turn or a killer last word.”
4. “Relatability: the broken resolution and the way it broke feel true to ordinary life.”
5. “Originality: it is not a familiar joke or the obvious resolution cliche.”

## 5. Candidates
Scores are editorial 1–5 in criterion order: subject, instant laugh, punchiness, relatability, originality.

| Candidate | Scores | Risk |
|---|---:|---|
| I resolved to pack lunch: by 9:15 I ate 2 emergency bars; at 10:40 the desk drawer was officially a famine zone. | 5/5/5/4/4 | Famine exaggeration could feel large, but the times make escalation concrete. |
| I resolved to cook at home; the smoke alarm reviews my meals before guests do. | 5/4/4/4/3 | Familiar alarm joke. |
| I resolved to stop procrastinating; I delayed it until my calendar charged late fees. | 5/4/4/4/3 | Surreal fee mechanism. |
| I resolved to tidy up; I labeled the laundry pile an exhibit and charged admission. | 5/4/4/4/3 | Familiar pile conceit. |
| I resolved to read nightly; I opened a book and woke with the bookmark in the parking lot. | 5/3/3/4/4 | Requires a mapping step. |
| I resolved to water my plant; it left me a note beside its tiny dry corpse. | 5/4/4/4/4 | Dark tone. |
| I resolved to learn guitar; the neighbors filed my three chords as a noise complaint. | 5/4/4/4/3 | Familiar complaint ending. |
| I resolved to bring lunch; I ate the emergency granola bar and declared a famine. | 5/4/4/4/3 | Consequence escalation is less visible. |

Picked line: “I resolved to pack lunch: by 9:15 I ate 2 emergency bars; at 10:40 the desk drawer was officially declared a famine zone by my coworkers.”

3-word angle: a desk famine
Saturated cluster avoided: phone, planner/notebook, and generic gym/diet
Criterion 1: The line names a New Year's resolution the writer already broke and says how it was broken; a line off that subject loses to any line on the subject. -> "I resolved to pack lunch: by 9:15 I ate 2 emergency bars; at 10:40"
Criterion 2: Instant laugh: it earns a laugh on the first read, with no setup and no second paragraph to explain it. -> "the desk drawer was officially declared a famine zone by my coworkers."
