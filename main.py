"""A printer's confession: first person, one line, 160 chars max.

Every draft had to name the real offence. The winner is not about
paper at all; it is about being visited only in emergencies, by
someone who then acts betrayed by the one relationship they feed
nothing but deadlines.
"""
from pathlib import Path
from os import environ

CONFESSIONS = {
    "moment": "You ignore me for months, then demand 40 pages "
              "five minutes before your train - I jammed so we "
              "could finally have a moment.",
    "witness": "I jammed on page one because you only touch me "
               "when you are already late, and the deadline "
               "deserved a witness.",
    "orange": "The orange light was never a warning. It was me, "
              "blinking slowly, hoping you would ask how I am.",
}

PICKED = "moment"
CEILING = 160


def confess():
    line = CONFESSIONS[PICKED]
    assert " I " in line, "the printer speaks for itself"
    assert 1 <= len(line) <= CEILING, len(line)
    assert "\n" not in line
    return line


def emit(line):
    folder = Path(environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(line, encoding="utf-8")
    print("jammed, with feeling:", len(line))


if __name__ == "__main__":
    emit(confess())
