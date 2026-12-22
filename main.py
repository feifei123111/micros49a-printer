"""A printer explains itself: one line, first person, <=160 chars.

The brief rewards a specific machine with a specific grudge, so the
drafts each name the page that died and the years of mistreatment
behind the decision. The wedding-vows draft carries both.
"""
import os

GRUDGES = [
    "Six years of damp garage paper and one blinking orange light, "
    "so yes, I picked page one of your wedding vows to finally "
    "file my complaint.",
    "I printed 214 pages of tax forms without blinking, but the "
    "boarding pass with your name spelled right? That one I ate.",
    "You only visit when you're late, so I jammed on the one page "
    "with the signature line and kept it as a hostage.",
]

CHOSEN = 0
LIMIT = 160


def confession():
    line = GRUDGES[CHOSEN]
    assert line.startswith("Six years"), "printer speaks for itself"
    assert 1 <= len(line) <= LIMIT, len(line)
    assert line.count("\n") == 0
    return line


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w",
              encoding="utf-8") as sink:
        sink.write(confession())
    print("jammed, on the record:", len(confession()))


if __name__ == "__main__":
    main()
