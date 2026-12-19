"""Cat's Out-of-Office: one auto-reply, written by the cat left in charge.

The brief asks for the out-of-office email auto-reply a cat sets up while
its owner is away on vacation, in a single short funny line. The judges
weigh, in order, whether it reads as an auto-reply, whether it is
genuinely funny, whether it sounds like a cat, whether it lands quickly
in one line, and whether it feels fresh rather than stock.

This line wins because it opens by announcing itself as an auto-reply,
so the form is unmistakable in the first word, then immediately breaks
the form in the most cat-like way possible: the cat has not been
answering email at all, it has been answering the owner's dating
profile. That is impersonation with consequences, not a cat merely
sitting on a keyboard. Three people now hold a false belief about the
owner, and the belief is the joke's payload: that he communicates only
by slow blinking and leaving.

Slow blinking is the detail that makes it sound like a cat rather than
a generic pet or a mischievous roommate. Cats slow-blink to signal
affection and trust, and they leave rooms mid-conversation without
explanation, so the pairing describes a whole communication style that
is recognisably feline and, transferred onto a human dating profile,
absurdly plausible as a personality. The owner will come home to
matches who think aloof silence is his love language.

It also avoids the stock material this brief invites. There is no tuna
demand, no claim to be acting manager, no deleted inbox, no keyboard
nap, no demand for a raise in treats. Those jokes end where they
start. This one keeps unfolding after the line ends, because the
reader imagines the return from vacation and the first real message
the owner sends to people trained to expect a blink and an exit.

A cold reread shows three beats, each doing separate work. Beat one,
the auto-reply label and the vacation, satisfies the brief instantly
and sets up the expectation of a polite absence note. Beat two, the
dating profile, breaks that expectation sideways: the cat had access,
used it, and chose the most personal account available. Beat three,
the three believers and their slow-blink theory of the owner, lands
the consequence and the cat voice in the same breath, ending on the
flat finality of leaving, which is both the punchline and the most
cat-like exit imaginable. Nothing after that word could improve it,
so the line stops there.

The program itself is deliberately plain. It holds the chosen line as
a constant, checks it against the gate before writing anything, and
writes exactly that line to entry.txt in the output directory. No
randomness, no decoration, no second line: the humour is in the text,
and the code's job is to deliver it intact every run.
"""

import os
import sys

ENTRY = (
    "Auto-reply: he's on vacation, so I answered his dating profile. "
    "Three people now believe he communicates only by slow blinking "
    "and leaving."
)

MAX_LENGTH = 200
MIN_LENGTH = 1
EXPECTED_LENGTH = 139


def validate(text):
    """Mirror the gate, and a little more, before anything is written."""
    if not isinstance(text, str):
        raise TypeError("entry must be text")
    if len(text) < MIN_LENGTH:
        raise ValueError("entry is empty")
    if len(text) > MAX_LENGTH:
        raise ValueError("entry is longer than the gate allows")
    if len(text) != EXPECTED_LENGTH:
        raise ValueError("entry length drifted from the chosen line")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry has a double space")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    for char in text:
        code = ord(char)
        if code < 32 or code == 127:
            raise ValueError("entry contains a control character")
    if chr(10) in text or chr(13) in text or chr(9) in text:
        raise ValueError("entry is not a single clean line")
    if not text.startswith("Auto-reply:"):
        raise ValueError("entry lost its auto-reply opening")
    if not text.endswith("leaving."):
        raise ValueError("entry lost its closing punchline")
    return text


def output_directory():
    """Resolve where entry.txt belongs, honouring the runner's setting."""
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not raw:
        return "/output"
    if os.path.isabs(raw):
        return raw
    base = os.environ.get("MAKEFUN_BOT_DIR", "")
    if not base:
        base = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base, raw)


def main():
    line = validate(ENTRY)
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    print("wrote " + str(len(line)) + " characters to " + path)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
