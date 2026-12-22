"""The Mosquito That Found You at 3 A.M.: One Line entry.

One specific night, in the mosquito's own voice: a phone at four
percent, a blanket fort, and the single earlobe left outside it,
recast as the fort's only open toll booth.
"""

from os import environ
from pathlib import Path

LINE = (
    "3:12 a.m., on your 4% phone: I bit your left earlobe, "
    "the blanket fort's only open toll booth."
)
MAX_CHARS = 100


def entry_text() -> str:
    """Return the validated line.

    The gate is one UTF-8 line of 1-100 characters; the brief also
    requires the time, the place in the room, and the bite spot, so
    each tell is checked by name before anything is written.
    """
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars; gate is 1-{MAX_CHARS}")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-empty line")
    tells = {
        "time": "3:12 a.m.",
        "place in the room": "on your 4% phone",
        "bite spot": "bit your left earlobe",
    }
    for name, needed in tells.items():
        if needed not in LINE:
            raise ValueError(f"line is missing its {name}: {needed}")
    return f"{LINE}\n"


def emit() -> Path:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(entry_text(), encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
