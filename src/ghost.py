import pygame
from .cell import Cell
import random
from collections import deque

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
        self.init_pos = []
        self.pos = []
        self.p_pos = []
        self.target = []
        self.direction = None
        self.arrived = False
        self.edible = False
        self.edible_time = 0
        self.eaten = False
        self.time_to_respawn = 0


    
    def _bfs_next_direction(self, goal):
        """Return the direction name of the first step on the
        shortest path to goal, or None."""
        start = tuple(self.pos)
        goal = tuple(goal)
        if start == goal:
            return None

        rows, cols = len(self._maze), len(self._maze[0])
        queue = deque([start])
        came_from = {start: None}  # cell -> (previous_cell, direction_taken)

        while queue:
            cell = queue.popleft()
            if cell == goal:
                break
            cx, cy = cell
            for name, (dx, dy) in DIRECTIONS.items():
                if self._maze[cy][cx].walls[name]:
                    continue
                nxt = (cx + dx, cy + dy)
                if not (0 <= nxt[0] < cols and 0 <= nxt[1] < rows) or nxt in came_from:
                    continue
                came_from[nxt] = (cell, name)
                queue.append(nxt)

        if goal not in came_from:
            return None

        # walk back from the goal to the cell right after start
        cell = goal
        while came_from[cell][0] != start:
            cell = came_from[cell][0]
        return came_from[cell][1]

    def _move_ghost(self, dt: int, speed: float, goal=None) -> None:
        
        x, y = self.pos

        if self.arrived:

            if goal:
                
                direction = self._bfs_next_direction(goal)
                    
                if direction and not self._maze[y][x].walls[direction]:
                    dx, dy = DIRECTIONS[direction]
                    self.target = [x + dx, y + dy]
            else:
                self.direction = random.choice(["left", "right", "top", "buttom"])

                if not self._maze[y][x].walls[self.direction]:
                    dx, dy = DIRECTIONS[self.direction]
                    self.target = [x + dx, y + dy]

        # speed = 2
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

    def initialize_pos(self):
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()

    def is_edible(self, cur_time: float):
        return cur_time - self.edible_time < 10
    
    def can_respawn(self, cur_time: float):
        return self.eaten and cur_time - self.time_to_respawn >= 5

        
class Red(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/red_ghost.png")
        self.edible_image = pygame.image.load("images/edible_red_ghost.png")
        self.init_pos = [0, 0]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.direction = "right"
        self.arrived = True
    
class Blue(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/blue_ghost.png")
        self.edible_image = pygame.image.load("images/edible_blue_ghost.png")
        self.init_pos = [self.maze_size[1] - 1, 0]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.direction = "left"
        self.arrived = True
    
class Pink(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/pink_ghost.png")
        self.edible_image = pygame.image.load("images/edible_pink_ghost.png")
        self.init_pos = [0, self.maze_size[0] - 1]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.direction = "top"
        self.arrived = True

class Yellow(Ghost):
    def __init__(self, maze, maze_size):
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/yellow_ghost.png")
        self.edible_image = pygame.image.load("images/edible_yellow_ghost.png")
        self.init_pos = [self.maze_size[0] - 1, self.maze_size[1] - 1]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.direction = "top"
        self.arrived = True



