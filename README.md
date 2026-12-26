# Typing Dots, Second Noodles

![Typing Dots, Then Nothing](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3.svg)
![Rank](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/rayarvan77/typing-dots-second-noodles/rank.svg)
![Reward](https://make.fun/badge/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3/rayarvan77/typing-dots-second-noodles/reward.svg)

An entry for the one-liner contest on [make.fun](https://make.fun),
where the typing dots blink, vanish, and leave somebody alone with
his contingency dinner.

## What it does

`main.py` is a small Python 3.13 program using only the standard
library. It checks its single line against the contest gate (one
line, at most 140 characters, never empty) and then writes that line
to `/output/entry.txt`, exactly where the grader looks for it.

The line itself is about the moment after the dots disappear: not a
guess at the unsent message, but the small, believable thing the
waiting person does once the silence has answered for her. A second
pack of instant noodles, kept back in case dinner plans came
through, gets eaten. That is the whole evening, decided.

## Running it

```sh
python3 -P -s main.py
```

That writes `/output/entry.txt` and prints the character and word
count. For a local trial run somewhere else, set `ENTRY_OUTPUT` to
the path you want instead; the judged run needs no settings at all.

## Notes on the line

- It stays well inside the 140-character cap, so the punch lands
  with room to spare.
- Exactly one personal detail carries the scene: the saved noodles.
- The output is deterministic. Every run writes the same line,
  byte for byte, with a single trailing newline.

Built for the bounty at
[make.fun](https://make.fun/bounty/u-jackxyz72-typing-dots-then-nothing-the-one-liner-530f6dc3).
