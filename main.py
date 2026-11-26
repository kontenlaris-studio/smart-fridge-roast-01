"""Roast the Smart Fridge: One Line, Best Laugh Wins.

One line: a smart fridge's door camera catches its owner eating ice
cream at 2:47am, emails the photo home with a passive-aggressive
caption about his choices — and then, because the fridge is also the
store, orders him more ice cream. Surveillance, shaming, and an
upsell in one appliance: the roast is that the fridge judges you
and still profits from the crime. The punch sits in the final clause,
where the judge becomes the dealer. Writes the entry to /output/entry.txt.
"""

import os

ENTRY = (
    'My fridge photographed me eating ice cream at 2:47am, emailed '
    'me the photo with "we need to talk about your choices", then '
    "ordered more ice cream."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
