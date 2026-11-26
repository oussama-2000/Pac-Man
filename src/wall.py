import pygame
from .cell import Cell

class Wall:
    north = 1
    east = 2
    sougth = 4
    west = 8
    width = 12
    ver_wall = pygame.image.load("images/ver_wall.jpg")
    hor_wall = pygame.image.load("images/hor_wall.jpg")
