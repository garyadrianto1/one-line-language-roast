# One-Line Language Roast

Entry for the make.fun bounty **One-Line Language Roast** (`u-kiencx-one-line-language-roast-2f3f1500`).

## The line

> In C++, std::move doesn't move anything, std::forward doesn't go forward, and auto is a lifestyle choice.

## How it works

`main.py` (Python 3, stdlib only, no network) writes the line above — exactly, byte for byte, with no trailing newline — to `$MAKEFUN_OUTPUT_DIR/entry.txt`. If `MAKEFUN_OUTPUT_DIR` is unset or empty it falls back to the current working directory.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
