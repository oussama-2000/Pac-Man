
import pygame
from typing import Optional, Iterable


class PygameRenderer:
    """Render and interact with a MazeGenerator maze using Pygame."""

    COLORS = {
        "background": (20, 24, 32),
        "floor": (35, 43, 55),
        "walls": (125, 145, 165),
        "entry": (55, 190, 120),
        "exit": (230, 75, 75),
        "player": (255, 205, 65),
        "path": (80, 160, 230),
        "visited": (65, 100, 125),
        "forty_two": (155, 100, 210),
        "text": (230, 235, 240),
    }

    NORTH = 1
    EAST = 2
    SOUTH = 4
    WEST = 8

    def __init__(
        self,
        maze_generator,
        cell_size: int = 35,
        margin: int = 30,
        title: str = "Maze"
    ) -> None:
        """
        Initialize the graphical renderer.

        Args:
            maze_generator: Generated MazeGenerator instance.
            cell_size: Pixel size of each maze cell.
            margin: Space around the maze.
            title: Window title.
        """
        if cell_size < 10:
            raise ValueError("cell_size must be at least 10")

        self.generator = maze_generator
        self.maze = maze_generator.maze

        self.width = len(self.maze[0])
        self.height = len(self.maze)

        self.entry = maze_generator.maze_entry
        self.exit = maze_generator.maze_exit

        self.cell_size = cell_size
        self.margin = margin
        self.title = title

        self.window = None
        self.clock = None

        self.player_pos = self.entry
        self.visited = {self.entry}
        self.show_path = True

        self.forty_two = self._get_42_cells()


    def _get_42_cells(self) -> set:
        """Get the coordinates of the 42 pattern."""
        if self.width < 14 or self.height < 10:
            return set()

        from coordinates import Coordinates

        return set(
            Coordinates.forty_two_cells(self.width, self.height)
        )

    def _cell_rect(self, x: int, y: int) -> pygame.Rect:
        """Return the pixel rectangle of a maze cell."""
        return pygame.Rect(
            self.margin + x * self.cell_size,
            self.margin + y * self.cell_size,
            self.cell_size,
            self.cell_size
        )

    def _draw_cells(
        self,
    ) -> None:
        """Draw cell backgrounds and their contents."""

        for y in range(self.height):
            for x in range(self.width):

                rect = self._cell_rect(x, y)
                color = self.COLORS["floor"]

                if (x, y) in self.forty_two:
                    color = self.COLORS["forty_two"]

                pygame.draw.rect(self.window, color, rect)

                # Cell borders are drawn separately in _draw_walls.

    def _draw_walls(self) -> None:
        """Draw walls according to each cell's bitmask."""

        wall_color = self.COLORS["walls"]
        wall_width = max(2, self.cell_size // 8)

        for y in range(self.height):
            for x in range(self.width):

                cell = self.maze[y][x]
                rect = self._cell_rect(x, y)

                if cell & self.NORTH:
                    pygame.draw.line(
                        self.window, wall_color,
                        rect.topleft, rect.topright, wall_width
                    )

                if cell & self.EAST:
                    pygame.draw.line(
                        self.window, wall_color,
                        rect.topright, rect.bottomright, wall_width
                    )

                if cell & self.SOUTH:
                    pygame.draw.line(
                        self.window, wall_color,
                        rect.bottomleft, rect.bottomright, wall_width
                    )

                if cell & self.WEST:
                    pygame.draw.line(
                        self.window, wall_color,
                        rect.topleft, rect.bottomleft, wall_width
                    )

    def _draw_player(self) -> None:
        """Draw the player as a circle."""

        x, y = self.player_pos
        rect = self._cell_rect(x, y)

        pygame.draw.circle(
            self.window,
            self.COLORS["player"],
            rect.center,
            self.cell_size // 3
        )


    def _move_player(self, direction: str) -> None:
        """Move the player if there is no wall in that direction."""

        moves = {
            "UP": (0, -1, self.NORTH),
            "RIGHT": (1, 0, self.EAST),
            "DOWN": (0, 1, self.SOUTH),
            "LEFT": (-1, 0, self.WEST),
        }

        dx, dy, wall = moves[direction]

        x, y = self.player_pos
        nx, ny = x + dx, y + dy

        if not (0 <= nx < self.width and 0 <= ny < self.height):
            return

        # Check the current cell's wall.
        if self.maze[y][x] & wall:
            return

        self.player_pos = (nx, ny)
        self.visited.add(self.player_pos)

    def _handle_events(self) -> bool:
        """Handle keyboard and window events."""

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:
                    return False

                elif event.key == pygame.K_UP:
                    self._move_player("UP")

                elif event.key == pygame.K_RIGHT:
                    self._move_player("RIGHT")

                elif event.key == pygame.K_DOWN:
                    self._move_player("DOWN")

                elif event.key == pygame.K_LEFT:
                    self._move_player("LEFT")

        return True

    def draw(self) -> None:
        """Draw one frame of the maze."""

        self.window.fill(self.COLORS["background"])

        self._draw_cells()
        self._draw_walls()
        self._draw_player()

        pygame.display.flip()

    def run(self) -> None:
        """Open the Pygame window and start the event loop."""

        pygame.init()

        window_width = self.width * self.cell_size + self.margin * 2
        window_height = self.height * self.cell_size + self.margin * 2

        self.window = pygame.display.set_mode(
            (window_width, window_height)
        )

        pygame.display.set_caption(self.title)

        self.clock = pygame.time.Clock()

        running = True

        while running:
            running = self._handle_events()
            self.draw()
            self.clock.tick(60)

        pygame.quit()
