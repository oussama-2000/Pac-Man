import pygame

class PacGum:
    def __init__(self, pos: tuple):
        self.image = pygame.image.load("images/pacgum.png")
        self.eaten = False
        self.pos = pos

class SuperPacGum(PacGum):
    def __init__(self, pos):
        super().__init__(pos)
        self.image = pygame.image.load("images/super_pacgum.png")