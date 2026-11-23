import pygame
from .cell import Cell

class Wall:
    north = 1
    east = 2
    sougth = 4
    west = 8
    width = 10
    _wall_image = pygame.image.load("images/wall.jpg")
    ver_wall = pygame.transform.scale(_wall_image, (width, Cell.size))
    hor_wall = pygame.transform.scale(_wall_image, (Cell.size, width))
