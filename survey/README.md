# Optional survey: how renters in Vienna search (SEO 2)

Complements Q1 (where LOLA is visible) and Q2 (whether an agent picks LOLA) with the renter's side: where people look first, how much they trust AI answers, and whether they know LOLA.

- items.csv uses the format of rkarpienko/rdmai_survey survey/items.csv (name, block, construct, text, scale, reverse, source).
- Scales likert7, freq, yesno, age, gender, acknowledge exist in R/01_survey.R. New lists `trade` and `first_source` are in choices_extra.csv: add them to the choices tribble in R/01. `text` (open answer for unaided awareness) needs `type = "text"` instead of select_one in R/01.
- Order matters: ask aware_unaided BEFORE anything names LOLA, then aware_aided.
- Sources are constructs adapted from the papers, not validated scales. All 6 papers checked on 14 Dec: DOI, title, authors, year, journal match (see source_check.csv).
- Sample: same items for everyone; enough people per trade to compare (aim ~30 per group you compare). Anonymous, no names or e-mails, consent first, EU server on Kobo.
- Analysis: item means, share by first_source, trust_ai_answer by ai_search_freq, aided awareness rate.
