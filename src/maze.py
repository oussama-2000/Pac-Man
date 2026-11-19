import pygame
from typing import List

class Cell:
    size = 80
    _image = pygame.image.load("images/wall.jpg")
    cell_image = pygame.transform.scale(_image, (size - 5, size - 5))
    def __init__(self): 
        self.walls = {
            "top": False,
            "buttom": False,
            "left": False,
            "right": False
        }
        self.value = None

class Wall:
    north = 1
    east = 2
    sougth = 4
    west = 8
    width = 10
    _wall_image = pygame.image.load("images/wall.jpg")
    ver_wall = pygame.transform.scale(_wall_image, (width, Cell.size))
    hor_wall = pygame.transform.scale(_wall_image, (Cell.size, width))

class PacMan:
    _image = pygame.image.load("images/pacman.png")
    pacman_image = pygame.transform.scale(_image, (Cell.size - 20, Cell.size - 20))
    pos = [0, 0]
    direction = "left"

class Ghost:
    _red_image = pygame.image.load("images/red_ghost.png")
    red_ghost_image = pygame.transform.scale(_red_image, (Cell.size - 30, Cell.size - 30))

    _blue_image = pygame.image.load("images/blue_ghost.png")
    blue_ghost_image = pygame.transform.scale(_blue_image, (Cell.size - 30, Cell.size - 30))


class Maze:

    def __init__(self, maze: List[List[int]], width: int, heigth: int):
        self._maze = maze
        self._width = width
        self._heigth = heigth
        self._window = None
        self._clock = pygame.time.Clock()
        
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
                        (x * Cell.size ,( y + 1) * Cell.size)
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
            PacMan.pos[0] * Cell.size + Cell.size / 4,
            PacMan.pos[1] * Cell.size + Cell.size / 4,
        )
        self.window.blit(PacMan.pacman_image, pac_pos)

    def _guid_pacman(self, key: int) -> str:
        x, y = PacMan.pos

        if key == pygame.K_RIGHT:
            if not self._maze[y][x].walls["right"]:
                PacMan.pos[0] += 1
                return "right"
        if key == pygame.K_LEFT:
            if not self._maze[y][x].walls["left"]:
                PacMan.pos[0] -= 1
                return "left"
        if key == pygame.K_UP:
            if not self._maze[y][x].walls["top"]:
                PacMan.pos[1] -= 1
                return "top"
        if key == pygame.K_DOWN:
            if not self._maze[y][x].walls["buttom"]: 
                PacMan.pos[1] += 1
                return "buttom"
    
    def _move_pac_man(self) -> None:
        x, y = PacMan.pos
        direction = PacMan.direction

        if not self._maze[y][x].walls[direction]:
            if direction == "right":
                PacMan.pos[0] += 1
            if direction == "left":
                PacMan.pos[0] -= 1
            if direction == "top":
                PacMan.pos[1] -= 1
            if direction == "buttom":
                PacMan.pos[1] += 1

    def _hundle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                PacMan.direction = self._guid_pacman(event.key)      
        return True

    def _draw(self)-> None:
        self._draw_walls()
        self._draw_42_cells()
        self._draw_pac_man()
        self._move_pac_man()
        pygame.display.flip()
    
    def run(self):

        pygame.init()
        self.window = pygame.display.set_mode(
            (self._heigth * Cell.size + Wall.width,
             self._width * Cell.size + Wall.width)
            )
        running = True

        self._build_maze()
        while running:
            running = self._hundle_events()
            self.window.fill("black")
            self._draw()
            self._clock.tick(60)
        pygame.quit()

            