import pygame

class Cell:
    size = 80
    _image = pygame.image.load("images/wall.jpg")
    cell_image = pygame.transform.scale(_image, (size - 5, size - 5))
    def __init__(self): 
        self.walls = {
            "top": False,
            "buttom": False,
            "left": False,
            "right": False
        }
        self.value = None