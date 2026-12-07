
# from .levels import levels
from .level import Level


class Game:
    def __init__(self, window):
        self.window = window
        self.score = 0
        self.hearts = 3
        self.level = 0
        self.levels = [
            Level(
                self.window,
                level = 1,
                seed = 42,
                pac_gums_number = 8,
                duration=90,
                pac_man_speed= 5,
                ghosts_speed = 2,
            ),
            Level(
                self.window,
                level = 2,
                seed = 0,
                pac_gums_number = 10,
                duration=90,
                pac_man_speed= 5,
                ghosts_speed = 3,
                ),
            Level(
                self.window,
                level = 3,
                seed = 0,
                pac_gums_number = 14,
                duration=90,
                pac_man_speed= 5.5,
                ghosts_speed = 3.3,
                )
        ]

    def play(self, dt) -> bool:

        curr_level = self.levels[self.level]

        level_info = curr_level.run(self.score, self.hearts, dt)

        self.score = level_info["score"]
        self.hearts = level_info["hearts"]

        if curr_level.state == "lost":
            return False

        if curr_level.state == "won":
            self.level += 1

        return True
