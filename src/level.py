"""Level orchestration wrapping maze generation, timing, and state."""

from mazegenerator import MazeGenerator
from src.maze import Maze
from typing import Any, Dict, Optional
import time


class Level:
    """Represent a single game level with its own maze and timer."""

    def __init__(self, window: Any, level: int, seed: int,
                 pac_gums_number: int, duration: int,
                 pac_man_speed: float, ghosts_speed: float) -> None:
        """Generate a maze and initialize level state and timers.

        Args:
            window: Pygame display surface for rendering.
            level: Level number identifier.
            seed: Seed value passed to the maze generator.
            pac_gums_number: Number of standard pac-gums in the level.
            duration: Time limit for completing the level, in seconds.
            pac_man_speed: Pac-Man movement speed in cells per second.
            ghosts_speed: Ghost movement speed in cells per second.
        """
        self.maze_generator = MazeGenerator(
            size=(16, 16),
            perfect=False,
            seed=seed
        )
        self._maze: Maze = Maze(
            window,
            level,
            self.maze_generator._maze,
            self.maze_generator._width,
            self.maze_generator._height,
            pac_gums_number,
            duration,
            pac_man_speed,
            ghosts_speed
        )

        self.state: Optional[str] = None
        self.spent_time: float = 0
        self.start: float = 0

    def _update_state(self) -> None:
        """Update win/loss state based on pac-gums and elapsed time."""
        if self._maze.pac_gums_eaten:
            self.state = "won"

        if self._maze.spent_time >= self._maze.duration:
            self.state = "lost"

    def _draw(self) -> None:
        """Clear the screen and render the level maze."""
        self._maze.window.fill((0, 0, 0))
        self._maze._draw()

    def run(self, pre_level_score: int, pre_level_hearts: int,
            dt: float) -> Dict[str, Any]:
        """Run one frame of the level and return updated player stats.

        Args:
            pre_level_score: Score carried into this frame.
            pre_level_hearts: Remaining lives carried into this frame.
            dt: Time delta since the last frame, in seconds.

        Returns:
            Dictionary containing updated ``score`` and ``hearts`` values.
        """
        self._maze.score = pre_level_score
        self._maze.PACMAN.hearts = pre_level_hearts

        if not self.start:
            self.start = time.time()

        if self._maze.PACMAN.move:
            self._maze.spent_time = time.time() - self.start

        self._update_state()

        self._maze.hundle_events()

        if not self._maze._move(dt):
            self.state = "lost"

        self._draw()

        return {
            "score": self._maze.score,
            "hearts": self._maze.PACMAN.hearts
        }
