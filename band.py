"""Band class demonstrating association: Band has Musicians."""
from __future__ import annotations

from typing import Iterable, List
from musician import Musician


class Band:
    """A band that contains multiple Musician objects (association)."""

    def __init__(self, name: str):
        self.name = name
        self.members: List[Musician] = []

    def add(self, musician: Musician) -> None:
        """Add a Musician to the band."""
        self.members.append(musician)

    def __str__(self) -> str:
        members_text = ", ".join(str(m) for m in self.members)
        return f"{self.name} ({members_text})"

    # For compatibility with my_band.py expectation
    def play(self) -> None:
        """Ask each musician to play; print their result."""
        for musician in self.members:
            print(musician.play())
