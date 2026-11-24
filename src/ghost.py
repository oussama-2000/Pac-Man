import pygame
from .cell import Cell
import random

DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "buttom": (0, 1),
}
class Ghost:
    def __init__(self, maze, maze_size):
        self._maze = maze
        self.maze_size = maze_size
        self.image = None
        self.pos = []
        self.p_pos = []
        self.target = []
        self.direction = None
        self.arrived = False

    def _move_ghost(self, dt) -> None:

        x, y = self.pos

        if self.arrived:
            self.direction = random.choice(["left", "right", "top", "buttom"])

            if not self._maze[y][x].walls[self.direction]:
                dx, dy = DIRECTIONS[self.direction]
                self.target = [x + dx, y + dy]

        speed = 2
        step = speed * dt

        remaining_x = self.target[0] - self.p_pos[0]
        remaining_y = self.target[1] - self.p_pos[1]

        distance = abs(remaining_x) + abs(remaining_y)

        if step >= distance:
            self.p_pos = [self.target[0], self.target[1]]
            self.pos = [self.target[0], self.target[1]]
            self.arrived = True
        else:
            self.p_pos[0] += (self.target[0] - x) * step
            self.p_pos[1] += (self.target[1] - y) * step
            self.arrived = False

class Red(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/red_ghost.png")
        self.pos = [0, 0]
        self.p_pos = [0, 0]
        self.target = [0, 0]
        self.direction = "right"
        self.arrived = True

class Blue(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/blue_ghost.png")
        self.pos = [self.maze_size[1] - 1, 0]
        self.p_pos = [self.maze_size[1] - 1, 0]
        self.target = [self.maze_size[1] - 1, 0]
        self.direction = "left"
        self.arrived = True
    
class Pink(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/pink_ghost.png")
        self.pos = [0, self.maze_size[0] - 1]
        self.p_pos = [0, self.maze_size[0] - 1]
        self.target = [0, self.maze_size[0] - 1]
        self.direction = "top"
        self.arrived = True

class Yellow(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/yellow_ghost.png")
        self.pos = [self.maze_size[0] - 1, self.maze_size[1] - 1]
        self.p_pos = [self.maze_size[0] - 1, self.maze_size[1] - 1]
        self.target = [self.maze_size[0] - 1, self.maze_size[1] - 1]
        self.direction = "top"
        self.arrived = True
