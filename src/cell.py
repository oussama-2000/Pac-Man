import pygame

class Cell:
    size = 80
    image = pygame.image.load("images/42cell.jpg")

    def __init__(self): 
        self.walls = {
            "top": False,
            "bottom": False,
            "left": False,
            "right": False
        }
        self.value = None
