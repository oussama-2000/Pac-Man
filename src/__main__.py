
# from src.game import Game
# import pygame

# pygame.init()
# clock = pygame.time.Clock()
# game = Game()

# option = "game"


# dt = 0
# while True:


#     if not game.play(dt):
#         break

#     pygame.display.flip()
    
#     dt = clock.tick(60) / 1000



# pygame.quit()


import pygame
from pygame import Surface
from src.game import Game
from .cell import Cell
from .wall import Wall

class MlxGraphics:
    def __init__(self):
        self.width: int = 16 
        self.height: int = 16
        pygame.init()
        self.screen: Surface = pygame.display.set_mode(
            (self.width * Cell.size + Wall.width,
             self.height * Cell.size + Wall.width + 100)
            )
        pygame.display.set_caption("PAC-MAN")
        self.clock = pygame.time.Clock()
        self.regular_font = pygame.font.Font(None, 28)
        self.larger_font = pygame.font.Font(None, 56)

    def clear(self, color: tuple[int, int, int]):
        self.screen.fill(color)

    def show_image(self, path: str):
        self.clear((0, 0, 0))
        image = pygame.image.load(path).convert()
        self.screen.blit(image, (0, 0))

    def draw_background(self):
        self.show_image("images/main.png")

    def draw_text_centered(self, text: str, y: int,
                           color: tuple[int, int, int], large=False) -> None:

        active_font = self.larger_font if large else self.regular_font
        text_surface = active_font.render(text, False, color)
        x = (self.width - text_surface.get_width()) // 2
        self.screen.blit(text_surface, (x, y))

    def present(self, fps: int = 60):
        pygame.display.flip()
        return self.clock.tick(fps) / 1000

    def pull_events(self):
        return pygame.event.get()

    def destroy(self):
        pygame.quit()


class MainMenu:
    def __init__(self, gfx: MlxGraphics):
        self.gfx = gfx
        # self.highscore = HighScores()
        self.game = Game(self.gfx.screen)
        self.options = [
            "Start Game",
            "Highscores",
            "Instructions",
            "Quit"
        ]
        self.selected_index = 0
        self.running = True
        self.ins = False


    def highscores_list(self, path: str):
        return self.highscore.highscores_handle(path)

    def handle_events(self, dt):
        for event in self.gfx.pull_events():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.ins is False:
                    self._handle_menu_key(event.key, dt)
                else:
                    self._handle_subscreen_key(event.key)

    def _handle_menu_key(self, key: int, dt):
        if key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(self.options)
        elif key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(self.options)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            self._select_option(dt)
        elif key == pygame.K_ESCAPE:
            self.running = False

    def _select_option(self, dt):
        if self.selected_index == 3:
            self.running = False

        elif self.selected_index == 2:
            self.ins = True
            self.gfx.show_image("images/instructions.png")

        elif self.selected_index == 0:
            self.ins = True
            # self.gfx.show_image("images/start_game.png")
            # display = Maze(self.gfx.generator.maze,
            #                self.gfx.generator._width,
            #                self.gfx.generator._height)
            # if display.splinta is False:
            #     display.run()
            # else:
            #     self.ins = False
            self.game.play(dt)

        elif self.selected_index == 1:
            self.ins = True
            self.gfx.show_image("images/highscores.png")
            # results = self.highscores_list("highscores.json")

            # for index, (player, score) in enumerate(results):
            #     y = 230 + (index * 80)
            #     if index == 0 or index == 1 or index == 2:
            #         color = (255, 255, 0)
            #     else:
            #         color = (255, 255, 255)
            #     spaces = " " * 50
            #     score = f"{spaces}{score}"
            #     self.gfx.draw_text_centered(player, y, color, large=True)
            #     self.gfx.draw_text_centered(score, y, color, large=True)

    def _handle_subscreen_key(self, key: int):
        if key == pygame.K_ESCAPE or key == pygame.K_BACKSPACE:
            self.ins = False

    def render(self):
        self.gfx.draw_background()
        self._render_options()

    def _render_options(self):
        for index, option in enumerate(self.options):
            y = 500 + (index * 80)

            if index == self.selected_index:
                color = (255, 255, 0)
                text = f">>>       {option}       <<<"
            else:
                color = (255, 255, 255)
                text = option

            self.gfx.draw_text_centered(text, y, color, large=False)


gfx = MlxGraphics()
menu = MainMenu(gfx=gfx)
dt = 0
try:
    while menu.running:
        if menu.ins is False:
            menu.render()
        menu.handle_events(dt)
        dt = gfx.present(60)

    gfx.destroy()
except Exception as e:
    print(e)