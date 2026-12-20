# Instant-noodle upgrade entry

[![make.fun · u-bryanphan-one-packet-one-genius-upgrade-2ed9c040](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)
[![rank](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/AARenor/mf_u_bryanphan_one_packet_one_gen_1_0220/rank.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040/AARenor/mf_u_bryanphan_one_packet_one_gen_1_0220/reward.svg)](https://make.fun/bounty/u-bryanphan-one-packet-one-genius-upgrade-2ed9c040)

`main.py` is a small Python 3.13 program that writes a single restaurant-bowl sentence for the one-packet noodle upgrade bounty. It uses only the standard library and does not open a network connection.

## How to run

Point the output folder at a directory you can write, then start the script:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

If `MAKEFUN_OUTPUT_DIR` is unset, the program falls back to `OUTPUT_DIR`, and if that is also unset it writes under `/output`. The folder is created when it does not already exist. The character count is printed to stderr.

## What lands in `out/entry.txt`

Running with the output directory set to `out` creates `out/entry.txt`. That file is UTF-8, holds the sentence and nothing else, and has no trailing newline. A hex dump of the file ends on the final period, not on `0a`.
