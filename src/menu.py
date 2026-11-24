import pygame


class MlxGraphics:
    def __init__(self):
        self.width = 1080
        self.height = 1080
        pygame.init()
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("PAC-MAN")
        self.clock = pygame.time.Clock()
        self.regular_font = pygame.font.Font(None, 28)
        self.larger_font = pygame.font.Font(None, 56)

    def clear(self, color: tuple[int, int, int]):
        self.screen.fill(color)

    def draw_background(self):
        self.clear((0, 0, 0))
        background = pygame.image.load("images/background.png").convert()
        self.screen.blit(background, (0, 0))

    def draw_text_centered(self, text, y, color, large=False,) -> None:
        active_font = self.larger_font if large else self.regular_font
        text_surface = active_font.render(text, False, color)
        x = (self.width - text_surface.get_width()) // 2
        self.screen.blit(text_surface, (x, y))

    def present(self, fps: int = 60):
        pygame.display.flip()
        self.clock.tick(fps)

    def poll_events(self):
        return pygame.event.get()

    def destroy(self):
        pygame.quit()


class MainMenu:
    def __init__(self, gfx: MlxGraphics):
        self.gfx = gfx
        self.options = [
            "Start Game",
            "Highscores",
            "Instructions",
            "Quit"
        ]
        self.selected_index = 0
        self.running = True
        self.ins = False

    def handle_events(self):
        for event in self.gfx.poll_events():
            if self.ins is False:
                if event.type == pygame.QUIT:
                    self.running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_UP:
                        self.selected_index = (self.selected_index - 1) % len(self.options)
                    elif event.key == pygame.K_DOWN:
                        self.selected_index = (self.selected_index + 1) % len(self.options)
                    elif event.key == pygame.K_RETURN or event.key == pygame.K_SPACE:
                        if self.selected_index == 3:
                            self.running = False
                        elif self.selected_index == 2:
                            self.ins = True
                            self.gfx.clear((0, 0, 0))
                            instructions = pygame.image.load("images/instructions.png").convert()
                            self.gfx.screen.blit(instructions, (0, 0))
                        elif self.selected_index == 0:
                            # Maze Start Hna
                            pass
                        elif self.selected_index == 1:
                            # HighScores Table
                            self.ins = True
                            self.gfx.clear((0, 0, 0))
                            highscores = pygame.image.load("images/highscores.png").convert()
                            self.gfx.screen.blit(highscores, (0, 0))
                    elif event.key == pygame.K_ESCAPE:
                        self.running = False
            else:
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.ins = False

    def render(self):
        self.gfx.draw_background()
        self.gfx.draw_text_centered("____|   PAC-MAN   |____", 200, (255, 255, 0), large=True)

        for index, option in enumerate(self.options):
            y = 440 + (index * 80)

            if index == self.selected_index:
                color = (255, 255, 0)
                text = f"|-->         {option}         <--|"
            else:
                color = (255, 255, 255)
                text = option

            self.gfx.draw_text_centered(text, y, color)


gfx = MlxGraphics()
menu = MainMenu(gfx=gfx)

while menu.running:
    if menu.ins is False:
        menu.render()
    menu.handle_events()
    gfx.present(60)

gfx.destroy()
