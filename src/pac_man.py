import pygame
from typing import Any, Dict, List, Optional, Sequence
# from .cell import Cell


DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "bottom": (0, 1),
}


class PacMan:
<<<<<<< HEAD
    def __init__(self, maze):
        
        self.maze = maze

        _left_image = pygame.image.load("images/pac_man/left.png")
        _right_image = pygame.image.load("images/pac_man/right.png")
        _top_image = pygame.image.load("images/pac_man/top.png")
        _bottom_image = pygame.image.load("images/pac_man/bottom.png")

        self.images = {
=======
    def __init__(self, maze: List[List[Any]]) -> None:

        self.maze = maze

        _left_image = pygame.image.load("images/pac_man/left.png")
        _right_image = pygame.image.load("images/pac_man/right.png")
        _top_image = pygame.image.load("images/pac_man/top.png")
        _bottom_image = pygame.image.load("images/pac_man/bottom.png")

        self.images: Dict[str, pygame.Surface] = {
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
            "left": _left_image,
            "right": _right_image,
            "top": _top_image,
            "bottom": _bottom_image,
        }

<<<<<<< HEAD
        self.init_pos = [7, 8]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
=======
        self.init_pos: List[int] = [7, 8]
        self.pos: List[int] = self.init_pos.copy()
        self.p_pos: List[Any] = self.init_pos.copy()
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        self.move = False
        self.direction: str = "top"
        self.next_direction: Optional[str] = None
        self.arrived = True
<<<<<<< HEAD
        self.target = []
=======
        self.target: Sequence[int] = []
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        self.hearts = 0

    def move_pac_man(self, dt: float, speed: float) -> None:

        if self.move:

            x, y = self.pos

            if self.arrived:
                direction = self.direction
                next_direction = self.next_direction

<<<<<<< HEAD

                if next_direction and not self.maze[y][x].walls[next_direction]:
=======
                if next_direction and \
                        not self.maze[y][x].walls[next_direction]:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
                    dx, dy = DIRECTIONS[next_direction]
                    target_x = x + dx
                    target_y = y + dy

                    self.target = target_x, target_y
                    self.direction = next_direction

                elif not self.maze[y][x].walls[direction]:
                    dx, dy = DIRECTIONS[direction]
                    target_x = x + dx
                    target_y = y + dy

                    self.target = target_x, target_y
                else:
                    self.target = x, y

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
        self.move = False
<<<<<<< HEAD

=======
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
