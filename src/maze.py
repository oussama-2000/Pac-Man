import pygame
from typing import List
from .pac_man import PacMan
from .cell import Cell
from .wall import Wall
from .ghost import Blue, Red, Pink, Yellow
from .pac_gum import PacGum, SuperPacGum
import random

DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "buttom": (0, 1),
}


class Maze:

    def __init__(self, maze: List[List[int]], width: int, heigth: int):
        self._maze = maze
        self._width = width
        self._heigth = heigth
        self.size = (width, heigth)
        self._window = None
        self._clock = pygame.time.Clock()
        self.running = True
        self.PACMAN = PacMan(maze)
        self.GHOSTS = [
            Red(maze, self.size),
            Blue(maze, self.size),
            Pink(maze, self.size),
            Yellow(maze, self.size)
            ]
        self.pac_gums_pos = []
        self.s_pac_gums_pos = []
        self.pac_gum_image = pygame.image.load("images/pacgum.png")
        self.s_pac_gum_image = pygame.image.load("images/super_pacgum.png")
        self._build_maze()
        self._define_super_pac_gums()
        self._define_pac_gums()
        self.heart_image = pygame.image.load("images/heart.png")
        self.hearts = 3
        self.score = 0
        pygame.font.init()
        self.font = pygame.font.Font(None, 40)

    def _build_maze(self):
        for y in range(self._heigth):
            for x in range(self._width):
                cell = Cell()
                cell.value = self._maze[y][x]
                self._maze[y][x] = cell

    def _define_pac_gums(self):
        k = 80
        p = 0
        while p < k:
            x = random.randint(0, self._width - 1)
            y = random.randint(0, self._heigth - 1)
            if self._maze[y][x].value == 15 or [x, y] in self.s_pac_gums_pos:
                continue
            self.pac_gums_pos.append([x, y])
            p += 1

    def _define_super_pac_gums(self):
        poss = [
            [0, 0],
            [self.size[1] - 1, 0],
            [0, self.size[0] - 1],
            [self.size[0] - 1, self.size[1] - 1]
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
                self._heigth * (Cell.size + 1) 
            )
            self.window.blit(self.heart_image, pos)
            margin += 0.5

    def _draw_level(self):
        score = self.font.render(f"Score: {str(self.score)}", True, (255, 255, 255))
        pos = (
            0,
            self._heigth * (Cell.size + 4)
        )
        self.window.blit(score, pos)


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
        self._draw_level()
        pygame.display.flip()

    def _move(self, dt) -> None:
        self.PACMAN._move_pac_man(dt)

        if self.PACMAN.pos in self.pac_gums_pos:
            self.pac_gums_pos.remove(self.PACMAN.pos)
            self.score += 1

        if self.PACMAN.pos in self.s_pac_gums_pos:
            self.s_pac_gums_pos.remove(self.PACMAN.pos)
            self.score += 2

        for ghost in self.GHOSTS:
            ghost._move_ghost(dt)
            if ghost.pos == self.PACMAN.pos:
                self.hearts -= 1
                if self.hearts == 0:
                    self.running = False
                self.PACMAN.pos = [7, 8]
                self.PACMAN.p_pos = [7, 8]
                self.PACMAN.move = False
            

    def run(self):

        pygame.init()
        self.window = pygame.display.set_mode(
            (self._heigth * Cell.size + Wall.width,
             self._width * Cell.size + Wall.width + 150)
            )
        dt = 0
        
        while self.running:

            self.running = self._hundle_events()
            self.window.fill((0, 0, 0))
            self._draw()
            self._move(dt)
            dt = self._clock.tick(60) / 1000

        pygame.quit()

            