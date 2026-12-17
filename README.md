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
