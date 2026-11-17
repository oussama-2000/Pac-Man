import pygame

pygame.init()

window = pygame.display.set_mode((800, 800))
running = True
image = pygame.image.load("cc.png").convert_alpha()
qween = pygame.transform.scale(image, (100, 100))

cell_size = 100
heigth = 8
width = 8
def draw():

    for x in range(heigth):
        for y in range(width):
            rect = (
                x * cell_size, y * cell_size,
                cell_size,
                cell_size
            )
            if y % 2 == 0 and x % 2 == 0 or y % 2 == 1 and x % 2 == 1:
                pygame.draw.rect(window, "white", rect)
            else:
                pygame.draw.rect(window, "brown", rect)
    window.blit(qween, (2 * cell_size, 1 * cell_size))
                
while running:
    window.fill("black")
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            e_x, e_y = event.pos
            print(int(e_x / cell_size))
            print(int(e_y / cell_size))
    draw()
    pygame.display.flip()

