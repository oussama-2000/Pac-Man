import pygame
from pathlib import Path
from string import ascii_letters, digits
import json
import os


VALID = ascii_letters + digits + " "


class Parser:

    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((1292, 1392))
        pygame.display.set_caption("Highscore parser")
        self.bg_image = pygame.image.load("images/2ENTERNAME.png").convert()
        self.large_font = pygame.font.Font(None, 180)

    def highscore_parser(self, path, score):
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

            self.display.blit(self.bg_image, (0, 0))
            text_surface = self.large_font.render(name.upper(), False,
                                                  (255, 255, 0))
            self.display.blit(text_surface, (80, 960))
            pygame.display.flip()

        if stop:
            final_name = name.strip() or "PLAYER"
            json_data[final_name] = max(score, json_data.get(final_name, 0))

            highscores = sorted(json_data.items(),
                                key=lambda x: x[1], reverse=True)[:10]

            with open(path, 'w') as file:
                json.dump(dict(highscores), file, indent=4)
        else:
            pass

        pygame.quit()


try:
    parser = Parser()
    parser.highscore_parser("highscores.json", 10000000)
except Exception as e:
    print(e)
