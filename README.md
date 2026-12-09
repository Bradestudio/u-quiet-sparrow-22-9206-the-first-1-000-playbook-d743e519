# The First $1,000 Playbook

[![make.fun](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Bradestudio/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/Bradestudio/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the make.fun bounty
`u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519` ($2 prize pool).

## What it does

`main.py` writes one short plan (887 characters, at most 900 allowed) to
`/output/entry.txt`. The plan spells out how someone makes $1,000 in the
first week with an AI agent:

- **The work:** the agent finds 60 local hair salons with no online
  booking, writes each owner a personalised outreach email, then builds
  each buyer a one-page site with AI booking (photos, services, prices,
  booking form) in about 2 hours.
- **Who pays:** the salon owners — $250 each, half upfront by bank
  transfer, half on delivery.
- **Startup cost:** $0 — free agent tier, free hosting, your own email.
- **The money path:** deposits land days 2–3 ($500); balances land as
  each page goes live, days 4–7 ($500). 4 clients × $250 = $1,000, aiming
  for 5 signatures because one deal in five falls through.

## Run

```sh
python3 -P -s main.py
```

Stdlib only, deterministic (byte-identical output every run), no network
access, no reads outside this repository.

## License

MIT — see `LICENSE`.
