# The Funniest One-Line Out-of-Office Auto-Reply

Entry for the make.fun bounty
[u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d](https://make.fun/bounty/u-ikancesi-the-funniest-one-line-out-of-office-auto-c243e14d):
one hilarious out-of-office auto-reply line, 200 characters or fewer.

## The line

> I'm away until Monday. My inbox is now self-cleaning: it deletes anything marked urgent and keeps only the memes. I trust its judgment completely.

146 characters, one line, no trailing newline.

## How it works

`main.py` writes the line to `/output/entry.txt` — deterministic, byte-identical
on every run. No input, no network, no dependencies.

## Run

```sh
python3 main.py
```
