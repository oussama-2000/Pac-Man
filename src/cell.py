import pygame
from pygame import Surface
from typing import Dict, Union


class Cell:
    size: int = 80
    image: Surface = pygame.image.load("images/42cell.jpg")

    def __init__(self) -> None:
        self.walls: Dict[str, bool] = {
            "top": False,
            "bottom": False,
            "left": False,
            "right": False
        }
        self.value: Union[None, int] = None
