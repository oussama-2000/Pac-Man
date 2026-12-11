"""High score loading and formatting utilities."""

# import pygame
from pathlib import Path
import json
import os


class HighScores:
    """Load, validate, and format top player high scores from JSON."""

    def highscores_handle(self, path: Path) -> list[tuple[str, int | str]]:
        """Read high scores from a JSON file and return the top ten.

        Args:
            path: Path to the high scores JSON file.

        Returns:
            List of up to 10 ``(player, score)`` tuples sorted descending.
            Scores >= 100000 are truncated to a string with ``...``.

        Raises:
            ValueError: If the file is missing or contains invalid JSON.
        """
        path = Path(path)

        if not path.exists():
            raise ValueError("HighScores File Not Found")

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

            try:
                json_data = json.loads(content) if content.strip() else {}
            except json.JSONDecodeError:
                raise ValueError("Json File is Not Valid")

        raw_list = sorted(json_data.items(),
                          key=lambda x: x[1], reverse=True)[:10]
        results: list[tuple[str, int | str]] = []

        for player, score in raw_list:
            if score < 0:
                continue

            if score >= 100000:
                score = str(score)[:6] + "..."
            results.append((player, score))

        return results
