import pygame
from .cell import Cell

class PacMan:
    left_image = pygame.image.load("images/pac_man/left.png")
    right_image = pygame.image.load("images/pac_man/right.png")
    top_image = pygame.image.load("images/pac_man/top.png")
    buttom_image = pygame.image.load("images/pac_man/buttom.png")

    left_pacman_image = pygame.transform.scale(left_image, (Cell.size - 20, Cell.size - 20))
    right_pacman_image = pygame.transform.scale(right_image, (Cell.size - 20, Cell.size - 20))
    top_pacman_image = pygame.transform.scale(top_image, (Cell.size - 20, Cell.size - 20))
    buttom_pacman_image = pygame.transform.scale(buttom_image, (Cell.size - 20, Cell.size - 20))

    images = {
        "left": left_pacman_image,
        "right": right_pacman_image,
        "top": top_pacman_image,
        "buttom": buttom_pacman_image,
    }
    pos = [7, 8]
    p_pos = [7, 8]
    move = False
    direction = "top"
    next_direction = None
    arrived = True
    target = []
