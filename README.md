# One Egg, One Seriously Upgraded Breakfast

[![make.fun · u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![rank](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/rengorengoku-a11y/makefun-one-egg-breakfast/rank.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)
[![reward](https://make.fun/badge/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e/rengorengoku-a11y/makefun-one-egg-breakfast/reward.svg)](https://make.fun/bounty/u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-egg-one-seriously-upgraded-breakfast-1583d21e)

A single plain-text line describing how one smart addition — feta crisped
in a dry pan — upgrades one plain egg into the best quick breakfast. The
line names the technique, gives an exact quantity (30g), pan heat (medium,
dry pan), timing (cover 90 seconds), checkpoints (sizzle, whites set, edges
lace gold, yolk jammy), and the finished plate (lifted out crisp-side up).

## Requirement map

| Requirement | Where it is satisfied |
| --- | --- |
| Program writes one text to `/output/entry.txt` | `main.py` writes `ENTRY` to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`) |
| UTF-8, 1–199 characters, not only white space | Written with `encoding="utf-8"`; the line is 178 characters |
| Single plain-text line, under 180 characters | One line, 178 characters, no newline padding |
| One plain egg + ONE smart addition or trick | One egg, one addition only: 30g feta, no other toppings |
| Technique, quantities, timing, checkpoint, finished plate | Dry-pan feta crisp, 30g, medium heat, 90 seconds covered, sizzle/set/lace checkpoints, crisp-side-up finish |
| Plain text only, no URLs/hashtags, G-rated | No URLs, no hashtags, family-friendly wording |
| Stdlib only | `main.py` uses only `os` and `pathlib` |

## Run

```sh
python3 main.py
cat /output/entry.txt
```

To write somewhere else (for local testing):

```sh
MAKEFUN_OUTPUT_DIR=/tmp/egg-out python3 main.py
cat /tmp/egg-out/entry.txt
```
