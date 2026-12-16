# The 2 AM Three-Ingredient Snack Recipe Contest

[![make.fun · u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/sunjiali/makefun-2am-snack/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799/sunjiali/makefun-2am-snack/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-three-ingredient-snack-31cff799)

A short recipe (600 characters or fewer) for a three-ingredient 2 AM midnight
snack that actually tastes amazing, using ingredients plausibly at home late
at night, with plain clear steps.

## How to run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-snack python3 main.py
cat /tmp/out-snack/entry.txt
```

`main.py` (Python 3, standard library only) assembles the recipe from
fragments, validates its length, and writes it plus a trailing newline to
`entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default `/output`), creating the
directory if needed.
