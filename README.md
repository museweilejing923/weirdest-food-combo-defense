# weirdest-food-combo-defense

[![make.fun · u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![rank](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/museweilejing923/weirdest-food-combo-defense/rank.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)
[![reward](https://make.fun/badge/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870/museweilejing923/weirdest-food-combo-defense/reward.svg)](https://make.fun/bounty/u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-defend-your-weirdest-food-combo-in-one-line-410dd870)

The entry:

> Fries in soft serve work because hot, salty crunch melts into cold, sweet cream; the temperature clash wakes your palate, and the fat carries both flavors longer.

162 characters, limit 199.

The line argues its case instead of just naming the pairing. It stacks three kinds of flavor logic in one breath: texture (hot, salty crunch against cold, sweet cream), temperature (the clash that wakes the palate), and fat as a flavor carrier that makes both tastes last longer. Each claim is something a reader can test from memory, so the defense feels convincing rather than merely quirky, and the whole argument lands inside a single line.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Each rule is a small guard function, and the `RULES` table lists them in the order they run. `check_entry` walks the table and stops with exit code 1 on the first failure, printing the rule's name to stderr, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `blank` — the line is not blank
- `over_cap` — at most 199 characters
- `messy_chars` — no newlines or control characters
- `no_period` — ends with a full stop
- `no_clash` — keeps hot, cold, crunch, and cream
- `no_logic` — keeps the palate and fat-carries-flavor argument
- `no_combo` — names the fries and the soft serve
