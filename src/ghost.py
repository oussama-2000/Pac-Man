import pygame
from .cell import Cell

class Ghost:
    maze_size = []
    def __init__(self, maze_size: tuple):
        self.maze_size = maze_size
        red_pos = [0, 0]
        bule_pos = [maze_size[1] - 1, 0]
        pink_pos = [0, maze_size[0] - 1]
        yellow_pos = [maze_size[0] - 1, maze_size[1] - 1]

        self.Red.pos = red_pos
        self.Red.p_pos = red_pos.copy()
        self.Red.target = red_pos.copy()
        self.Blue.pos = bule_pos
        self.Blue.p_pos = bule_pos.copy()
        self.Blue.target = bule_pos.copy()
        self.Pink.pos = pink_pos
        self.Pink.p_pos = pink_pos.copy()
        self.Pink.target = pink_pos.copy()
        self.Yellow.pos = yellow_pos
        self.Yellow.p_pos = yellow_pos.copy()
        self.Yellow.target = yellow_pos.copy()

    class Red:

        image = pygame.image.load("images/red_ghost.png")
        ghost_image = pygame.transform.scale(image, (Cell.size - 30, Cell.size - 30))
        pos = []
        p_pos = []
        direction = "right"
        arrived = True
        target = []

    class Blue:

        image = pygame.image.load("images/blue_ghost.png")
        ghost_image = pygame.transform.scale(image, (Cell.size - 30, Cell.size - 30))
        pos = []
        p_pos = []
        direction = "left"
        arrived = True
        target = []
        
    class Pink:

        image = pygame.image.load("images/pink_ghost.png")
        ghost_image = pygame.transform.scale(image, (Cell.size - 30, Cell.size - 30))
        pos = []
        p_pos = []
        direction = "top"
        arrived = True
        target = []

    class Yellow:

        image = pygame.image.load("images/yellow_ghost.png")
        ghost_image = pygame.transform.scale(image, (Cell.size - 30, Cell.size - 30))
        pos = []
        p_pos = []
        direction = "top"
        arrived = True
        target = []
