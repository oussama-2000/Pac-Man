import pygame
from pygame import Surface
from typing import Any, List
from .pac_man import PacMan
from .cell import Cell
from .wall import Wall
<<<<<<< HEAD
from .ghost import Blue, Red, Pink, Yellow
=======
from .ghost import Blue, Red, Pink, Yellow, Ghost
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
import random
import time

DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "bottom": (0, 1),
}


class Maze:

<<<<<<< HEAD
    def __init__(self, window, level: int, maze_grid: List[List[int]], width: int, heigth: int, pacgums_number: int, duration: int, pac_man_speed: float, ghosts_speed: float):
=======
    def __init__(self, window: Surface, level: int,
                 maze_grid: List[List[Any]],
                 width: int, heigth: int, pacgums_number: int, duration: int,
                 pac_man_speed: float, ghosts_speed: float) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        self.window = window
        self.level = level
        self.maze = maze_grid
        self._width = width
        self._heigth = heigth
        self.pac_gums_number = pacgums_number
        self.duration = duration
        self.pac_man_speed = pac_man_speed
        self.ghosts_speed = ghosts_speed
        self.size = (width, heigth)

        self.PACMAN = PacMan(self.maze)
<<<<<<< HEAD
        self.GHOSTS = [
=======
        self.GHOSTS: List[Ghost] = [
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
            Red(self.maze, self.size),
            Blue(self.maze, self.size),
            Pink(self.maze, self.size),
            Yellow(self.maze, self.size)
            ]
<<<<<<< HEAD
        self.DEAD_GHOSTS = []
        
        self.pac_gums_pos = []
        self.s_pac_gums_pos = []
        self.pac_gum_image = pygame.image.load("images/pacgum.png")
        self.s_pac_gum_image = pygame.image.load("images/super_pacgum.png")
        self.pac_gums_eaten = False

        self.score = 0
        self.spent_time = 0
        self.heart_image = pygame.image.load("images/heart.png")

        pygame.font.init()
        self.font = pygame.font.Font(None, 40)
        self._clock = pygame.time.Clock()

        self._build_maze()
        self._define_super_pac_gums_pos()
        self._define_pac_gums_pos()

=======
        self.DEAD_GHOSTS: List[Ghost] = []

        self.pac_gums_pos: List[List[int]] = []
        self.s_pac_gums_pos: List[List[int]] = []
        self.pac_gum_image = pygame.image.load("images/pacgum.png")
        self.s_pac_gum_image = pygame.image.load("images/super_pacgum.png")
        self.pac_gums_eaten = False
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        self.score = 0
        self.spent_time: float = 0
        self.heart_image = pygame.image.load("images/heart.png")

        pygame.font.init()
        self.font = pygame.font.Font(None, 40)
        self._clock = pygame.time.Clock()

        self._build_maze()
        self._define_super_pac_gums_pos()
        self._define_pac_gums_pos()

    def _build_maze(self) -> None:
        for y in range(self._heigth):
            for x in range(self._width):
                cell = Cell()
                cell.value = self.maze[y][x]
                self.maze[y][x] = cell

<<<<<<< HEAD
    def _define_pac_gums_pos(self):
=======
    def _define_pac_gums_pos(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        p = 0
        while p <= self.pac_gums_number:
            x = random.randint(0, self._width - 1)
            y = random.randint(0, self._heigth - 1)
            if self.maze[y][x].value == 15 or [x, y] in self.s_pac_gums_pos:
                continue
            self.pac_gums_pos.append([x, y])
            p += 1

<<<<<<< HEAD
    def _define_super_pac_gums_pos(self):
=======
    def _define_super_pac_gums_pos(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        poss = [
            [0, 0],
            [self._heigth - 1, 0],
            [0, self._width - 1],
            [self._width - 1, self._heigth - 1]
        ]
        for pos in poss:
            self.s_pac_gums_pos.append(pos)
<<<<<<< HEAD
        
    def _draw_walls(self):
=======

    def _draw_walls(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        for y in range(self._heigth):
            for x in range(self._width):
                cell = self.maze[y][x]

                if cell.value & Wall.top:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size, y * Cell.size)
                    )
                    cell.walls["top"] = True
<<<<<<< HEAD
                    
=======

>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
                if cell.value & Wall.left:
                    self.window.blit(
                        Wall.ver_wall,
                        (x * Cell.size, y * Cell.size)
                    )
                    cell.walls["left"] = True

                if cell.value & Wall.right:
                    self.window.blit(
                        Wall.ver_wall,
                        ((x + 1) * Cell.size, y * Cell.size)
                    )
                    cell.walls["right"] = True

                if cell.value & Wall.bottom:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size, (y + 1) * Cell.size)
                    )
                    cell.walls["bottom"] = True
