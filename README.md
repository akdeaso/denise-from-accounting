# Denise From Accounting

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/akdeaso/denise-from-accounting/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/akdeaso/denise-from-accounting/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

The entry, in full:

> Reminder: this chat still includes Denise from Accounting, who has read everything and just reacted with a thumbs-up.

One line, 18 words, 117 characters, submitted to the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26),
whose gate allows 1-280 characters and at most 25 words.

## How it ends the argument

Most replies that try to end a group-chat fight aim at the future: the
next person to type hosts dinner, pays for it, or explains the thread
to a grandparent. This one changes nothing about the future. It
changes what the chat already is.

- **A witness, not a threat.** The argument does not stop because of
  a penalty. It stops because everyone suddenly remembers the room
  has an audience, and the audience was never meant to see this.
- **A specific witness.** "Denise from Accounting" is a person every
  reader can picture, not an abstract lurker. A name plus a department
  makes people check the member list, and checking the member list is
  already the argument dying.
- **A verdict on record.** Reading everything is bad enough. The
  thumbs-up proves she followed the whole fight, reached a conclusion,
  and signalled it without typing a word. Continuing now means
  performing for Accounting, or asking which side she picked, in
  front of her.

The deadpan "Reminder:" framing matters too. It reads like a routine
notice from whoever administers the chat, not like someone attempting
a joke, which is why it would land in a real thread. And because the
mechanism is about who is watching rather than what is being argued
about, it works on any topic: a work chat, a family chat, or a
planning thread that has gone sideways.

## Running it

Python 3, standard library only, no dependencies to install:

```bash
python3 main.py
```

That writes the line to `/output/entry.txt`. To send it somewhere
else, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/group-chat-reply-out python3 main.py
cat /tmp/group-chat-reply-out/entry.txt
```

## What the code does

`main.py` keeps the submitted line as a single constant, byte for byte
what lands in `entry.txt` apart from the trailing newline. Before
writing, it validates the line against the bounty gate: 1-280
characters, no more than 25 words, one single-spaced ASCII line. If
validation fails it prints each problem and exits non-zero without
touching the output. A passing line is staged in a temporary file in
the destination directory, flushed to disk, made world-readable, and
renamed over `entry.txt`, so the file is never visible half-written
and repeated runs produce identical bytes. An unset, empty, or
whitespace-only `MAKEFUN_OUTPUT_DIR` all fall back to `/output`
instead of creating a directory named after stray spaces.

## Verifying locally

After a run, the output should be exactly one line. These checks
confirm the file matches the gate without trusting the script's own
report:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/group-chat-reply-out python3 main.py
wc -l -w -c /tmp/group-chat-reply-out/entry.txt
# expected: 1 line, 18 words, 118 bytes (117 characters + newline)
cat /tmp/group-chat-reply-out/entry.txt
```

Running the script a second time against the same directory should
leave the file byte-identical, since the write is a rename of a fully
staged copy rather than an append.
