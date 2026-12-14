# survey/build_kobo_form.py: builds the KoboToolbox form (XLSForm) from the item list.
# Follows R/01_survey.R in rkarpienko/rdmai_survey (same sheets, scales, page groups),
# in Python so it runs without R. Upload the .xlsx by hand on eu.kobotoolbox.org.
# Needs:  survey/items.csv, survey/choices_extra.csv (run from the repo root).
# Writes: survey/seo2_rental_search.xlsx
# Run:    python survey/build_kobo_form.py
import csv
from datetime import datetime
from pathlib import Path

from openpyxl import Workbook

HERE = Path(__file__).parent
items = list(csv.DictReader(open(HERE / "items.csv", encoding="utf-8")))
by_name = {i["name"]: i for i in items}

# Labels shown to respondents, where items.csv holds a note for the team.
label_override = {
    "aware_unaided": "Which platforms or shops for renting equipment in Vienna can you name? "
                     "Write all that come to mind. You can leave it empty.",
}


def question(name):
    i = by_name[name]
    scale = i["scale"]
    qtype = {"acknowledge": "acknowledge", "text": "text"}.get(scale, f"select_one {scale}")
    return {"type": qtype, "name": name, "label": label_override.get(name, i["text"]),
            "required": "yes" if scale == "acknowledge" else "no",
            "appearance": "likert" if scale == "likert7" else ""}


def page(name, label, names, hint=""):
    return ([{"type": "begin_group", "name": name, "label": label, "hint": hint,
              "appearance": "field-list"}]
            + [question(n) for n in names] + [{"type": "end_group"}])


# Order matters: aware_unaided gets its own page before anything names LOLA.
# intention comes before aware_aided, so the LOLA name does not prime it.
survey = (
    [{"type": "note", "name": "intro", "label": "Renting equipment in Vienna: how you search",
      "hint": "About five minutes. Anonymous: no names, no e-mails. "
              "Used for teaching in the course RDMAI at WU Vienna."},
     question("consent")]
    + page("p1", "You and renting", ["trade", "rent_freq"])
    + page("p2", "How you search", ["first_source", "ai_search_freq", "ai_overview_read"])
    + page("p3", "Rental providers", ["aware_unaided"])
    + page("p4", "AI and renting: your view",
           ["trust_ai_answer", "verify_ai", "unique_neglect", "delegate", "p2p_trust", "intention"],
           hint="1 = strongly disagree, 7 = strongly agree")
    + page("p5", "One platform", ["aware_aided"])
    + page("p6", "About you", ["age", "gender"])
)
# Pages show only after consent is ticked (acknowledge stores 'OK').
for row in survey:
    if row["type"] == "begin_group":
        row["relevant"] = "${consent} = 'OK'"

choices = [
    ("likert7", "1", "1 strongly disagree"), ("likert7", "2", "2"), ("likert7", "3", "3"),
    ("likert7", "4", "4 neither"), ("likert7", "5", "5"), ("likert7", "6", "6"),
    ("likert7", "7", "7 strongly agree"),
    ("freq", "never", "Never"), ("freq", "less_than_monthly", "Less than once a month"),
    ("freq", "monthly", "A few times a month"), ("freq", "weekly", "A few times a week"),
    ("freq", "daily", "Daily"),
    ("yesno", "yes", "Yes"), ("yesno", "no", "No"),
    ("age", "18_24", "18 to 24"), ("age", "25_29", "25 to 29"), ("age", "30_39", "30 to 39"),
    ("age", "40_plus", "40 or older"),
    ("gender", "woman", "Woman"), ("gender", "man", "Man"), ("gender", "other", "Other"),
    ("gender", "no_answer", "Prefer not to say"),
]
choices += [(r["list_name"], r["name"], r["label"])
            for r in csv.DictReader(open(HERE / "choices_extra.csv", encoding="utf-8"))]

# Checks, as in R/01 section 5.
lists_used = {r["type"].split(" ", 1)[1] for r in survey if r["type"].startswith("select_one")}
names = [r["name"] for r in survey if r.get("name")]
assert lists_used <= {c[0] for c in choices}, "every select_one has its list in choices"
assert len(names) == len(set(names)), "question names are unique"
assert {i["name"] for i in items} <= set(names), "every item of the file is in the form"
assert names.index("aware_unaided") < names.index("aware_aided"), "unaided before aided"
lola_rows = [n for n in names if "LOLA" in str(next(r for r in survey if r.get("name") == n)["label"])]
assert lola_rows == ["aware_aided"], f"only aware_aided names LOLA, found {lola_rows}"

cols = ["type", "name", "label", "hint", "required", "appearance", "relevant"]
wb = Workbook()
ws = wb.active
ws.title = "survey"
ws.append(cols)
for r in survey:
    ws.append([r.get(c, "") for c in cols])
ws = wb.create_sheet("choices")
ws.append(["list_name", "name", "label"])
for c in choices:
    ws.append(list(c))
ws = wb.create_sheet("settings")
ws.append(["form_title", "form_id", "version", "style", "default_language"])
ws.append(["Renting equipment in Vienna: how you search", "seo2_rental_search_v1",
           datetime.now().strftime("%Y%m%d%H%M"), "pages", "English (en)"])
out = HERE / "seo2_rental_search.xlsx"
wb.save(out)
print(f"form written: {out} ({len(items)} items, {len(names)} rows with a name, {len(choices)} choices)")
