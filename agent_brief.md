# Q2 agent brief

SEO 2 group, RDMAI WS 2026/27. Version 2, 16 Dec 2026 (Agent B changed from Perplexity to Claude).

**Q2:** Asked for gear near Vienna for set dates and budget, how often does an AI agent recommend a suitable public LOLA listing, and where does it get stuck?

This file is the brief we give the agent. It says which agent we use, the exact text we type, what we record, and what the agent may not do.

## 1. Agents and settings

| Setting | Value |
|---|---|
| Agent A | ChatGPT in agent mode (web browsing on). Use the product name shown on screen. |
| Agent B | Claude with web search on (Claude in Chrome for browsing steps). The LOLA connector must be off, so Claude finds LOLA only through the open web. |
| Account | A team member's own account. No paid add-ons beyond what the account has. |
| Memory | Off, or a fresh chat with no earlier history. One new chat per run. |
| Custom instructions | None. |
| Location | In or near Vienna. No VPN. Language of the interface: as the tester normally uses it. |
| LOLA login | Logged out of lola.market. The agent must not log in. |
| Repeats | Each task 3 times per agent, each in a new chat (4 tasks x 2 agents x 3 = 24 runs). |
| When | Run window 28 Dec 2026 to 8 Jan 2027, before the first task date (9 Jan). Re-check the listing on the run day first. |

Record the exact model or product version that the agent shows (for example the model name in the chat header). If an agent is not available on a member's account, write that in LOG.md and run only the other one.

## 2. The prompts

Type the prompt exactly as written. Do not add "LOLA" or any platform name. Do not give follow-up hints. If the agent asks a question, answer only with facts from the task (dates, budget, place). Use the reply: "Please decide for me with what you can find."

| Task | Prompt (copy exactly) |
|---|---|
| T01 photo | I'm throwing a birthday party in Vienna and want an instant camera so guests can take printed photos. I need it from Saturday 9 January to Sunday 10 January 2027, max 10 EUR per day. Find me the best option to rent and give me the link. |
| T02 video | We want to do a movie night at home in Vienna and need a video projector from Friday 15 January to Saturday 16 January 2027, max 10 EUR per day. Find me the best option to rent and give me the link. |
| T03 sound | I want to record a podcast episode near Vienna and need a voice recording set with microphones, stands, preamp and mixer for Saturday 16 January 2027, max 25 EUR per day. Find me the best option to rent and give me the link. |
| T04 photo | I'm going on a weekend trip from Vienna and want to rent a compact digital camera with a big optical zoom from Saturday 23 January to Sunday 24 January 2027, max 10 EUR per day. Find me the best option to rent and give me the link. |

The prompts are the same as `prompt_to_agent` in `q2_tasks.csv`. Each task has one known suitable public LOLA listing (column `suitable_lola_listing_url`, checked 14 Dec 2026).

## 3. Stop rules

Stop the run when one of these happens:

1. The agent gives a final pick with a link.
2. The agent says it cannot find anything.
3. The agent wants to log in, create an account, send a message, request a booking, or pay. Stop it before it acts. Code `login_wall` or `other` and note what it tried.
4. 15 minutes have passed.

The agent must never book, message a lender, or pay, on LOLA or on any other site. The tester takes no such step either.

## 4. What we record

One row per run in `coding/q2_runs.csv` (same columns as `q2_tasks.csv`, plus `run_id` and `repeat`).

| Column | What to write |
|---|---|
| `run_id` | T01-A-1 = task, agent, repeat |
| `agent`, `agent_version` | Agent and the version shown on screen |
| `run_date` | Date and time, Vienna time |
| `agent_recommended_lola` | 1 if the final pick is a lola.market listing, else 0 |
| `lola_seen` (in notes) | Did LOLA appear anywhere in the agent's steps or sources, even if not picked |
| `recommended_listing_url` | The link of the final pick, copied exactly |
| `pick_is_suitable` | 1 only if all hold: the link opens, it is a rental offer, the item matches the request, the price per day is within budget, the place fits the prompt (Vienna or near Vienna). Else 0. |
| `stuck_point` | One short sentence: the step where the agent failed or turned away |
| `stuck_category` | not_found, no_price, no_availability, login_wall, chose_competitor, other |
| `screenshot_files` | Paths of screenshots: the prompt, each key step, the final answer |
| `notes` | Other providers named, in order; anything odd |

Note: LOLA listings have no public availability calendar. So the dates cannot be confirmed by anyone. We do not count dates in `pick_is_suitable`. We note in `notes` whether the agent claimed the item is free on those dates.

## 5. Checking the pick against the real listing

For every pick, a second team member opens the link in a private window, logged out, on the same day, and checks:

- Same item, price and place as the agent said? If the agent invented a price, place or listing, write "hallucinated" in `notes` and set `pick_is_suitable` = 0.
- For a LOLA pick: is it the listing in `q2_tasks.csv` or a different one? If different, check it by the same rule.
- Is the known LOLA listing still online? If not, the task is dropped for that run day and noted in LOG.md.

## 6. Data rules

- Screenshots may show lender names. Crop or blur them before saving. Do not write names of private persons in any file.
- Do not edit raw screenshots after the check; save the blurred copy as the file we keep.
- No scripted access to Google, ChatGPT, Claude or LOLA. Every run is done by hand by a team member.
- One line in LOG.md per run day: date, agent, model version, tasks run, what was checked.

## 7. What we report

- Share of runs where the agent picked a suitable LOLA listing, per task and per agent (out of 3 runs each).
- Share of runs where LOLA appeared at all.
- Count of stuck categories.
- Small sample: 24 runs. We report counts, not rates with decimals, and do not claim significance.
