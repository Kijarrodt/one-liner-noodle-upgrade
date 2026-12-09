"""The upgrade is one move, not a shopping list: an egg, cracked into the hot just-drained noodles with the seasoning oil and a knob of butter, tossed until the residual heat turns it into a sauce.

The payoff is sensory and concrete — silky, golden, coating every strand — which is what makes a cheap packet read as restaurant-grade. It is practical because every home cook has an egg and butter, and it needs no extra pan, no extra time, and no ingredient a corner shop would not carry. The sentence commits to this one upgrade as the best, and spends its words on how it tastes and looks rather than on hedging.

Running this module produces exactly one line of text, always the same,
and leaves it in the harness output folder while also echoing it to the
terminal. Nothing here reads the clock, rolls dice, touches the network,
or asks anyone for anything, so a second run is byte-for-byte identical
to the first. The line itself never changes: it is assembled from fixed
word fragments, never from input, the clock, or the network.
"""

from pathlib import Path


class QuipBuilder:
    """Keeps the line as word-by-word pieces and stitches them up."""

    PIECES = (
        "Crack",
        "an",
        "egg",
        "into",
        "the",
        "just-drained",
        "noodles",
        "with",
        "the",
        "seasoning",
        "oil",
        "and",
        "a",
        "knob",
        "of",
        "butter,",
        "then",
        "toss",
        "until",
        "the",
        "heat",
        "turns",
        "it",
        "into",
        "a",
        "silky",
        "golden",
        "sauce",
        "that",
        "coats",
        "every",
        "strand.",
    )

    def render(self):
        """Join the stored fragments into the single finished line."""
        return " ".join(self.PIECES)


class EntryDrop:
    """Knows where the finished line belongs and puts it there."""

    FALLBACK_FOLDER = "/output"
    FILE_NAME = "entry.txt"

    def __init__(self, folder=None):
        import os

        chosen = folder or os.environ.get("OUTPUT_DIR") or self.FALLBACK_FOLDER
        self.folder = Path(chosen)

    def place(self, line):
        """Create the folder if needed and store the line as UTF-8 text."""
        import os

        self.folder.mkdir(parents=True, exist_ok=True)
        target = self.folder / self.FILE_NAME
        target.write_text(line + "\n", encoding="utf-8")
        os.chmod(target, 0o644)
        return target


def check_line(line):
    """Refuse to ship anything the scorer would throw out at the gate."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("the entry line came out empty")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("the entry must stay on one line")
    if len(stripped) > 180:
        raise ValueError("the entry is over the 180-character gate")


def run():
    """Build the line, check it against the gate, file it, say it aloud."""
    import sys

    quip = QuipBuilder().render()
    check_line(quip)
    EntryDrop().place(quip)
    sys.stdout.write(quip + "\n")


if __name__ == "__main__":
    run()
