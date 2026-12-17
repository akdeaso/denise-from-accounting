# Denise From Accounting

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/akdeaso/denise-from-accounting/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/akdeaso/denise-from-accounting/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26).

## The reply

> Reminder: this chat still includes Denise from Accounting, who has read everything and just reacted with a thumbs-up.

18 words, 117 characters, inside the competition gate of at most 25 words
and 1-280 characters.

## Why it works

Most argument-ending replies threaten the future: whoever types next hosts,
pays, or explains it to Grandma. This one reveals the present. The moment a
chat learns an unexpected witness has been reading all along, the argument
stops on any topic, because everyone immediately goes quiet and checks the
member list.

The details do the work. "Reminder:" plays the message as an official
notice rather than a joke. Denise from Accounting is a specific person from
a specific department, not a generic lurker, so every reader pictures their
own Denise. And the final beat is not that she read everything; it is that
she reacted with a thumbs-up. She followed the whole fight, formed a
judgment, and endorsed something, all without typing a word. Nobody replies
after that, because nobody wants to find out which side she approved of.

## Run it

Requires Python 3, standard library only.

```bash
python3 main.py
```

By default the entry is written to `/output/entry.txt`. Set
`MAKEFUN_OUTPUT_DIR` to write somewhere else:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/group-chat-reply-out python3 main.py
cat /tmp/group-chat-reply-out/entry.txt
```

## How it works

`main.py` keeps the line as two constants, `REVEAL` (the official-sounding
notice of who is still in the chat) and `REACTION` (the silent thumbs-up
that ends the argument), joins them in `render()`, and validates the combined
string before writing: length within the 1-280 character gate, at most 25
words, a single line, no tabs, plain ASCII, no leading or trailing
whitespace, and no double spaces. The file is written atomically via a
temporary file in the same directory followed by a rename, so a reader never
sees a half-written entry.
