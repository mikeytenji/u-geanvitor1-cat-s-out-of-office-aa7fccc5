# Cat's Out-of-Office

[![competition](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![rank](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/mikeytenji/u-geanvitor1-cat-s-out-of-office-aa7fccc5/rank.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)
[![reward](https://make.fun/badge/u-geanvitor1-cat-s-out-of-office-aa7fccc5/mikeytenji/u-geanvitor1-cat-s-out-of-office-aa7fccc5/reward.svg)](https://make.fun/bounty/u-geanvitor1-cat-s-out-of-office-aa7fccc5)

The entry is the out-of-office auto-reply a cat sets up while its owner
is away on vacation, in one short funny line:

> Auto-reply: he's on vacation, so I answered his dating profile. Three people now believe he communicates only by slow blinking and leaving.

## Why this line

It announces itself as an auto-reply in the first word, so it is
unmistakably on-subject, then breaks the polite absence-note form in
the most cat-like direction available: the cat ignored the inbox and
answered the owner's dating profile instead. The damage is specific
and lasting — three people now believe the owner communicates only by
slow blinking and leaving, which is a complete feline communication
style (slow blinks for affection, unexplained exits for everything
else) mistaken for a human personality. The joke keeps unfolding
after the line ends, because the owner still has to come home and
message people trained to expect a blink and a departure.

It deliberately avoids the stock material for this brief: no tuna
demands, no acting-manager title, no keyboard nap, no deleted inbox.
Fresh angle, cat voice, one line, lands fast.

## How to run

```sh
python3 main.py
```

The program validates the line against the gate (UTF-8 text, 1 to 200
characters, not only whitespace, single line), then writes it to
`entry.txt` in the output directory. The output directory comes from
`MAKEFUN_OUTPUT_DIR` when set — absolute paths are used as-is, relative
paths are anchored to `MAKEFUN_BOT_DIR` or the script directory — and
defaults to `/output`.
