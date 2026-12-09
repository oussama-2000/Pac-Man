from .level import Level
<<<<<<< HEAD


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
                )
            
        ]

    def play(self, dt) -> tuple[str, int]:
        if self.level == 1:
            return ("successed", self.score)
        
=======
from pygame import Surface
from typing import List, Tuple


class Game:
    def __init__(self, window: Surface) -> None:
        self.window: Surface = window
        self.score: int = 0
        self.hearts: int = 3
        self.level: int = 0
        self.levels: List[Level] = [
            Level(
                self.window,
                level=1,
                seed=42,
                pac_gums_number=8,
                duration=90,
                pac_man_speed=5,
                ghosts_speed=2,
            ),
            Level(
                self.window,
                level=2,
                seed=0,
                pac_gums_number=10,
                duration=90,
                pac_man_speed=5,
                ghosts_speed=3,
                )
        ]

    def play(self, dt: int | float) -> Tuple[str, int]:
        if self.level == 1:
            return ("successed", self.score)

>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        curr_level = self.levels[self.level]
        level_info = curr_level.run(self.score, self.hearts, dt)

        self.score = level_info["score"]
        self.hearts = level_info["hearts"]

        if curr_level.state == "lost":
            return ("failed", self.score)

        if curr_level.state == "won":
            self.level += 1

<<<<<<< HEAD
        return ("playing", self.score)
=======
        return ("playing", self.score)
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
