from mazegenerator import MazeGenerator
from src.maze import Maze


class Level:
    def __init__(self, seed, pac_gums_number, duration):
        self.maze_generator = MazeGenerator(
            size = (16 , 16),
            perfect = False,
            seed = seed
        )
        self._maze = Maze(
            self.maze_generator._maze,
            self.maze_generator._width,
            self.maze_generator._height,
            pac_gums_number,
            duration
        )

        self.state = None

    def start(self):
        state = self._maze.run()
        if state == False:
            self.state = "lost"
        else:
            self.state = "won"



