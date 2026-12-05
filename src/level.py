from mazegenerator import MazeGenerator
from src.maze import Maze
import pygame
import time

class Level:
    def __init__(self,level: int, seed, pac_gums_number, duration, pac_man_speed, ghosts_speed):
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
            duration,
            pac_man_speed,
            ghosts_speed
        )

        self.running = True
        self.state = None


    def run(self, pre_level_score: int, pre_level_hearts: int) -> int:

        self._maze.score = pre_level_score
        self._maze.PACMAN.hearts = pre_level_hearts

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
                self.state = "lost"
                break
                
            self._maze.window.fill((0, 0, 0))
            self._maze._draw()
            
            if not self._maze._move(dt):
                self.state = "lost"
                break

            dt = self._maze._clock.tick(60) / 1000

        return (self._maze.score, self._maze.PACMAN.hearts) 
        





