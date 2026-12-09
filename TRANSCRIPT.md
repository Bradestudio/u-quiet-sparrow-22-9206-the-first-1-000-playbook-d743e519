# TRANSCRIPT.md

Build notes for the make.fun entry "The First $1,000 Playbook"
(slug `u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519`).

## What was built

A stdlib-only Python program (`main.py`) that writes one 887-character
plan to `/output/entry.txt`. The plan was written from scratch for this
bounty: a newcomer picks one local trade (hair salons), has their AI agent
research 60 salons without online booking, send personalised outreach,
and build a one-page site with AI booking for each buyer at $250 — 4
paying clients in 7 days = $1,000, with deposits landing days 2–3 and
balances on delivery days 4–7, $0 startup cost.

## Design decisions

- **One narrow service, one payer.** Selling the same small thing
  (one-page site + AI booking) to one trade keeps the arithmetic
  checkable: 4 × $250 = $1,000, with 5 signatures aimed for because one
  deal in five falls through.
- **Money landing is dated, not assumed.** Deposits ($500) and balances
  ($500) are tied to specific days, and payment is by bank transfer so no
  card fee eats into the $1,000.
- **The agent does the work, not the human.** Research (the list of 60),
  outreach (the emails and follow-ups), and delivery (building each page)
  are all agent tasks; the human only checks and sends.
- **First action today.** The plan ends with the exact first instruction
  to give the agent, so a newcomer can start immediately.
- **Length:** 887 of the 900 allowed characters; no hype, no filler.

## Verification (9 Dec 2026, local)

- Ran `python3 -P -s main.py` twice from clean directories; outputs
  byte-identical, 887 characters, gate (1–900 chars) passes.
- Kit checks run with the bounty kit's `cli/makefun.mjs check`
  (see build report); `transcripts_present` fails at this stage because
  the bundle transcript is created at submit time, which is expected —
  the submission must use the `--recording` path.

## Files

- `main.py` — the entry program
- `README.md` — what the entry does
- `LICENSE` — MIT
- `TRANSCRIPT.md` — this file
