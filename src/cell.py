"""Cell model representing a single tile in the Pac-Man maze."""

import pygame
from pygame import Surface
from typing import Dict, Union


class Cell:
    """Represent a single grid cell with wall flags and a bitmask value."""

    size: int = 80
    image: Surface = pygame.image.load("images/42cell.jpg")

    def __init__(self) -> None:
        """Initialize a cell with open walls and no bitmask value."""
        self.walls: Dict[str, bool] = {
            "top": False,
            "bottom": False,
            "left": False,
            "right": False
        }
        self.value: Union[None, int] = None
