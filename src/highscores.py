# import pygame
from pathlib import Path
import json
import os


class HighScores:

    def highscores_handle(self, path: Path) -> list[tuple[str, int]]:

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
        results = []

        for player, score in raw_list:
            if score >= 100000:
                score = 100000
            if len(player) <= 3:
                player = player + " | PAC-MAN"
            results.append((player, score))

        return results
