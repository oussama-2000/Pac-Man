from mazegenerator import MazeGenerator
from dipslay import Display

generator = MazeGenerator(
    size=(20, 20),
    perfect=False,
    # seed=42
)

generator.generate()
display = Display(generator._maze, generator._width, generator._height)
display.run()


# print(dir(generator))
# exit()
# renderer = PygameRenderer(
#     maze_generator=generator,
#     cell_size=50,
#     margin=0,
#     title="42 Maze"
# )

# renderer.run()