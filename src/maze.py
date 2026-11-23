import pygame
from typing import List
import random
from .pac_man import PacMan
from .cell import Cell
from .wall import Wall
from .ghost import Ghost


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
        self._window = None
        self._clock = pygame.time.Clock()
        self._build_maze()
        self.ghost = Ghost((self._width, self._heigth))
        self.ghosts = [self.ghost.Blue, self.ghost.Pink, self.ghost.Yellow, self.ghost.Red]
        
    def _build_maze(self):
        for y in range(self._heigth):
            for x in range(self._width):
                cell = Cell()
                cell.value = self._maze[y][x]
                self._maze[y][x] = cell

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
                    self.window.blit(Cell.cell_image, rect)     

    def _draw_pac_man(self):
        pac_pos = (
            PacMan.p_pos[0] * Cell.size + Cell.size / 4,
            PacMan.p_pos[1] * Cell.size + Cell.size / 4,
        )
        self.window.blit(PacMan.images[PacMan.direction], pac_pos)

    def _guid_pacman(self, key: int) -> None:

        if key == pygame.K_RIGHT:
            PacMan.next_direction = "right"

        if key == pygame.K_LEFT:
            PacMan.next_direction = "left"

        if key == pygame.K_UP:
            PacMan.next_direction = "top"

        if key == pygame.K_DOWN:
            PacMan.next_direction = "buttom"

    def _move_pac_man(self, dt) -> None:

        if PacMan.move:

            x, y = PacMan.pos

            if PacMan.arrived:
                direction = PacMan.direction
                next_direction = PacMan.next_direction


                if next_direction and not self._maze[y][x].walls[next_direction]:
                    dx, dy = DIRECTIONS[next_direction]
                    target_x = x + dx
                    target_y = y + dy

                    PacMan.target = target_x, target_y
                    PacMan.direction = PacMan.next_direction

                elif not self._maze[y][x].walls[direction]:
                    dx, dy = DIRECTIONS[direction]
                    target_x = x + dx
                    target_y = y + dy

                    PacMan.target = target_x, target_y
                else:
                    PacMan.target = x, y

            speed = 5
            step = speed * dt

            remaining_x = PacMan.target[0] - PacMan.p_pos[0]
            remaining_y = PacMan.target[1] - PacMan.p_pos[1]

            distance = abs(remaining_x) + abs(remaining_y)

            if step >= distance:
                PacMan.p_pos = [PacMan.target[0], PacMan.target[1]]
                PacMan.pos = [PacMan.target[0], PacMan.target[1]]
                PacMan.arrived = True
            else:
                PacMan.p_pos[0] += (PacMan.target[0] - x) * step
                PacMan.p_pos[1] += (PacMan.target[1] - y) * step
                PacMan.arrived = False

    def _move_ghosts(self, dt) -> None:

        for ghost in self.ghosts:
            x, y = ghost.pos

            if ghost.arrived:
                ghost.direction = random.choice(["left", "right", "top", "buttom"])

                if not self._maze[y][x].walls[ghost.direction]:
                    dx, dy = DIRECTIONS[ghost.direction]
                    ghost.target = [x + dx, y + dy]

            speed = 2
            step = speed * dt

            remaining_x = ghost.target[0] - ghost.p_pos[0]
            remaining_y = ghost.target[1] - ghost.p_pos[1]

            distance = abs(remaining_x) + abs(remaining_y)

            if step >= distance:
                ghost.p_pos = [ghost.target[0], ghost.target[1]]
                ghost.pos = [ghost.target[0], ghost.target[1]]
                ghost.arrived = True
            else:
                ghost.p_pos[0] += (ghost.target[0] - x) * step
                ghost.p_pos[1] += (ghost.target[1] - y) * step
                ghost.arrived = False

            

    def _draw_ghosts(self):
        
        for ghost in self.ghosts:
            ghost_pos = (
                ghost.p_pos[0] * Cell.size +  Cell.size / 4,
                ghost.p_pos[1] * Cell.size +  Cell.size / 4
            )
            self.window.blit(ghost.ghost_image, ghost_pos)


    def _hundle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                PacMan.move = True
                self._guid_pacman(event.key)      
        return True

    def _draw(self, dt)-> None:
        self._draw_walls()
        self._draw_42_cells()
        self._draw_pac_man()
        self._draw_ghosts()
        self._move_pac_man(dt)
        self._move_ghosts(dt)
        pygame.display.flip()
    
    def run(self):

        pygame.init()
        self.window = pygame.display.set_mode(
            (self._heigth * Cell.size + Wall.width,
             self._width * Cell.size + Wall.width)
            )
        running = True
        dt = 0
        
        while running:
            running = self._hundle_events()
            self.window.fill((0, 0, 0))
            self._draw(dt)
            dt = self._clock.tick(60) / 1000

        pygame.quit()

            