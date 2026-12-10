"""The Funniest One-Line Excuse for Being Late.

The entry is a single dry sentence about a neighbour's goat eating the
speaker's shoelaces. The joke works because it escalates in a very
ordinary, domestic way: it is not a dramatic disaster or a vague
complaint about traffic, it is a small, specific, slightly absurd
negotiation with an animal that cannot be reasoned with. The speaker
does not blame the goat angrily or claim heroics; they just lose twenty
minutes of their morning to a creature standing in their way, which is
exactly the kind of low-stakes, believable delay that makes a listener
picture the scene and smile. The humour is in the understatement --
"negotiating with a goat" treated as a normal errand -- and in the
deadpan final detail that the whole thing happened before they could
even leave the house, so the day was derailed at the front door.

This program writes that one line, deterministically, to
``$OUTPUT_DIR/entry.txt`` (default ``/output/entry.txt``). It uses only
the Python standard library, produces the exact same bytes on every
run, and also prints the line to stdout for convenience.
"""

import os

ENTRY = (
    "My neighbour's goat ate my shoelaces, so I spent 20 minutes "
    "negotiating with a goat before I could leave the house."
)


def get_entry_text() -> str:
    """Return the exact one-line entry, with its trailing newline."""
    text = ENTRY + "\n"
    return text


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    entry_text = get_entry_text()
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry_text)
    print(entry_text.rstrip("\n"))


if __name__ == "__main__":
    main()
