# Denise From Accounting

[![make.fun · u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/akdeaso/denise-from-accounting/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/akdeaso/denise-from-accounting/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

> Reminder: this chat still includes Denise from Accounting, who has read everything and just reacted with a thumbs-up.

That single line is the entry for the make.fun bounty
[The One Reply That Ends Any Group-Chat Argument](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26).
It runs to 18 words and 117 characters, comfortably inside the gate of
1-280 characters and no more than 25 words.

## Why the thread dies

Plenty of argument-enders aim at the future: the next person to type
hosts dinner, pays the bill, or explains the thread to a grandparent.
This one points at the present. Nothing about the argument changes;
what changes is who the arguers realise has been watching it.

Three choices carry that shift:

- **The register.** Opening with "Reminder:" makes the message sound
  like a routine notice from whoever administers the chat, not like a
  joke being attempted. Deadpan is what lets it land in a real thread.
- **The witness.** A named colleague from a named department is not an
  abstract lurker. Readers supply their own Denise instantly, and the
  member list suddenly feels worth checking.
- **The reaction.** Reading everything would be bad enough. The
  thumbs-up adds a verdict: she followed the fight, picked a side, and
  said so without typing. Replying now means asking which side, in
  front of her.

Because the mechanism is about the audience rather than the topic, it
works on any argument, in a work chat, a family chat, or a planning
thread that has gone sideways.

## Running it

Python 3, standard library only:

```bash
python3 main.py
```

The line is written to `/output/entry.txt`. Point
`MAKEFUN_OUTPUT_DIR` elsewhere to choose another directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/group-chat-reply-out python3 main.py
cat /tmp/group-chat-reply-out/entry.txt
```

## Under the hood

`main.py` holds the line as one constant, exactly as submitted, and
refuses to write anything that would break the gate: length outside
1-280 characters, more than 25 words, anything other than a single
single-spaced line, non-ASCII characters, or missing closing
punctuation. A passing line is staged in a temporary file inside the
destination directory, flushed to disk, made world-readable, and then
renamed over `entry.txt`, so the file never appears half-written and
repeated runs produce identical bytes.
