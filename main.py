"""The alarm clock files its excuse note as the entry."""
import os
from pathlib import Path

NOTE_CEILING = 200
bedside = Path(__file__).resolve().parent


def collect_note():
    note = (bedside / "entry.txt").read_text(encoding="utf-8").strip()
    if "\n" in note:
        raise RuntimeError("an excuse note is one line, however smug")
    return note


def ring_check(note):
    if not 1 <= len(note) <= NOTE_CEILING:
        raise RuntimeError(f"note length {len(note)} breaks the {NOTE_CEILING} cap")
    if not note.endswith("His Alarm Clock"):
        raise RuntimeError("the clock must sign its own excuse")
    if not note.startswith("Please excuse"):
        raise RuntimeError("an excuse note should open like one")
    return note


def file_note(note):
    destination = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(note + "\n", encoding="utf-8")
    except OSError:
        destination = bedside / "output" / "entry.txt"
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(note + "\n", encoding="utf-8")
    print(f"excuse note filed at {destination} ({len(note)} chars)")


if __name__ == "__main__":
    file_note(ring_check(collect_note()))
