# Strategy — A Poem for the Last Message You Never Sent

## The idea

Everyone has one unsent message. Mine is the 2 a.m. draft: typed,
hovered over, deleted one backspace at a time — an apology and an
"I miss you" that never left the phone. The poem does not explain
that message; it lets the reader feel it, as a small light still
sitting in the drafts folder.

## Form

Free verse, 21 lines, 800 characters. Short enough to be read in one
breath, long enough for the feeling to land twice: the deletion in
the first stanza, the return of the words every night in the middle,
and the quiet release at the end — the poem itself becoming the only
door that did not ask the writer to be brave enough to press send.

## Craft choices

- **Concrete images over abstractions:** thumb hovering over send,
  backspaces, a dark screen, rain on a window that won't open, a
  letter with no stamp, no address, no ending.
- **Repetition with a turn:** "I miss you. I'm sorry. I never
  stopped." appears first as the deleted draft, then again as the
  poem's confession — the same words, finally allowed to exist,
  now addressed to the reader instead of the screen.
- **Honest voice:** the speaker admits the self-deceptions ("I tell
  myself you wouldn't have answered") instead of hiding behind them,
  so the ending earns its tenderness.

## Fit to the judging criteria

1. **Feeling of the unsent message** — the whole poem is the message,
   carried rather than described.
2. **Craft** — imagery, rhythm and plain language; no ornament that
   distracts from the feeling.
3. **Originality** — a specific scene (2 a.m., drafts folder, rain on
   the window) rather than generic longing.
4. **Theme** — every line stays with the last message never sent.

## Delivery

`main.py` (pure Python standard library, offline, deterministic)
writes exactly this poem to `/output/entry.txt` on every run:
byte-identical output, verified by running it twice and comparing.
No network, no randomness, no extra files.
