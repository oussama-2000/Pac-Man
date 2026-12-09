"""Top-level game session manager tracking levels, score, and lives."""

from .level import Level
from pygame import Surface
from typing import List, Tuple


class Game:
    """Coordinate level progression, score, and lives across a game run."""

    def __init__(self, window: Surface) -> None:
        """Initialize game state and configure the list of levels.

        Args:
            window: Pygame display surface for rendering.
        """
        self.window: Surface = window
        self.score: int = 0
        self.hearts: int = 3
        self.level: int = 0
        self.levels: List[Level] = [
            Level(
                self.window,
                level=1,
                seed=42,
                pac_gums_number=8,
                duration=90,
                pac_man_speed=5,
                ghosts_speed=2,
            ),
            Level(
                self.window,
                level=2,
                seed=0,
                pac_gums_number=10,
                duration=90,
                pac_man_speed=5,
                ghosts_speed=3,
                )
        ]

    def play(self, dt: int | float) -> Tuple[str, int]:
        """Advance the active level by one frame and return game status.

        Args:
            dt: Time delta since the last frame, in seconds.

        Returns:
            Tuple of ``(status, score)`` where status is ``playing``,
            ``failed``, or ``successed``.
        """
        if self.level == 1:
            return ("successed", self.score)

        curr_level = self.levels[self.level]
        level_info = curr_level.run(self.score, self.hearts, dt)

        self.score = level_info["score"]
        self.hearts = level_info["hearts"]

        if curr_level.state == "lost":
            return ("failed", self.score)

        if curr_level.state == "won":
            self.level += 1

        return ("playing", self.score)
