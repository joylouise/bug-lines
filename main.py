"""Self-Incriminating Bug Lines (make.fun entry).

Writes exactly one bug-report subject line (70 of max 200 characters)
to /output/entry.txt. Deterministic, standard library only, no network.
The couch, regrettably, logged no steps either.
"""
import os

LINE = "Fitness app logged zero steps for the marathon I watched from my couch"


def main():
    assert 1 <= len(LINE) <= 200, "gate: 1-200 characters"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
