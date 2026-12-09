"""Pac-Man player entity and grid movement logic."""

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
    """Represent the Pac-Man player character and handle its movement."""

    def __init__(self, maze: List[List[Any]]) -> None:
        """Initialize Pac-Man sprites, position, direction, and state.

        Args:
            maze: Two-dimensional grid of maze cells.
        """
        self.maze = maze

        _left_image = pygame.image.load("images/pac_man/left.png")
        _right_image = pygame.image.load("images/pac_man/right.png")
        _top_image = pygame.image.load("images/pac_man/top.png")
        _bottom_image = pygame.image.load("images/pac_man/bottom.png")

        self.images: Dict[str, pygame.Surface] = {
            "left": _left_image,
            "right": _right_image,
            "top": _top_image,
            "bottom": _bottom_image,
        }

        self.init_pos: List[int] = [7, 8]
        self.pos: List[int] = self.init_pos.copy()
        self.p_pos: List[Any] = self.init_pos.copy()

        self.move = False
        self.direction: str = "top"
        self.next_direction: Optional[str] = None
        self.arrived = True
        self.target: Sequence[int] = []
        self.hearts = 0

    def move_pac_man(self, dt: float, speed: float) -> None:
        """Advance Pac-Man toward the target cell based on elapsed time.

        Args:
            dt: Time delta since the last frame, in seconds.
            speed: Movement speed in cells per second.
        """
        if self.move:

            x, y = self.pos

            if self.arrived:
                direction = self.direction
                next_direction = self.next_direction

                if next_direction and \
                        not self.maze[y][x].walls[next_direction]:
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

    def initialize_pos(self) -> None:
        """Reset Pac-Man to its initial position and stop movement."""
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.move = False
