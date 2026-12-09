import pygame
from pygame import Surface
<<<<<<< HEAD
=======
from pygame.event import Event
from pygame.time import Clock
from pygame.font import Font
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
from src.highscores import HighScores
from .game import Game
from .cell import Cell
from .wall import Wall
from .parser.parsing import Parser
<<<<<<< HEAD

class MlxGraphics:
    def __init__(self):
        self.width: int = 16 * Cell.size + Wall.width
        self.height: int = 16 * Cell.size + Wall.width + 100
        pygame.init()
        self.screen: Surface = pygame.display.set_mode(
            (self.width, self.height)
        )
        pygame.display.set_caption("PAC-MAN")
        self.clock = pygame.time.Clock()
        self.regular_font = pygame.font.Font(None, 28)
        self.larger_font = pygame.font.Font(None, 70)

    def clear(self, color: tuple[int, int, int]):
        self.screen.fill(color)

    def show_image(self, path: str):
        self.clear((0, 0, 0))
        image = pygame.image.load(path).convert()
        self.screen.blit(image, (0, 0))

    def draw_background(self):
        self.show_image("images/main.png")

    def draw_text_centered(self, text: str, y: int,
                           color: tuple[int, int, int], x,
                           large=False) -> None:
        active_font = self.larger_font if large else self.regular_font
        text_surface = active_font.render(text, False, color)
        if x < 0:
            x = (self.width - text_surface.get_width()) // 2
        self.screen.blit(text_surface, (x, y))

    def present(self, fps: int = 60) -> float:
        pygame.display.flip()
        return self.clock.tick(fps) /1000

    def poll_events(self):
        return pygame.event.get()

    def destroy(self):
        pygame.quit()


class MainMenu:
    def __init__(self, gfx: MlxGraphics):
        self.gfx = gfx
        self.highscore = HighScores()
        
        self.parser = Parser(self.gfx.screen)
        self.options = [
            "Start Game",
            "Highscores",
            "Instructions",
            "Quit"
        ]
        self.selected_index = 0
        self.running = True
        self.state = "MENU"

    def highscores_list(self, path: str):
        return self.highscore.highscores_handle(path)

    def handle_events(self):

        if self.state in ["GAME", "HIGHSCORES"]:
            return

        for event in self.gfx.poll_events():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    self._handle_menu_key(event.key)
                elif self.state == "SUBSCREEN":
                    self._handle_subscreen_key(event.key)

    def _handle_menu_key(self, key: int):
        if key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(self.options)
        elif key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(self.options)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            self._select_option()
        elif key == pygame.K_ESCAPE:
            self.running = False

    def _select_option(self):
        if self.selected_index == 3:
            self.running = False

        elif self.selected_index == 2:
            self.state = "SUBSCREEN"
            self.gfx.show_image("images/instructions.png")

        elif self.selected_index == 0:
            self.state = "GAME"

        elif self.selected_index == 1:
            self.state = "SUBSCREEN"
            self.gfx.show_image("images/highscores.png")
            results = self.highscores_list("highscores.json")

            for index, (player, score) in enumerate(results):
                y = 335 + (index * 95)
                if index in (0, 1, 2):
                    color = (255, 255, 0)
                else:
                    color = (255, 255, 255)
                spaces = " " * 50
                score_text = f"{spaces}{score}"
                self.gfx.draw_text_centered(player, y, color,
                                            large=True, x=-1)
                self.gfx.draw_text_centered(score_text, y, color,
                                            large=True, x=-1)

    def _handle_subscreen_key(self, key: int):
        if key == pygame.K_ESCAPE or key == pygame.K_BACKSPACE:
            self.state = "MENU"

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

            self.gfx.draw_text_centered(text, y, color, large=False, x=-1)


gfx = MlxGraphics()
menu = MainMenu(gfx=gfx)
dt = 0.0
game = Game(menu.gfx.screen)

while menu.running:
    if menu.state == "MENU":
        menu.render()
        menu.handle_events()

    elif menu.state == "SUBSCREEN":
        menu.handle_events()

    elif menu.state == "GAME":
        game_info = game.play(dt)
        game_state, game_score = game_info

        if game_state in ["successed", "failed"]:
            menu.state = "HIGHSCORES"

    if menu.state == "HIGHSCORES":
        menu.parser.highscore_parser(
            "highscores.json", game_score
            )

        menu.state = "MENU"
        menu.selected_index = 0
        game = Game(menu.gfx.screen)

    dt = gfx.present(60)

gfx.destroy()
=======
from typing import List, Any
from pathlib import Path


