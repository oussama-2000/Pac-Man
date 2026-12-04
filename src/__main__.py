
# from .levels import levels
import pygame
from .level import Level


levels = [
    Level(
        level = 1,
        seed = 42,
        pac_gums_number = 8,
        duration=90,
        pac_man_speed= 5,
        ghosts_speed = 2,
    ),
    Level(
            level = 2,
            seed = 0,
            pac_gums_number = 10,
            duration=90,
            pac_man_speed= 5,
            ghosts_speed = 3,
        ),
    Level(
            level = 3,
            seed = 0,
            pac_gums_number = 14,
            duration=90,
            pac_man_speed= 5.5,
            ghosts_speed = 3.3,

        )
]


pygame.init()

level = 0
score = 0
hearts = 3

while True:
    curr_level = levels[level]

    level_info = curr_level.run(score, hearts)

    score += level_info[0]
    hearts = level_info[1]

    if curr_level.state == "lost":
        break
    level += 1

pygame.quit()
