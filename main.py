
import pygame

pygame.init()

window_size = (640, 480)
screen = pygame.display.set_mode(window_size)
pygame.display.set_caption("My first game screen")

WHITE = (255, 255, 255)

rect_color = (0, 128, 255)  # Blue color
rect_width = 100
rect_height = 50
rect_x = (window_size[0] - rect_width) // 2
rect_y = (window_size[1] - rect_height) // 2

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
   
    screen.fill(WHITE)
    
    pygame.draw.rect(screen, rect_color, (rect_x, rect_y, rect_width, rect_height))
   
    pygame.display.flip()

pygame.quit()