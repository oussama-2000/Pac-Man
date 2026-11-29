
# from .levels import levels
import pygame
from .level import Level


levels = [
    Level(
        level = 1,
        seed = 42,
        pac_gums_number = 7,
        duration=90
    ),
    Level(
            level = 2,
            seed = 0,
            pac_gums_number = 10,
            duration=90
        ),
    Level(
            level = 3,
            seed = 0,
            pac_gums_number = 10,
            duration=20
        )
]


pygame.init()

running = True
level = 0
score = 0

while True:
    curr_level = levels[level]

    level_score = curr_level.run(score)
    score += level_score

    if curr_level.state == "lost":
        break
    level += 1

pygame.quit()
