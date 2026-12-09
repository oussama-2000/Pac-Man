import pygame
# from .cell import Cell
from pygame import Surface
import random
<<<<<<< HEAD
=======
from typing import Any, Dict, List, Optional, Sequence, Tuple
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
from collections import deque

DIRECTIONS: Dict[str, Tuple[int, int]] = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "bottom": (0, 1),
}
<<<<<<< HEAD


class Ghost:
    def __init__(self, maze, maze_size):
        self.maze = maze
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

    def manhattan_flee(self, pac_pos):
        x, y = self.pos
        px, py = pac_pos
        best_dir = None
        best_distance = -1
=======


class Ghost:
    def __init__(self, maze: List[List[Any]],
                 maze_size: Tuple[int, int]) -> None:
        self.maze = maze
        self.maze_size = maze_size
        self.image: Any = None
        self.edible_image: Any = None
        self.init_pos: List[int] = []
        self.pos: List[int] = []
        self.p_pos: List[Any] = []
        self.target: List[int] = []
        self.direction: Optional[str] = None
        self.arrived: bool = False
        self.edible: bool = False
        self.edible_time: float = 0
        self.eaten: bool = False
        self.time_to_respawn: float = 0

    def manhattan_flee(self, pac_pos: Sequence[int]) -> Optional[str]:
        x, y = self.pos
        px, py = pac_pos
        best_dir: Optional[str] = None
        best_distance = -1

        for name, (dx, dy) in DIRECTIONS.items():
            if not self.maze[y][x].walls[name]:
                nx = x + dx
                ny = y + dy

                distance = abs(nx - px) + abs(ny - py)
                if distance > best_distance:
                    best_distance = distance
                    best_dir = name

        return best_dir

    def _bfs_next_direction(self, goal: List[int]) -> None | str:
        """Return the direction name of the first step on the
        shortest path to goal, or None."""
        start: Tuple[int, int] = (self.pos[0], self.pos[1])
        goal_t: Tuple[int, int] = (goal[0], goal[1])
        if start == goal_t:
            return None

        rows, cols = len(self.maze), len(self.maze[0])
        queue = deque([start])
        # cell -> (previous_cell, direction_taken)
        came_from: Dict[Tuple[int, int], Any] = {start: None}

        while queue:
            cell = queue.popleft()
            if cell == goal_t:
                break
            cx, cy = cell
            for name, (dx, dy) in DIRECTIONS.items():
                if self.maze[cy][cx].walls[name]:
                    continue
                nxt = (cx + dx, cy + dy)
                if not (0 <= nxt[0] < cols and 0 <= nxt[1] < rows) \
                        or nxt in came_from:
                    continue
                came_from[nxt] = (cell, name)
                queue.append(nxt)

        if goal_t not in came_from:
            return None

        # walk back from the goal to the cell right after start
        cell = goal_t
        while came_from[cell][0] != start:
            cell = came_from[cell][0]
        return came_from[cell][1]  # type: ignore[no-any-return]

    def move_ghost(self, dt: float, speed: float,
                   goal: Optional[List[int]] = None) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        for name, (dx, dy) in DIRECTIONS.items():
            if not self.maze[y][x].walls[name]:
                nx = x + dx
                ny = y + dy

                distance = abs(nx - px) + abs(ny - py)
                if distance > best_distance:
                    best_distance = distance
                    best_dir = name

        return best_dir
    
    def _bfs_next_direction(self, goal):
        """Return the direction name of the first step on the
        shortest path to goal, or None."""
        start = tuple(self.pos)
        goal = tuple(goal)
        if start == goal:
            return None

        rows, cols = len(self.maze), len(self.maze[0])
        queue = deque([start])
        came_from = {start: None}  # cell -> (previous_cell, direction_taken)

        while queue:
            cell = queue.popleft()
            if cell == goal:
                break
            cx, cy = cell
            for name, (dx, dy) in DIRECTIONS.items():
                if self.maze[cy][cx].walls[name]:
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

    def move_ghost(self, dt: int, speed: float, goal=None) -> None:
        
        x, y = self.pos

        if self.arrived:
            if self.edible and goal:
                direction = self.manhattan_flee(goal)
                if direction is not None:
                    self.direction = direction
                    dx, dy = DIRECTIONS[direction]
                    self.target = [x + dx, y + dy]
                else:
                    self.target = [x, y]
            elif goal:
                direction = self._bfs_next_direction(goal)
                if direction is not None:
                    self.direction = direction
                    dx, dy = DIRECTIONS[direction]
                    self.target = [x + dx, y + dy]
                else:
                    self.target = [x, y]
            else:
<<<<<<< HEAD
                self.direction = random.choice(["left", "right", "top", "bottom"])
=======
                self.direction = random.choice(["left", "right", "top",
                                                "bottom"])
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

                if not self.maze[y][x].walls[self.direction]:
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

<<<<<<< HEAD
    def initialize_pos(self):
=======
    def initialize_pos(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()

<<<<<<< HEAD
    def is_edible(self, cur_time: float):
        return cur_time - self.edible_time < 10
    
    def can_respawn(self, cur_time: float):
        return self.eaten and cur_time - self.time_to_respawn >= 5

        
=======
    def is_edible(self, cur_time: float) -> bool:
        return cur_time - self.edible_time < 10

    def can_respawn(self, cur_time: float) -> bool:
        return self.eaten and cur_time - self.time_to_respawn >= 5


>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
class Red(Ghost):
    def __init__(self, maze: List[List[Any]],
                 maze_size: Tuple[int, int]) -> None:
        super().__init__(maze, maze_size)
<<<<<<< HEAD
        self.image = pygame.image.load("images/red_ghost.png")
        self.edible_image = pygame.image.load("images/edible_red_ghost.png")
        self.init_pos = [0, 0]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.direction = "right"
        self.arrived = True
    
=======
        self.image: Surface = pygame.image.load("images/red_ghost.png")
        edible_image_str = "images/edible_red_ghost.png"
        self.edible_image: Surface = pygame.image.load(edible_image_str)
        self.init_pos: List[int] = [0, 0]
        self.pos: List[int] = self.init_pos.copy()
        self.p_pos: List[Any] = self.init_pos.copy()
        self.target: List[int] = self.init_pos.copy()
        self.direction: str = "right"
        self.arrived: bool = True


>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
class Blue(Ghost):
    def __init__(self, maze: List[List[Any]],
                 maze_size: Tuple[int, int]) -> None:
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
    def __init__(self, maze: List[List[Any]],
                 maze_size: Tuple[int, int]) -> None:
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
    def __init__(self, maze: List[List[Any]],
                 maze_size: Tuple[int, int]) -> None:
        super().__init__(maze, maze_size)
        self.image = pygame.image.load("images/yellow_ghost.png")
        self.edible_image = pygame.image.load("images/edible_yellow_ghost.png")
        self.init_pos = [self.maze_size[0] - 1, self.maze_size[1] - 1]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.direction = "top"
        self.arrived = True



