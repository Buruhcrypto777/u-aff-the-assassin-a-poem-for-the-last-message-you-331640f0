"""A poem about the last message never sent.

Writes one original poem -- the 2 a.m. draft, typed and deleted,
the apology and the "I miss you" that never left -- to
/output/entry.txt. The text is a fixed string: no randomness, no
time, no external input, so every run produces byte-identical
output.
"""

import os

POEM = (
    "I typed it at 2 a.m., thumb hovering over send --\n"
    "I'm sorry. I miss you. I never stopped.\n"
    "Then I deleted every word, one backspace at a time,\n"
    "as if erasing could undo the years between us.\n"
    "\n"
    "The screen went dark. The room went quiet.\n"
    "Somewhere, your name still sits in my drafts,\n"
    "a small light I never let reach you,\n"
    "a letter with no stamp, no address, no ending.\n"
    "\n"
    "I tell myself you wouldn't have answered.\n"
    "I tell myself the silence is kinder.\n"
    "But every night the unsent words return,\n"
    "patient as rain on a window I won't open.\n"
    "\n"
    "So here it is, finally, in ink instead of air:\n"
    "I miss you. I'm sorry. I never stopped.\n"
    "If you ever find this, know it was written\n"
    "a hundred times, and sent never -- only once,\n"
    "in a poem, because a poem was the only door\n"
    "that didn't ask me to be brave enough to press send.\n"
)


DEFAULT_OUTPUT_DIR = "/output"


def output_path(out_dir: str) -> str:
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    path = output_path(out_dir)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(POEM)


if __name__ == "__main__":
    main()
