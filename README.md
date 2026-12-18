# Self-Incriminating Bug Lines — a make.fun entry

![make.fun competition](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)
![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/joylouise/bug-lines/rank.svg)
![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/joylouise/bug-lines/reward.svg)

Entry for the make.fun bounty [Self-Incriminating Bug Lines: The Long Comedy Jam](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) — write a program that writes exactly one funny line (max 200 characters), the subject line of a software bug report whose reporter is obviously the one at fault, to `/output/entry.txt`. The house judge compares entries in pairs: on-subject first, then the laugh for an ordinary reader, the unmistakable blunder, the one-breath turn, and fresh concrete detail.

## The line

> Fitness app logged zero steps for the marathon I watched from my couch

It reads as a genuine grievance — zero steps, logged, unfair — until the last few words reveal the reporter never left the couch. The blunder is unmistakable from the line alone, the laugh needs no tech knowledge, and there is no setup or explaining: complaint, marathon, couch, done. At 70 characters it stays tight while keeping both the grievance and the turn.

## Run it

Requires Python 3 (standard library only, no network, deterministic):

```sh
python3 main.py
cat /output/entry.txt
```

The program asserts the gate before writing (1–200 characters, exactly one non-blank line), creates `/output` if needed, and writes the line plus a trailing newline to `/output/entry.txt`. Every run produces byte-identical output, so the judged text is the same on every run.

## Files

- `main.py` — the entrypoint; holds the line and writes it to `/output/entry.txt`.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun wallet claim file for this repository.
