from mazegenerator import MazeGenerator
from src.maze import Maze
import pygame
import time

class Level:
    def __init__(self,level: int, seed, pac_gums_number, duration):
        self.maze_generator = MazeGenerator(
            size = (16 , 16),
            perfect = False,
            seed = seed
        )
        self._maze = Maze(
            level,
            self.maze_generator._maze,
            self.maze_generator._width,
            self.maze_generator._height,
            pac_gums_number,
            duration
        )

        self.running = True
        self.state = None


    def run(self, pre_level_score: int) -> int:

        self._maze.score = pre_level_score

        dt = 0

        start = time.time()

        while self.running:
            if self._maze.pac_gums_eaten:
                self.state = "won"
                break

            if self._maze.PACMAN.move:
                self._maze.spent_time = time.time() - start

            if self._maze.spent_time >= self._maze.duration:
                self.state = "lost"
                break

            if self._maze._hundle_events() == False:
                pygame.quit()
                exit(0)
                
            self._maze.window.fill((0, 0, 0))
            self._maze._draw()
            self._maze._move(dt)
            dt = self._maze._clock.tick(60) / 1000

        return self._maze.score
        





