import pygame
from typing import List
from .pac_man import PacMan
from .cell import Cell
from .wall import Wall
from .ghost import Blue, Red, Pink, Yellow
import random
import time

DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "buttom": (0, 1),
}


class Maze:

    def __init__(self,level: int, maze_grid: List[List[int]], width: int, heigth: int, pacgums_number: int, duration: int):
        self.level = level
        self._maze = maze_grid
        self._width = width
        self._heigth = heigth
        self.pac_gums_number = pacgums_number
        self.duration = duration
        self.size = (width, heigth)

        self.PACMAN = PacMan(self._maze)
        self.GHOSTS = [
            Red(self._maze, self.size),
            Blue(self._maze, self.size),
            Pink(self._maze, self.size),
            Yellow(self._maze, self.size)
            ]
        
        self.pac_gums_pos = []
        self.s_pac_gums_pos = []
        self.pac_gum_image = pygame.image.load("images/pacgum.png")
        self.s_pac_gum_image = pygame.image.load("images/super_pacgum.png")
        self.pac_gums_eaten = False

        self.hearts = 3
        self.score = 0
        self.spent_time = 0
        self.heart_image = pygame.image.load("images/heart.png")

        pygame.font.init()
        self.font = pygame.font.Font(None, 40)
        self._clock = pygame.time.Clock()
        self.window = pygame.display.set_mode(
            (self._heigth * Cell.size + Wall.width,
             self._width * Cell.size + Wall.width + 100)
            )
        
        self._build_maze()
        self._define_super_pac_gums()
        self._define_pac_gums()
        

    def _build_maze(self):
        for y in range(self._heigth):
            for x in range(self._width):
                cell = Cell()
                cell.value = self._maze[y][x]
                self._maze[y][x] = cell

    def _define_pac_gums(self):
        p = 0
        while p < self.pac_gums_number:
            x = random.randint(0, self._width - 1)
            y = random.randint(0, self._heigth - 1)
            if self._maze[y][x].value == 15 or [x, y] in self.s_pac_gums_pos:
                continue
            self.pac_gums_pos.append([x, y])
            p += 1

    def _define_super_pac_gums(self):
        poss = [
            [0, 0],
            [self._heigth - 1, 0],
            [0, self._width - 1],
            [self._width - 1, self._heigth - 1]
        ]
        for pos in range(4):
            self.s_pac_gums_pos.append(poss[pos])
        
    def _draw_walls(self):
        for y in range(self._heigth):
            for x in range(self._width):
                cell = self._maze[y][x]

                if cell.value & Wall.north:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size, y * Cell.size)
                    )
                    cell.walls["top"] = True
                    
                if cell.value & Wall.west:
                    self.window.blit(
                        Wall.ver_wall,
                        (x * Cell.size, y * Cell.size)
                    )
                    cell.walls["left"] = True

                if cell.value & Wall.east:
                    self.window.blit(
                        Wall.ver_wall,
                        ((x + 1) * Cell.size , y * Cell.size)
                    )
                    cell.walls["right"] = True

                if cell.value & Wall.sougth:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size , (y + 1) * Cell.size)
                    )
                    cell.walls["buttom"] = True
        
    def _draw_42_cells(self)-> None:

        for y in range(self._heigth):
            for x in range(self._width):
                rect = (
                    x * Cell.size,
                    y * Cell.size,
                    Cell.size,
                    Cell.size
                )
                if self._maze[y][x].value == 15:
                    self.window.blit(Cell.image, rect)     

    def _draw_pac_man(self):
        pac_pos = (
            self.PACMAN.p_pos[0] * Cell.size + Cell.size / 4,
            self.PACMAN.p_pos[1] * Cell.size + Cell.size / 4,
        )
        self.window.blit(self.PACMAN.images[self.PACMAN.direction], pac_pos)

    def _guid_pacman(self, key: int) -> None:

        if key == pygame.K_RIGHT:
            self.PACMAN.next_direction = "right"

        if key == pygame.K_LEFT:
            self.PACMAN.next_direction = "left"

        if key == pygame.K_UP:
            self.PACMAN.next_direction = "top"

        if key == pygame.K_DOWN:
            self.PACMAN.next_direction = "buttom"

    def _draw_ghosts(self):
        
        for ghost in self.GHOSTS:
            ghost_pos = (
                ghost.p_pos[0] * Cell.size +  Cell.size / 4,
                ghost.p_pos[1] * Cell.size +  Cell.size / 4
            )
            self.window.blit(ghost.image, ghost_pos)

    def _draw_pac_gums(self):

        for pac_gum in self.pac_gums_pos:
            x, y = pac_gum
            if self._maze[y][x].value != 15:
                pos = (
                    x * Cell.size + Cell.size / 2,
                    y * Cell.size + Cell.size / 2,
                )
                self.window.blit(self.pac_gum_image, pos)

    def _draw_super_pac_gums(self):
        for s_pac_gum in self.s_pac_gums_pos:
            x, y = s_pac_gum
            pos = (
                x * Cell.size + Cell.size / 4,
                y * Cell.size + Cell.size / 4
            )
            self.window.blit(self.s_pac_gum_image, pos)

    def _draw_hearts(self):
        margin = 0
        for _ in range(self.hearts):
            pos = (
                margin * Cell.size,
                self._heigth * (Cell.size + 2) 
            )
            self.window.blit(self.heart_image, pos)
            margin += 0.5

    def _draw_time(self):
            spent_time = self.font.render(f"Time: {int(self.spent_time)} / {self.duration} s", True, (255, 255, 255))

            pos = (
                Cell.size * 2,
                self._heigth * (Cell.size + 2) 
            )
            self.window.blit(spent_time, pos)

    def _draw_score(self):
        score = self.font.render(f"Score: {str(self.score)}", True, (255, 255, 255))
        pos = (
            Cell.size * 5,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(score, pos)

    def _draw_level(self):
        level = self.font.render(f"Level: {self.level} / 10", True, (255, 255, 255))
        pos = (
            Cell.size * 8,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(level, pos)

    def _hundle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                self.PACMAN.move = True
                self._guid_pacman(event.key)      
        return True

    def _draw(self)-> None:
        self._draw_walls()
        self._draw_42_cells()
        self._draw_pac_gums()
        self._draw_super_pac_gums()
        self._draw_pac_man()
        self._draw_ghosts()
        self._draw_hearts()
        self._draw_score()
        self._draw_level()
        self._draw_time()
        pygame.display.flip()

    def _move(self, dt) -> bool:
        self.PACMAN._move_pac_man(dt)

        if self.PACMAN.pos in self.pac_gums_pos:
            self.pac_gums_pos.remove(self.PACMAN.pos)
            self.score += 10
            return True # solves the double score increment

        if self.PACMAN.pos in self.s_pac_gums_pos:
            self.s_pac_gums_pos.remove(self.PACMAN.pos)
            self.score += 50
            for ghost in self.GHOSTS:
                ghost.run_away = True
            return True

        if not self.pac_gums_pos and not self.s_pac_gums_pos:
            self.pac_gums_eaten = True
            return True

        if self.PACMAN.move:
            for ghost in self.GHOSTS:
                if isinstance(ghost, Red):
                    ghost._move_ghost(dt, self.PACMAN.pos)
                else:
                    ghost._move_ghost(dt)

                if ghost.pos == self.PACMAN.pos:
                    if ghost.run_away:
                        self.GHOSTS.remove(ghost)
                    else:
                        self.hearts -= 1
                        if self.hearts == 0:
                            return False

                        self.PACMAN.initalize_pos()

                        for g in self.GHOSTS:
                            g.initalize_pos()

        return True
            

            