import pygame
from pathlib import Path
from string import ascii_letters
import json
import os


VALID = ascii_letters + "_ -"


class Parser:

    def __init__(self):
        pygame.init()
        self.display = pygame.display.set_mode((500, 500))
        pygame.display.set_caption("Highscore parser")

    def highscore_parser(self, path, score):
        path = Path(path)
        name = ""

        if not path.exists():
            print(f"[INFO] Provided File Not Found.\nCreating > {path.as_posix()} < ...")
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

        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    if event.key == pygame.K_RETURN:
                        running = False

                    elif event.key == pygame.K_BACKSPACE:
                        name = name[:-1]

                    elif event.unicode in VALID:
                        name += event.unicode

        try:
            json_data = json.loads(content) if content.strip() else {}
            json_data.update({name: score})
        except json.JSONDecodeError:
            raise ValueError("Json File is Not Valid")

        highscores = sorted(json_data.items(),
                          key=lambda x: x[1], reverse=True)[:10]

        with open(path, 'w') as file:
            json.dump(dict(highscores), file, indent=4)

        pygame.quit()

try:
    parser = Parser()
    parser.highscore_parser("highscores.json", 200000)
except Exception as e:
    print(e)