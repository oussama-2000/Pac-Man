import pygame

class Cell:
    size = 80
    _image = pygame.image.load("images/wall.jpg")
    cell_image = pygame.transform.scale(_image, (size - 5, size - 5))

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

class Ghost:
    _red_image = pygame.image.load("images/red_ghost.png")
    red_ghost_image = pygame.transform.scale(_red_image, (Cell.size - 30, Cell.size - 30))

    _blue_image = pygame.image.load("images/blue_ghost.png")
    blue_ghost_image = pygame.transform.scale(_blue_image, (Cell.size - 30, Cell.size - 30))


class Maze:

    def __init__(self, maze, width, heigth):
        self._maze = maze
        self._width = width
        self._heigth = heigth
        self._window = None
        self._clock = pygame.time.Clock()
        
                

    def _draw_walls(self):
        for y in range(self._heigth):
            for x in range(self._width):
                cell = self._maze[y][x]

                if cell & Wall.north:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size, y * Cell.size)
                    )
                    
                if cell & Wall.west:
                    self.window.blit(
                        Wall.ver_wall,
                        (x * Cell.size, y * Cell.size)
                    )

                if cell & Wall.east:
                    self.window.blit(
                        Wall.ver_wall,
                        ((x + 1) * Cell.size , y * Cell.size)
                    )

                if cell & Wall.sougth:
                    self.window.blit(
                        Wall.hor_wall,
                        (x * Cell.size ,( y + 1) * Cell.size)
                    )

    def _draw_42_cells(self)-> None:

        for y in range(self._heigth):
            for x in range(self._width):
                rect =(
                    x * Cell.size,
                    y * Cell.size,
                    Cell.size,
                    Cell.size
                )
                if self._maze[y][x] == 15:
                    self.window.blit(Cell.cell_image, rect)
                pac_rect = pygame.Rect(
                    0 * Cell.size,
                    0 * Cell.size,
                    Cell.size,
                    Cell.size
                )
                red_ghost_rec = pygame.Rect(
                    7 * Cell.size,
                    1 * Cell.size,
                    Cell.size,
                    Cell.size
                )
                blue_ghost_rec = pygame.Rect(
                    3 * Cell.size,
                    3 * Cell.size,
                    Cell.size,
                    Cell.size
                )
                self.window.blit(PacMan.pacman_image, pac_rect.center)
                self.window.blit(Ghost.red_ghost_image, red_ghost_rec.center)
                self.window.blit(Ghost.blue_ghost_image, blue_ghost_rec.center)
        
    def _hundle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True

    def _draw(self)-> None:
        self._draw_42_cells()
        self._draw_walls()
        pygame.display.flip()
    
    def run(self):

        pygame.init()
        self.window = pygame.display.set_mode(
            (self._heigth * Cell.size + Wall.width,
             self._width * Cell.size + Wall.width)
            )
        running = True

        
        while running:
            running = self._hundle_events()
            self.window.fill("black")
            self._draw()
            self._clock.tick(60)
        pygame.quit()

            