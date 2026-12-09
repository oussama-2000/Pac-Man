# import pygame
from pathlib import Path
import json
import os


class HighScores:

<<<<<<< HEAD
    def highscores_handle(self, path: Path) -> list[tuple[str, int]]:
=======
    def highscores_handle(self, path: Path) -> list[tuple[str, int | str]]:
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        path = Path(path)

        if not path.exists():
            raise ValueError("HighScores File Not Found")

        try:
            with open(path, 'r') as file:
                content = file.read()

            try:
                json_data = json.loads(content)
            except json.JSONDecodeError:
                raise ValueError("Json File is Not Valid")

        except PermissionError:
            print("[INFO] The File Has No Permissions ...\nPermissions Given")

            os.chmod(path, 0o777)

            with open(path, 'r') as file:
                content = file.read()

            try:
                json_data = dict(json.loads(content))
            except json.JSONDecodeError:
                raise ValueError("Json File is Not Valid")

        raw_list = sorted(json_data.items(),
                          key=lambda x: x[1], reverse=True)[:10]
<<<<<<< HEAD
        results = []
=======
        results: list[tuple[str, int | str]] = []
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42

        for player, score in raw_list:
            if score >= 100000:
                score = str(score)[:6] + "..."
            results.append((player, score))

        return results
<<<<<<< HEAD

    
=======
>>>>>>> f69cb507d8a8c7bca101c4cc57fcbbf251b5bf42
