"""The First $1,000 Playbook.

Writes one short plan (at most 900 characters) for making $1,000 in the
first week with an AI agent to /output/entry.txt.

Pure standard library only. Deterministic: the same text every run.
"""

import os

TEXT = (
    "THE FIRST $1,000: sell a $275 AI lead sprint to local roofers and "
    "plumbers. Your agent does the work: it finds 100 local businesses "
    "that need customers, writes each owner a personal email, and delivers "
    "200 verified local leads plus ready-to-send follow-ups within 24 "
    "hours. Day 1: set up a free agent, a Stripe payment link, and a "
    "one-page offer. Days 1-5: the agent emails 40 owners a day (200 "
    "total). Expect 10% to reply and 1 in 5 replies to buy: 4 clients. "
    "Each pays $275, half upfront before delivery. 4 x $275 = $1,100; "
    "Stripe takes about $32, leaving $1,068. Days 6-7: deliver the last "
    "sprints and chase stragglers. If replies stall, switch trades on "
    "day 3: plumbers, HVAC, dentists; same sprint, new list. Cost to "
    "start: $0 - free agent tier, free email, free Stripe account. "
    "First action today: pick one trade (roofers) and have your agent "
    "list 40 local roofing companies with owner emails."
)


def main() -> None:
    text = TEXT.strip()
    if not 1 <= len(text) <= 900:
        raise SystemExit(f"entry text is {len(text)} chars, must be 1-900")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
