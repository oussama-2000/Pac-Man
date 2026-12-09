"""Maze rendering, entity updates, and gameplay collision logic."""

import pygame
from pygame import Surface
from typing import Any, List
from .pac_man import PacMan
from .cell import Cell
from .wall import Wall
from .ghost import Blue, Red, Pink, Yellow, Ghost
import random
import time

DIRECTIONS = {
    "right": (1, 0),
    "left": (-1, 0),
    "top": (0, -1),
    "bottom": (0, 1),
}


class Maze:
    """Manage maze cells, entities, collectibles, HUD, and interactions."""

    def __init__(self, window: Surface, level: int,
                 maze_grid: List[List[Any]],
                 width: int, heigth: int, pacgums_number: int, duration: int,
                 pac_man_speed: float, ghosts_speed: float) -> None:
        """Initialize the maze board, entities, collectibles, and HUD.

        Args:
            window: Pygame display surface for rendering.
            level: Current level number.
            maze_grid: 2D list of integer wall bitmasks.
            width: Maze width in cells.
            heigth: Maze height in cells.
            pacgums_number: Target count of standard pac-gums to spawn.
            duration: Time limit for the level in seconds.
            pac_man_speed: Pac-Man movement speed in cells per second.
            ghosts_speed: Ghost movement speed in cells per second.
        """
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
        self.GHOSTS: List[Ghost] = [
            Red(self.maze, self.size),
            Blue(self.maze, self.size),
            Pink(self.maze, self.size),
            Yellow(self.maze, self.size)
            ]
        self.DEAD_GHOSTS: List[Ghost] = []

        self.pac_gums_pos: List[List[int]] = []
        self.s_pac_gums_pos: List[List[int]] = []
        self.pac_gum_image = pygame.image.load("images/pacgum.png")
        self.s_pac_gum_image = pygame.image.load("images/super_pacgum.png")
        self.pac_gums_eaten = False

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
        """Convert raw bitmask grid entries into Cell instances."""
        for y in range(self._heigth):
            for x in range(self._width):
                cell = Cell()
                cell.value = self.maze[y][x]
                self.maze[y][x] = cell

    def _define_pac_gums_pos(self) -> None:
        """Randomly place standard pac-gums on valid maze cells."""
        p = 0
        while p <= self.pac_gums_number:
            x = random.randint(0, self._width - 1)
            y = random.randint(0, self._heigth - 1)
            if self.maze[y][x].value == 15 or [x, y] in self.s_pac_gums_pos:
                continue
            self.pac_gums_pos.append([x, y])
            p += 1

    def _define_super_pac_gums_pos(self) -> None:
        """Place super pac-gums in the four corners of the maze."""
        poss = [
            [0, 0],
            [self._heigth - 1, 0],
            [0, self._width - 1],
            [self._width - 1, self._heigth - 1]
        ]
        for pos in poss:
            self.s_pac_gums_pos.append(pos)

    def _draw_walls(self) -> None:
        """Render maze walls and populate wall flags on each cell."""
        for y in range(self._heigth):
            for x in range(self._width):
                cell = self.maze[y][x]

                if cell.value & Wall.top:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size, y * Cell.size)
                    )
                    cell.walls["top"] = True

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

    def _draw_42_cells(self) -> None:
        """Render solid closed cells (bitmask value 15)."""
        for y in range(self._heigth):
            for x in range(self._width):
                pos = (
                    x * Cell.size,
                    y * Cell.size,
                )
                if self.maze[y][x].value == 15:
                    self.window.blit(Cell.image, pos)

    def _draw_pac_man(self) -> None:
        """Draw Pac-Man using its current interpolated position and sprite."""
        pos = (
            self.PACMAN.p_pos[0] * Cell.size + Cell.size / 4,
            self.PACMAN.p_pos[1] * Cell.size + Cell.size / 4,
        )
        self.window.blit(self.PACMAN.images[self.PACMAN.direction], pos)

    def _guid_pacman(self, key: int) -> None:
        """Queue Pac-Man's next movement direction from an arrow key.

        Args:
            key: Pygame key code pressed by the user.
        """
        if key == pygame.K_RIGHT:
            self.PACMAN.next_direction = "right"

        if key == pygame.K_LEFT:
            self.PACMAN.next_direction = "left"

        if key == pygame.K_UP:
            self.PACMAN.next_direction = "top"

        if key == pygame.K_DOWN:
            self.PACMAN.next_direction = "bottom"

    def _draw_ghosts(self) -> None:
        """Render all active ghosts using normal or edible sprites."""
        for ghost in self.GHOSTS:
            pos = (
                ghost.p_pos[0] * Cell.size + Cell.size / 4,
                ghost.p_pos[1] * Cell.size + Cell.size / 4
            )
            if ghost.edible:
                self.window.blit(ghost.edible_image, pos)
            else:
                self.window.blit(ghost.image, pos)

    def _draw_pac_gums(self) -> None:
        """Render all remaining standard pac-gums on the maze."""
        for pac_gum in self.pac_gums_pos:
            x, y = pac_gum
            pos = (
                x * Cell.size + Cell.size / 2,
                y * Cell.size + Cell.size / 2,
            )
            self.window.blit(self.pac_gum_image, pos)

    def _draw_super_pac_gums(self) -> None:
        """Render all remaining super pac-gums on the maze."""
        for s_pac_gum in self.s_pac_gums_pos:
            x, y = s_pac_gum
            pos = (
                x * Cell.size + Cell.size / 4,
                y * Cell.size + Cell.size / 4
            )
            self.window.blit(self.s_pac_gum_image, pos)

    def _draw_hearts(self) -> None:
        """Render remaining player life icons in the bottom HUD."""
        margin: float = 0
        for _ in range(self.PACMAN.hearts):
            pos = (
                margin * Cell.size,
                self._heigth * (Cell.size + 2)
            )
            self.window.blit(self.heart_image, pos)
            margin += 0.5

    def _draw_time(self) -> None:
        """Render elapsed level time against total level duration."""
        spent_time = self.font.render(f"Time: {int(self.spent_time)} / "
                                      f"{self.duration} s", True, (255, 255,
                                                                   255))

        pos = (
            Cell.size * 2,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(spent_time, pos)

    def _draw_score(self) -> None:
        """Render the current player score in the bottom HUD."""
        score = self.font.render(f"Score: {str(self.score)}", True, (255, 255,
                                                                     255))
        pos = (
            Cell.size * 5,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(score, pos)

    def _draw_level(self) -> None:
        """Render the current level indicator in the bottom HUD."""
        level = self.font.render(f"Level: {self.level} / 10", True, (255, 255,
                                                                     255))
        pos = (
            Cell.size * 8,
            self._heigth * (Cell.size + 2)
        )
        self.window.blit(level, pos)

    def hundle_events(self) -> None:
        """Process Pygame quit and keyboard input events for gameplay."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit(0)
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:

                    if self.PACMAN.move:
                        self.PACMAN.move = False
                    else:
                        self.PACMAN.move = True
                else:
                    self.PACMAN.move = True
                    self._guid_pacman(event.key)

    def _draw(self) -> None:
        """Render the maze, entities, collectibles, and HUD elements."""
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

    def _eat(self, type: str, item: Any, points: int) -> None:
        """Remove an eaten collectible or ghost and award points.

        Args:
            type: Category of item (``pac_gum``, ``super_pac_gum``, ``ghost``).
            item: Position list or Ghost instance that was eaten.
            points: Score value to add.
        """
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

    def _run_away(self) -> None:
        """Mark all active ghosts as edible and start their timer."""
        for ghost in self.GHOSTS:
            ghost.edible = True
            ghost.edible_time = time.time()

    def _initialize_poss(self) -> None:
        """Reset Pac-Man and all active ghosts to initial positions."""
        self.PACMAN.initialize_pos()
        for ghost in self.GHOSTS:
            ghost.initialize_pos()

    def _all_pac_gums_eaten(self) -> bool:
        """Return whether all standard and super pac-gums are collected."""
        return not self.pac_gums_pos and not self.s_pac_gums_pos

    def _respawn(self) -> None:
        """Respawn eaten ghosts whose respawn cooldown has elapsed."""
        for ghost in self.DEAD_GHOSTS:
            if ghost.can_respawn(time.time()):
                ghost.eaten = False
                ghost.edible = False
                ghost.initialize_pos()
                self.GHOSTS.append(ghost)
                self.DEAD_GHOSTS.remove(ghost)

    def _move(self, dt: float) -> bool:
        """Update Pac-Man and ghosts for one frame and resolve collisions.

        Args:
            dt: Time delta since the last frame, in seconds.

        Returns:
            False if Pac-Man loses all remaining hearts, True otherwise.
        """
        if not self.PACMAN.move:
            return True

        self.PACMAN.move_pac_man(dt, self.pac_man_speed)

        if self.PACMAN.pos in self.pac_gums_pos:
            self._eat("pac_gum", self.PACMAN.pos, 10)

        if self.PACMAN.pos in self.s_pac_gums_pos:
            self._eat("super_pac_gum", self.PACMAN.pos, 30)
            self._run_away()

        if self._all_pac_gums_eaten():
            self.pac_gums_eaten = True
            return True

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
                        return False  # pacman die

                    self._initialize_poss()

            if not ghost.is_edible(time.time()):
                ghost.edible = False

        self._respawn()

        return True
