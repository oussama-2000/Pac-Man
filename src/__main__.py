from mazegenerator import MazeGenerator
from src.maze import Maze

generator = MazeGenerator(
    size=(20, 20),
    perfect=False,
    seed=42
)

generator.generate()
display = Maze(generator._maze, generator._width, generator._height)
display.run()

