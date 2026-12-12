"""The reboot usher: polite coat, brutally honest announcement.

A dataclass carries the popup wording; the usher inspects the
ticket stub, pins the notice to the board, and reads it aloud.
"""

import os
from dataclasses import dataclass
from pathlib import Path

POPUP_WORDING = (
    "Restart required to install updates — yes, right now, with 40 unsaved "
    "tabs open; no, 'Remind me tomorrow' was never a real option."
)


@dataclass(frozen=True)
class UsherTicket:
    announcement: str = POPUP_WORDING
    width_limit: int = 199
    anchor_phrases: tuple = ("Restart required", "updates", "tomorrow")


def usher_inspects_stub(ticket):
    wording = ticket.announcement
    if "\n" in wording or "\r" in wording:
        raise ValueError("usher announcement folded onto two lines")
    if len(wording) > ticket.width_limit:
        raise ValueError("usher announcement wider than the doorway")
    if "  " in wording:
        raise ValueError("usher announcement stumbled over double spaces")
    for anchor in ticket.anchor_phrases:
        if anchor not in wording:
            raise ValueError(f"usher announcement missing anchor: {anchor}")
    return wording


def pin_notice_to_board(wording):
    board = Path(os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt")
    board.parent.mkdir(parents=True, exist_ok=True)
    board.write_text(wording + "\n", encoding="utf-8")


def usher_takes_the_floor():
    wording = usher_inspects_stub(UsherTicket())
    pin_notice_to_board(wording)
    print(wording)
    return wording


if __name__ == "__main__":
    usher_takes_the_floor()
