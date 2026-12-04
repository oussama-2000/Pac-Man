import pygame
from .cell import Cell

DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "buttom": (0, 1),
}

class PacMan:
    def __init__(self, maze):
        
        self._maze = maze

        left_image = pygame.image.load("images/pac_man/left.png")
        right_image = pygame.image.load("images/pac_man/right.png")
        top_image = pygame.image.load("images/pac_man/top.png")
        buttom_image = pygame.image.load("images/pac_man/buttom.png")

        left_pacman_image = pygame.transform.scale(left_image, (Cell.size - 20, Cell.size - 20))
        right_pacman_image = pygame.transform.scale(right_image, (Cell.size - 20, Cell.size - 20))
        top_pacman_image = pygame.transform.scale(top_image, (Cell.size - 20, Cell.size - 20))
        buttom_pacman_image = pygame.transform.scale(buttom_image, (Cell.size - 20, Cell.size - 20))

        self.images = {
            "left": left_pacman_image,
            "right": right_pacman_image,
            "top": top_pacman_image,
            "buttom": buttom_pacman_image,
        }

        self.init_pos = [7, 8]
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()

        self.move = False
        self.direction = "top"
        self.next_direction = None
        self.arrived = True
        self.target = []
        self.hearts = 0

    def _move_pac_man(self, dt: float, speed: float) -> None:

        if self.move:

            x, y = self.pos

            if self.arrived:
                direction = self.direction
                next_direction = self.next_direction


                if next_direction and not self._maze[y][x].walls[next_direction]:
                    dx, dy = DIRECTIONS[next_direction]
                    target_x = x + dx
                    target_y = y + dy

                    self.target = target_x, target_y
                    self.direction = self.next_direction

                elif not self._maze[y][x].walls[direction]:
                    dx, dy = DIRECTIONS[direction]
                    target_x = x + dx
                    target_y = y + dy

                    self.target = target_x, target_y
                else:
                    self.target = x, y

            # speed = 5
            step = speed * dt

            remaining_x = self.target[0] - self.p_pos[0]
            remaining_y = self.target[1] - self.p_pos[1]

            distance = abs(remaining_x) + abs(remaining_y)

            if step >= distance:
                self.p_pos = [self.target[0], self.target[1]]
                self.pos = [self.target[0], self.target[1]]
                self.arrived = True
            else:
                self.p_pos[0] += (self.target[0] - x) * step
                self.p_pos[1] += (self.target[1] - y) * step
                self.arrived = False

    def initialize_pos(self):
        self.pos = self.init_pos.copy()
        self.p_pos = self.init_pos.copy()
        self.target = self.init_pos.copy()
        self.move = False

