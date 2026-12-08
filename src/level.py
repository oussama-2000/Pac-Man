from mazegenerator import MazeGenerator
from src.maze import Maze
import time


class Level:
    def __init__(self, window, level: int, seed, pac_gums_number, duration,
                 pac_man_speed, ghosts_speed):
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

        self.state = None
        self.spent_time = 0
        self.start = 0

    def _update_state(self):
        if self._maze.pac_gums_eaten:
            self.state = "won"

        if self._maze.spent_time >= self._maze.duration:
            self.state = "lost"

    def _draw(self):
        self._maze.window.fill((0, 0, 0))
        self._maze._draw()

    def run(self, pre_level_score: int, pre_level_hearts: int,
            dt: float) -> dict:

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
