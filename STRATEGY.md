# Strategy — The Message I Never Sent

## Conceit and fit to the brief

The brief asks for the last message you never sent, so the poem refuses to
send it. It stays inside one small scene — a kitchen at 2:13 a.m., fridge-light,
a phone's blue glow — and never delivers the message in full. Two draft lines
surface and are deleted ("I'm sorry I went quiet when you needed sound" and
"Are you awake?"), but the real message is carried by the drafting itself:
typing, rebuilding, deleting, and leaving the cursor blinking. That restraint
is the theme. An unsent message is not an absence; it is a kept thing, and the
poem treats the draft box as the place where brave things go to be kept, not
sent — where, unsent, they can never be refused.

## Craft choices

The poem is five quatrains in loose free verse, with long, conversational
lines that slow down around the deletions. The short, flat "Delete." breaks
the rhythm the way a thumb actually breaks a sentence. Imagery stays domestic
and specific rather than grand: a sentence "built and rebuilt like a chair no
one will sit in," three dots asked to "carry four years of weather," and a
phone face-up on a counter as "the same small moon" over two separate
kitchens. That mirrored middle stanza matters — the other person's three
dots once rose and sank too, so the silence is mutual, not one-sided blame.

The closing stanza does not resolve anything, which is deliberate. The
speaker presses nothing; the cursor keeps "blinking like a small heart /
that hasn't learned yet how to stop," and the night, not the recipient,
keeps the message. Ending on keeping rather than sending or deleting
leaves the feeling intact instead of explaining it away.

## How the judging criteria were weighed

In pairwise judging, the first test I optimised for was feeling: does a
reader recognise their own 2 a.m. draft in this? Specificity serves that —
the pinned chat, the hovering thumb, the hour named to the minute. Craft
came second: controlled stanza shape, image consistency (light, glow, moon,
blinking cursor), and lines that earn their length. Originality followed:
the mutual-drafting turn and the chair and moon metaphors are this poem's
own, not stock heartbreak language. Theme fit was the frame throughout —
every image returns to the unsent message, never drifting into a general
love poem.

## Technical note

`main.py` is deliberately trivial and sealed: it holds the poem as a single
constant and writes only that text to `/output/entry.txt`, 926 characters,
inside the 1–1000 character gate. No network, no input, no extra files,
no dependencies beyond the standard library.
