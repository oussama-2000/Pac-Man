from mazegenerator import MazeGenerator
from src.maze import Maze
import json

with open("src/config.json", "r") as config_file:
    config_data = json.load(config_file)

generator = MazeGenerator(
    size=(config_data['width'], config_data['height']),
    perfect=False,
    # seed=config_data['seed']
)


display = Maze(generator._maze, generator._width,
               generator._height, generator._find_short_path())
display.run()
