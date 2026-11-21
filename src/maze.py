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
    p_pos = [0, 0] # pixel cordinates
    direction = "top"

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
            PacMan.p_pos[0] * Cell.size + Cell.size / 4,
            PacMan.p_pos[1] * Cell.size + Cell.size / 4,
        )
        self.window.blit(PacMan.pacman_image, pac_pos)

    def _guid_pacman(self, key: int) -> None:
        x, y = PacMan.pos

        if key == pygame.K_RIGHT:
            if not self._maze[y][x].walls["right"]:
                PacMan.direction = "right"
        if key == pygame.K_LEFT:
            if not self._maze[y][x].walls["left"]:
                PacMan.direction = "left"
        if key == pygame.K_UP:
            if not self._maze[y][x].walls["top"]:
                PacMan.direction = "top"
        if key == pygame.K_DOWN:
            if not self._maze[y][x].walls["buttom"]: 
                PacMan.direction = "buttom"

    
    def _move_pac_man(self, dt) -> None:
        
        x, y = PacMan.pos
        direction = PacMan.direction

        target = None
        if direction == "left":
            target = (x - 1, y)
        if direction == "right":
            target = (x + 1, y)
        if direction == "top":
            target = (x, y - 1)
        if direction == "buttom":
            target = (x, y + 1)

        # speed = 3
        # step = speed * dt

        # remaining_x = target[0] - PacMan.p_pos[0]
        # remaining_y = target[1] - PacMan.p_pos[1]

        # distance = abs(remaining_x) + abs(remaining_y)

        # if step >= distance:
        #     PacMan.p_pos = [target[0], target[1]]
        #     PacMan.pos = [target[0], target[1]]
        # else:
        if not self._maze[y][x].walls[direction]:
            if direction == "right":
                PacMan.p_pos[0] += 
            if direction == "left":
                PacMan.p_pos[0] -= 1 * step
            if direction == "top":
                PacMan.p_pos[1] -= 1 * step
            if direction == "buttom":
                PacMan.p_pos[1] += 1 * step
        if PacMan.p_pos == target:
            PacMan.pos[0] += 1

    def _move_pac_man(self, dt) -> None:
        x, y = PacMan.pos
        direction = PacMan.direction

        directions = {
            "right": (1, 0),
            "left": (-1, 0),
            "top": (0, -1),
            "buttom": (0, 1),
        }

        dx, dy = directions[direction]

        if self._maze[y][x].walls[direction]:
            return

        target_x = x + dx
        target_y = y + dy

        speed = 3  # grid cells per second
        step = speed * dt

        remaining_x = target_x - PacMan.p_pos[0]
        remaining_y = target_y - PacMan.p_pos[1]

        distance = abs(remaining_x) + abs(remaining_y)

        if step >= distance:
            PacMan.p_pos = [target_x, target_y]
            PacMan.pos = [target_x, target_y]
        else:
            PacMan.p_pos[0] += dx * step
            PacMan.p_pos[1] += dy * step

    def _hundle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                self._guid_pacman(event.key)      
        return True

    def _draw(self, dt)-> None:
        self._draw_walls()
        self._draw_42_cells()
        self._draw_pac_man()
        self._move_pac_man(dt)
        pygame.display.flip()
    
    def run(self):

        pygame.init()
        self.window = pygame.display.set_mode(
            (self._heigth * Cell.size + Wall.width,
             self._width * Cell.size + Wall.width)
            )
        running = True
        dt = 0
        self._build_maze()
        while running:
            running = self._hundle_events()
            self.window.fill("black")
            self._draw(dt)
            dt = self._clock.tick(60) / 1000
        pygame.quit()

            