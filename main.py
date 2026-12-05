"""A Poem for the Last Message You Never Sent.

Conceit: the poem stays inside one small scene — a kitchen at 2:13 a.m.,
a phone's blue glow, a thumb hovering over a sentence that keeps being
typed and deleted. The unsent message is never quoted in full; what the
reader gets is the drafting, the deleting, and the cursor that keeps
blinking after the writer has given up. That restraint is the point:
a draft is where brave things go to be kept, not sent.
"""

import os
from pathlib import Path

POEM = """At 2:13 the kitchen hums with fridge-light,
and I am writing to you in the blue glow,
thumb hovering over a sentence I have built
and rebuilt like a chair no one will sit in.

I type: I'm sorry I went quiet when you needed sound.
Delete. Too late to be true, too true to be late.
I type: Are you awake? as if the hour were the problem,
as if three dots could carry four years of weather.

Your name still sits at the top of my chats,
pinned there by a version of me who believed
a draft was a kind of keeping —
that unsent, it could never be refused.

Once, your three dots rose on my screen, then sank —
you were drafting me too, in some other kitchen.
Two unsent people, lit by the same small moon
of a phone face-up on a counter, going dark.

So I leave it where all my brave things live:
in the white box, cursor blinking like a small heart
that hasn't learned yet how to stop.
I press nothing. The night keeps it for me.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(POEM, encoding="utf-8")
    print(f"wrote {out_path} ({len(POEM)} characters)")


if __name__ == "__main__":
    main()