<<<<<<< HEAD
        
    def _draw_42_cells(self)-> None:
=======

    def _draw_42_cells(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        for y in range(self._heigth):
            for x in range(self._width):
                pos = (
                    x * Cell.size,
                    y * Cell.size,
                )
                if self.maze[y][x].value == 15:
<<<<<<< HEAD
                    self.window.blit(Cell.image, pos)     

    def _draw_pac_man(self):
=======
                    self.window.blit(Cell.image, pos)

    def _draw_pac_man(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        pos = (
            self.PACMAN.p_pos[0] * Cell.size + Cell.size / 4,
            self.PACMAN.p_pos[1] * Cell.size + Cell.size / 4,
        )
        self.window.blit(self.PACMAN.images[self.PACMAN.direction], pos)

    def _guid_pacman(self, key: int) -> None:

        if key == pygame.K_RIGHT:
            self.PACMAN.next_direction = "right"

        if key == pygame.K_LEFT:
            self.PACMAN.next_direction = "left"

        if key == pygame.K_UP:
            self.PACMAN.next_direction = "top"

        if key == pygame.K_DOWN:
            self.PACMAN.next_direction = "bottom"
<<<<<<< HEAD
=======

    def _draw_ghosts(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        for ghost in self.GHOSTS:
            pos = (
<<<<<<< HEAD
                ghost.p_pos[0] * Cell.size +  Cell.size / 4,
                ghost.p_pos[1] * Cell.size +  Cell.size / 4
=======
                ghost.p_pos[0] * Cell.size + Cell.size / 4,
                ghost.p_pos[1] * Cell.size + Cell.size / 4
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
            )
            if ghost.edible:
                self.window.blit(ghost.edible_image, pos)
            else:
                self.window.blit(ghost.image, pos)

    def _draw_pac_gums(self) -> None:

        for pac_gum in self.pac_gums_pos:
            x, y = pac_gum
            pos = (
                x * Cell.size + Cell.size / 2,
                y * Cell.size + Cell.size / 2,
            )
            self.window.blit(self.pac_gum_image, pos)

    def _draw_super_pac_gums(self) -> None:
        for s_pac_gum in self.s_pac_gums_pos:
            x, y = s_pac_gum
            pos = (
                x * Cell.size + Cell.size / 4,
                y * Cell.size + Cell.size / 4
            )
            self.window.blit(self.s_pac_gum_image, pos)

<<<<<<< HEAD
    def _draw_hearts(self):
        margin = 0
        for _ in range(self.PACMAN.hearts):
            pos = (
                margin * Cell.size,
                self._heigth * (Cell.size + 2) 
=======
    def _draw_hearts(self) -> None:
        margin: float = 0
        for _ in range(self.PACMAN.hearts):
            pos = (
                margin * Cell.size,
                self._heigth * (Cell.size + 2)
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
            )
            self.window.blit(self.heart_image, pos)
            margin += 0.5

<<<<<<< HEAD
    def _draw_time(self):
            spent_time = self.font.render(f"Time: {int(self.spent_time)} / {self.duration} s", True, (255, 255, 255))

            pos = (
                Cell.size * 2,
                self._heigth * (Cell.size + 2) 
            )
            self.window.blit(spent_time, pos)

    def _draw_score(self):
        score = self.font.render(f"Score: {str(self.score)}", True, (255, 255, 255))
=======
    def _draw_time(self) -> None:
        spent_time = self.font.render(f"Time: {int(self.spent_time)} / "
                                      f"{self.duration} s", True, (255, 255,
                                                                   255))

        pos = (
            Cell.size * 2,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(spent_time, pos)

    def _draw_score(self) -> None:
        score = self.font.render(f"Score: {str(self.score)}", True, (255, 255,
                                                                     255))
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        pos = (
            Cell.size * 5,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(score, pos)

<<<<<<< HEAD
    def _draw_level(self):
        level = self.font.render(f"Level: {self.level} / 10", True, (255, 255, 255))
=======
    def _draw_level(self) -> None:
        level = self.font.render(f"Level: {self.level} / 10", True, (255, 255,
                                                                     255))
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        pos = (
            Cell.size * 8,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(level, pos)

<<<<<<< HEAD
    def hundle_events(self) -> bool:
=======
    def hundle_events(self) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
<<<<<<< HEAD
                    
                    if self.PACMAN.move:
                        self.PACMAN.move = False
                    else:
                        self.PACMAN.move = True
                else:
                    self.PACMAN.move = True
                    self._guid_pacman(event.key)      
=======
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

                    if self.PACMAN.move:
                        self.PACMAN.move = False
                    else:
                        self.PACMAN.move = True
                else:
                    self.PACMAN.move = True
                    self._guid_pacman(event.key)

    def _draw(self) -> None:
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

<<<<<<< HEAD
    def _eat(self, type: str, item: tuple, points: int):
=======
    def _eat(self, type: str, item: Any, points: int) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        if type == "pac_gum":
            self.pac_gums_pos.remove(item)
            self.score += points
        if type == "super_pac_gum":
            self.s_pac_gums_pos.remove(item)
            self.score += points
        if type == "ghost":
            self.GHOSTS.remove(item)
            self.DEAD_GHOSTS.append(item)
            self.score += points

<<<<<<< HEAD
    def  _run_away(self):
        for ghost in self.GHOSTS:
            ghost.edible = True
            ghost.edible_time = time.time()

    def _initialize_poss(self) -> None:
        self.PACMAN.initialize_pos()
        for ghost in self.GHOSTS:
            ghost.initialize_pos()

    def _all_pac_gums_eaten(self):
        return not self.pac_gums_pos and not self.s_pac_gums_pos

    def _respawn(self):
        for ghost in self.DEAD_GHOSTS:
            if ghost.can_respawn(time.time()):
                ghost.eaten = False
                ghost.edible = False
                ghost.initialize_pos()
                self.GHOSTS.append(ghost)
                self.DEAD_GHOSTS.remove(ghost)
=======
    def _run_away(self) -> None:
        for ghost in self.GHOSTS:
            ghost.edible = True
            ghost.edible_time = time.time()
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

    def _initialize_poss(self) -> None:
        self.PACMAN.initialize_pos()
        for ghost in self.GHOSTS:
            ghost.initialize_pos()

<<<<<<< HEAD
    def _move(self, dt) -> bool:
        if not self.PACMAN.move:
            return True
        
        self.PACMAN.move_pac_man(dt, self.pac_man_speed)

        if self.PACMAN.pos in self.pac_gums_pos:
            self._eat("pac_gum", self.PACMAN.pos, 10)

=======
    def _all_pac_gums_eaten(self) -> bool:
        return not self.pac_gums_pos and not self.s_pac_gums_pos

    def _respawn(self) -> None:
        for ghost in self.DEAD_GHOSTS:
            if ghost.can_respawn(time.time()):
                ghost.eaten = False
                ghost.edible = False
                ghost.initialize_pos()
                self.GHOSTS.append(ghost)
                self.DEAD_GHOSTS.remove(ghost)

    def _move(self, dt: float) -> bool:
        if not self.PACMAN.move:
            return True

        self.PACMAN.move_pac_man(dt, self.pac_man_speed)

        if self.PACMAN.pos in self.pac_gums_pos:
            self._eat("pac_gum", self.PACMAN.pos, 10)

>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        if self.PACMAN.pos in self.s_pac_gums_pos:
            self._eat("super_pac_gum", self.PACMAN.pos, 30)
            self._run_away()

        if self._all_pac_gums_eaten():
            self.pac_gums_eaten = True
            return True
<<<<<<< HEAD
        
=======

>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
        for ghost in self.GHOSTS:
            if isinstance(ghost, Red):
                ghost.move_ghost(dt, self.ghosts_speed, self.PACMAN.pos)
            else:
                ghost.move_ghost(dt, self.ghosts_speed)

            if ghost.pos == self.PACMAN.pos:
                if ghost.edible:
                    self._eat("ghost", ghost, 70)
                    ghost.eaten = True
                    ghost.time_to_respawn = time.time()
                else:
                    self.PACMAN.hearts -= 1
                    if not self.PACMAN.hearts:
<<<<<<< HEAD
                        return False # pacman die
=======
                        return False  # pacman die
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

                    self._initialize_poss()

            if not ghost.is_edible(time.time()):
                ghost.edible = False

        self._respawn()

        return True
<<<<<<< HEAD
            
=======
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
