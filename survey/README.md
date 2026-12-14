# Optional survey: how renters in Vienna search (SEO 2)

Complements Q1 (where LOLA is visible) and Q2 (whether an agent picks LOLA) with the renter's side: where people look first, how much they trust AI answers, and whether they know LOLA.

- items.csv uses the format of rkarpienko/rdmai_survey survey/items.csv (name, block, construct, text, scale, reverse, source).
- Scales likert7, freq, yesno, age, gender, acknowledge exist in R/01_survey.R. New lists `trade` and `first_source` are in choices_extra.csv: add them to the choices tribble in R/01. `text` (open answer for unaided awareness) needs `type = "text"` instead of select_one in R/01.
- Order matters: ask aware_unaided BEFORE anything names LOLA, then aware_aided.
- Sources are constructs adapted from the papers, not validated scales. All 6 papers checked on 14 Dec: DOI, title, authors, year, journal match (see source_check.csv).
- Sample: same items for everyone; enough people per trade to compare (aim ~30 per group you compare). Anonymous, no names or e-mails, consent first, EU server on Kobo.
- Analysis: item means, share by first_source, trust_ai_answer by ai_search_freq, aided awareness rate.

## Kobo form (live survey)
- `seo2_rental_search.xlsx` is the Kobo form (XLSForm). It is built by `python survey/build_kobo_form.py` from items.csv + choices_extra.csv, with the same sheets, scales and checks as R/01_survey.R. Checked with pyxform 5.0 and ODK Validate: no errors.
- Pages: intro + consent (required, the other pages show only after it), you and renting, how you search, unaided awareness (own page, nothing names LOLA before it), attitudes + intention, aided awareness (the only row that names LOLA), age and gender. intention sits before aware_aided so the LOLA name does not prime it.
- Respondents see a short aware_unaided label, without the note for the team. Sources are not shown to respondents.
- Live link (deployed 14 Dec 2026): https://ee-eu.kobotoolbox.org/x/KeCBti0d
- Deploy by hand on https://eu.kobotoolbox.org (EU server, GDPR). The lecturer's R script points to kf.kobotoolbox.org: change `kobo` to `https://eu.kobotoolbox.org` if you use it to download answers.
