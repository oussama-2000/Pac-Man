import pygame

class Display:
    def __init__(self, maze, width, heigth):
        self._maze = maze
        self._width = width
        self._heigth = heigth
        self._cell_size = 40
        self._margin = 10
        self.window = None
        self.clock = pygame.time.Clock()
        
                

    def _draw_cells(self):
        for row in self._maze:
            for column in row:
                if column == 15:
                    print("+", end=" ")
                else:
                    print(".", end=" ")
            print()


    def _draw_maze(self)-> None:

        for y in range(self._heigth):
            for x in range(self._width):
                rect = (
                    x * self._cell_size + self._margin,
                    y * self._cell_size + self._margin,
                    self._cell_size,
                    self._cell_size
                )
                pygame.draw.rect(self.window, "cyan", rect)
        
    def _hundle_events(self) -> bool:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        return True

    def _draw(self)-> None:
        # pacman_image = pygame.image.load("pacman.png")        
        # self.window.blit(pacman_image, (130, 130))
        self._draw_maze()
        pygame.display.flip()
    
    def run(self):

        pygame.init()
        self.window = pygame.display.set_mode(
            (self._heigth * self._cell_size + 2 * self._margin,
             self._width * self._cell_size + 2 * self._margin)
            )
        running = True

        
        while running:
            running = self._hundle_events()
            self.window.fill("black")
            self._draw()
            self.clock.tick(60)
        pygame.quit()

            