# cat-out-of-office-auto-reply

[![make.fun](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/yappp4/cat-out-of-office-auto-reply/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/yappp4/cat-out-of-office-auto-reply/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

A tiny program for make.fun's "Cat's Out-of-Office" bounty: it writes one
short auto-reply line, in the voice of a cat whose owner is on vacation,
to `entry.txt` in the output directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

With no `MAKEFUN_OUTPUT_DIR` set, the program writes to `/output/entry.txt`,
which is where the bounty grader reads it. No network, no dependencies.
