"""Player name entry screen and high score JSON persistence."""

import pygame
from pygame import Surface
from pygame.font import Font
from pathlib import Path
from string import ascii_letters, digits
import json
import os


VALID = ascii_letters + digits + " "


class Parser:
    """Handle interactive player name input and save high scores."""

    def __init__(self, window: Surface) -> None:
        """Initialize the name entry background and font on the window.

        Args:
            window: Pygame display surface for rendering the input screen.
        """
        pygame.init()
        self.window: Surface = window
        self.bg_image: Surface = pygame.image.load("images/2ENTERNAME.png")\
            .convert()
        self.large_font: Font = pygame.font.Font(None, 180)

    def highscore_parser(self, path: str | Path, score: int) -> None:
        """Prompt for a player name and record the score in a JSON file.

        Args:
            path: Path to the high scores JSON file.
            score: Final score achieved by the player.

        Raises:
            ValueError: If the target file contains invalid JSON.
        """
        path = Path(path)
        name = ""

        if not path.exists():
            print(f"[INFO] Provided File Not Found.\nCreating > "
                  f"{path.as_posix()} < ...")
            path.touch()

        try:
            with open(path, 'r') as file:
                content = file.read()

                try:
                    json_data = json.loads(content) if content.strip() else {}
                except json.JSONDecodeError:
                    raise ValueError("Json File is Not Valid")

        except PermissionError:
            print("[INFO] The File Has No Permissions ...\nPermissions Given")

            os.chmod(path, 0o777)

            with open(path, 'r') as file:
                content = file.read()
        self.window.fill((0, 0, 0))
        self.window.blit(self.bg_image, (0, 0))
        running = True
        stop = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    stop = False
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        stop = False
                        running = False
                    if event.key == pygame.K_RETURN:
                        if len(name) <= 3:
                            continue
                        running = False
                    elif event.key == pygame.K_BACKSPACE:
                        name = name[:-1]
                    elif event.unicode and event.unicode in VALID \
                            and len(name) < 10:
                        name += event.unicode

            self.window.blit(self.bg_image, (0, 0))
            text_surface = self.large_font.render(name.upper(), False,
                                                  (255, 255, 0))
            self.window.blit(text_surface, (80, 960))
            pygame.display.flip()

        if stop:
            final_name = name.strip() or "PLAYER"
            json_data[final_name] = max(score, json_data.get(final_name, 0))

            highscores = sorted(json_data.items(),
                                key=lambda x: x[1], reverse=True)[:10]

            with open(path, 'w') as file:
                json.dump(dict(highscores), file, indent=4)