class MlxGraphics:
    def __init__(self) -> None:
        self.width: int = 16 * Cell.size + Wall.width
        self.height: int = 16 * Cell.size + Wall.width + 100
        pygame.init()
        self.screen: Surface = pygame.display.set_mode(
            (self.width, self.height)
        )
        pygame.display.set_caption("PAC-MAN")
        self.clock: Clock = pygame.time.Clock()
        self.regular_font: Font = pygame.font.Font(None, 28)
        self.larger_font: Font = pygame.font.Font(None, 70)
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

    def clear(self, color: tuple[int, int, int]) -> None:
        self.screen.fill(color)

    def show_image(self, path: str) -> None:
        self.clear((0, 0, 0))
        image = pygame.image.load(path).convert()
        self.screen.blit(image, (0, 0))

    def draw_background(self) -> None:
        self.show_image("images/main.png")

    def draw_text_centered(self, text: str, y: int,
                           color: tuple[int, int, int], x: int,
                           large: bool = False) -> None:
        active_font = self.larger_font if large else self.regular_font
        text_surface = active_font.render(text, False, color)
        if x < 0:
            x = (self.width - text_surface.get_width()) // 2
        self.screen.blit(text_surface, (x, y))

    def present(self, fps: int = 60) -> int | Any:
        pygame.display.flip()
        return self.clock.tick(fps) / 1000

    def poll_events(self) -> List[Event] | Any:
        return pygame.event.get()

    def destroy(self) -> None:
        pygame.quit()


class MainMenu:
    def __init__(self, gfx: MlxGraphics) -> None:
        self.gfx: MlxGraphics = gfx
        self.highscore: HighScores = HighScores()

        self.parser: Parser = Parser(self.gfx.screen)
        self.options: List[str] = [
            "Start Game",
            "Highscores",
            "Instructions",
            "Quit"
        ]
        self.selected_index: int = 0
        self.running: bool = True
        self.state: str = "MENU"

    def highscores_list(self, path: Path) -> List[tuple[str, int | str]]:
        return self.highscore.highscores_handle(path)

    def handle_events(self) -> None:

        if self.state in ["GAME", "HIGHSCORES"]:
            return

        for event in self.gfx.poll_events():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if self.state == "MENU":
                    self._handle_menu_key(event.key)
                elif self.state == "SUBSCREEN":
                    self._handle_subscreen_key(event.key)

    def _handle_menu_key(self, key: int) -> None:
        if key == pygame.K_UP:
            self.selected_index = (self.selected_index - 1) % len(self.options)
        elif key == pygame.K_DOWN:
            self.selected_index = (self.selected_index + 1) % len(self.options)
        elif key == pygame.K_RETURN or key == pygame.K_SPACE:
            self._select_option()
        elif key == pygame.K_ESCAPE:
            self.running = False

    def _select_option(self) -> None:
        if self.selected_index == 3:
            self.running = False

        elif self.selected_index == 2:
            self.state = "SUBSCREEN"
            self.gfx.show_image("images/instructions.png")

        elif self.selected_index == 0:
            self.state = "GAME"

        elif self.selected_index == 1:
            self.state = "SUBSCREEN"
            self.gfx.show_image("images/highscores.png")
            results = self.highscores_list(Path("highscores.json"))

            for index, (player, score) in enumerate(results):
                y = 335 + (index * 95)
                if index in (0, 1, 2):
                    color = (255, 255, 0)
                else:
                    color = (255, 255, 255)
                spaces = " " * 50
                score_text = f"{spaces}{score}"
                self.gfx.draw_text_centered(player, y, color,
                                            large=True, x=-1)
                self.gfx.draw_text_centered(score_text, y, color,
                                            large=True, x=-1)

    def _handle_subscreen_key(self, key: int) -> None:
        if key == pygame.K_ESCAPE or key == pygame.K_BACKSPACE:
            self.state = "MENU"

    def render(self) -> None:
        self.gfx.draw_background()
        self._render_options()

    def _render_options(self) -> None:
        for index, option in enumerate(self.options):
            y = 500 + (index * 80)

            if index == self.selected_index:
                color = (255, 255, 0)
                text = f">>>       {option}       <<<"
            else:
                color = (255, 255, 255)
                text = option

            self.gfx.draw_text_centered(text, y, color, large=False, x=-1)


gfx = MlxGraphics()
menu = MainMenu(gfx=gfx)
dt = 0.0
game = Game(menu.gfx.screen)

while menu.running:
    if menu.state == "MENU":
        menu.render()
        menu.handle_events()

    elif menu.state == "SUBSCREEN":
        menu.handle_events()

    elif menu.state == "GAME":
        game_info = game.play(dt)
        game_state, game_score = game_info

        if game_state in ["successed", "failed"]:
            menu.state = "HIGHSCORES"

    if menu.state == "HIGHSCORES":
        menu.parser.highscore_parser(
            "highscores.json", game_score
            )

        menu.state = "MENU"
        menu.selected_index = 0
        game = Game(menu.gfx.screen)

    dt = gfx.present(60)

gfx.destroy()
