"""Wall bitmask constants and wall sprite assets."""

import pygame
# from .cell import Cell


class Wall:
    """Define directional wall bitmasks, thickness, and wall textures."""

    top = 1
    right = 2
    bottom = 4
    left = 8
    width = 12
    ver_wall = pygame.image.load("images/ver_wall.jpg")
    hor_wall = pygame.image.load("images/hor_wall.jpg")
