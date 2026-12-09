"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) to /output/entry.txt:
how someone makes $1,000 in the first week with an AI agent.

Stdlib only. Deterministic: the same text on every run. No network,
no reads outside this repository.
"""

import os

MAX_PLAN_CHARS = 900

PLAN = (
    "Day 1: pick one trade in your city \u2014 hair salons. Your agent lists "
    "60 salons with no online booking, then writes each owner a short email "
    "offering a one-page site with AI booking that takes appointments while "
    "they work. Price: $250, half upfront by bank transfer, half on "
    "delivery. Days 2-3: the agent sends the 60 emails and follows up; "
    "expect about 10 replies, 6 calls and 4-5 signed orders. Deposits land "
    "days 2-3 ($500); balances land as each page goes live, days 4-7 "
    "($500). Days 4-7: for each client the agent builds the page \u2014 "
    "photos, services, prices, booking form \u2014 in about 2 hours, you "
    "check it, then send the link and invoice the balance. Math: 4 clients "
    "x $250 = $1,000. One deal in five falls through, so aim for 5 "
    "signatures. Startup cost: $0 \u2014 free agent tier, free hosting, "
    "your own email. First step today: tell your agent the trade and city "
    "and ask for the list of 60."
)


def main() -> None:
    assert 1 <= len(PLAN) <= MAX_PLAN_CHARS, f"plan is {len(PLAN)} chars"
    assert PLAN.strip() == PLAN
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
