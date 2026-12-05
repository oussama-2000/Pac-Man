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
