# seo2-lola

SEO 2 group, RDMAI (WU Vienna, WS 2026/27). Client: [LOLA](https://lola.market), peer-to-peer gear rental in Vienna (lighting, sound, video, photo).

## Research questions

- **Q1 (lead):** For 60 unbranded rental searches, how often do Google, AI Overviews, ChatGPT and Perplexity show LOLA, compared with other providers? Three runs over four weeks.
- **Q2:** Asked for gear near Vienna for set dates and budget, how often does an AI agent recommend a suitable public LOLA listing, and where does it get stuck?

## Where things are

| File | What it is |
|---|---|
| `PROJECT.md` / `CLAUDE.md` | Context file for the AI agent: questions, rules, what it may touch |
| `codebook.csv` | Variables and what counts as a mention |
| `queries.csv` | The Q1 panel: 60 queries (review in `queries_review.csv`, first draft in `queries_v0_draft.csv`) |
| `q2_tasks.csv` | Q2 agent tasks built on real public LOLA listings (searches in `q2_listing_check.csv`, old template in `q2_tasks_v0_template.csv`) |
| `agent_brief.md` | Q2 brief given to the AI agent: agents, settings, exact prompts, stop rules, what we record |
| `coding/q2_runs.csv` | Empty Q2 results sheet, one row per agent run |
| `analysis/` | Pilot run 0 (`pilot_run0.csv`, **simulated** data) and the script that made it |
| `survey/` | Optional renter survey items in rdmai_survey format |
| `SEO2_intermediate_16Dec.pptx` | Intermediate presentation, 16 Dec 2026 |
| `LOG.md` | One line per run: date, who/agent, what was done, which check passed |

Note: `analysis/pilot_run0.csv` is a simulated pilot. No real searches were run yet.
