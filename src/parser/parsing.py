import pygame
<<<<<<< HEAD
=======
from pygame import Surface
from pygame.font import Font
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
from pathlib import Path
from string import ascii_letters, digits
import json
import os


VALID = ascii_letters + digits + " "


class Parser:

<<<<<<< HEAD
    def __init__(self, window):
        pygame.init()
        self.window = window
        self.bg_image = pygame.image.load("images/2ENTERNAME.png").convert()
        self.large_font = pygame.font.Font(None, 180)

    def highscore_parser(self, path, score):
=======
    def __init__(self, window: Surface) -> None:
        pygame.init()
        self.window: Surface = window
        self.bg_image: Surface = pygame.image.load("images/2ENTERNAME.png")\
            .convert()
        self.large_font: Font = pygame.font.Font(None, 180)

    def highscore_parser(self, path: str | Path, score: int) -> None:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        if isinstance(score, int):
            if score >= 100000:
                score == 100000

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

            text_surface = self.large_font.render(name.upper(), False,
<<<<<<< HEAD
                                                (255, 255, 0))
=======
                                                  (255, 255, 0))
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
            self.window.blit(text_surface, (80, 960))
            pygame.display.flip()

        if stop:
            final_name = name.strip() or "PLAYER"
            json_data[final_name] = max(score, json_data.get(final_name, 0))

            highscores = sorted(json_data.items(),
                                key=lambda x: x[1], reverse=True)[:10]

            with open(path, 'w') as file:
                json.dump(dict(highscores), file, indent=4)
