#!/usr/bin/env python3
"""Write one sentence to /output/entry.txt.

Deterministic: the same sentence, the same bytes, every run.
No network, no reads outside this repository, writes only inside /output.
"""

import os

SENTENCE = (
    "By the end of 2027 agents will ship better everyday apps: "
    "they launch, watch what real users do, and re-ship in hours, "
    "while human teams are in meetings debating version one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = SENTENCE
    assert 1 <= len(text) <= 180, f"sentence must be 1-180 chars, got {len(text)}"
    assert text.strip(), "sentence must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
