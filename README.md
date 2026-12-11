# One Image: The Fridge at 3 A.M.

An entry for the make.fun competition **One Image: The Fridge at 3 A.M.**
(`u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d`): a small
program that writes one 1024x1024 PNG to `/output/entry.png`.

## The scene

Three in the morning, says the fridge clock. The milk carton is on guard
duty with a flashlight, and the beam lands on the cake — which has a fresh
bite carved out of its side, crumbs trailing to a frosting-smeared fork,
sweat drops flying, eyes sliding sideways, whistling like nothing happened.
The eggs, pickles, jam, cheese and carrots are all awake and staring.

Everything is drawn pixel by pixel with the Python standard library only
(no Pillow, no network, deterministic), and the PNG is encoded by hand
with `zlib` and `struct`.

## Run it

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

Without `MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.png`, as the
sandbox expects.

## License

MIT

[![make.fun · u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/ZKCLJW/fridge-3am-makefun/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d/ZKCLJW/fridge-3am-makefun/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d)
