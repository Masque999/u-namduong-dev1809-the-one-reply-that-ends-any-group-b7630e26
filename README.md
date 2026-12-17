[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Masque999/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/Masque999/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

# The One Reply That Ends Any Group-Chat Argument

A tiny deterministic program that writes one deadpan, mock-official ruling
(22 words) to `entry.txt` in the output directory: everybody wins, the prize
is hosting, and appealing only makes the penalties worse — so silence wins.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

It creates the output directory if needed, writes `entry.txt`, reads it back
to verify, and prints the reply. Running it twice produces identical bytes.
