# import pygame

# pygame.init()

# window = pygame.display.set_mode((800, 800))
# running = True
# image = pygame.image.load("images/cc.png").convert_alpha()
# queen = pygame.transform.scale(image, (100, 100))

# cell_size = 100
# heigth = 8
# width = 8
# clock = pygame.time.Clock()

# # wall_image = pygame.image.load("wall.jpg")
# # ver_wall = pygame.transform.scale(wall_image, (10, 100))
# # hor_wall = pygame.transform.scale(wall_image, (100, 10))

# # while running:
# #     window.blit(ver_wall, (100, 100))
# #     window.blit(hor_wall, (100, 100))
# #     window.blit(ver_wall, (200, 100))
# #     window.blit(hor_wall, (100, 200))
# #     pygame.display.flip()
# #     window.fill("black")
# #     clock.tick(60)


# class Queen:
#     pos = (5, 1)
#     move = False
        

# def draw():

#     for x in range(heigth):
#         for y in range(width):
#             rect = (
#                 x * cell_size, y * cell_size,
#                 cell_size,
#                 cell_size
#             )
#             if y % 2 == 0 and x % 2 == 0 or y % 2 == 1 and x % 2 == 1:
#                 pygame.draw.rect(window, "white", rect)
#             else:
#                 pygame.draw.rect(window, "brown", rect)

#     window.blit(queen, (Queen.pos[0] * cell_size, Queen.pos[1] * cell_size))
                
# while running:
#     window.fill("black")
#     for event in pygame.event.get():
#         if event.type == pygame.MOUSEBUTTONDOWN:
#             e_x, e_y = event.pos
#             event_pos = (e_x // cell_size, e_y // cell_size)
#             if event_pos == Queen.pos:
#                 Queen.move = True

#             if Queen.move:
#                 Queen.pos = event_pos

#     draw()
#     clock.tick(60)

#     pygame.display.flip()

t = (0, 0)
t[0] = 4