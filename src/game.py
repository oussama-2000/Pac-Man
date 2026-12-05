
from .levels import levels
import pygame


class Game:
    def __init__(self):
        pygame.init()
        self.score = 0
        self.hearts = 3

    def run(self):

        level = 0
        while True:
            curr_level = levels[level]

            level_info = curr_level.run(self.score, self.hearts)

            self.score += level_info[0]
            self.hearts = level_info[1]

            if curr_level.state == "lost":
                break
            
            level += 1

        pygame.quit()