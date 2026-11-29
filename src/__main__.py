
from .levels import levels



running = True
level = 0
while True:
    curr_level = levels[level]
    curr_level.start()
    if curr_level.state == "lost":
        break
    level += 1


