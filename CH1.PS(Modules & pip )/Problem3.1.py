import pygame
import sys

# Initialize pygame
pygame.init()

# Create window
screen = pygame.display.set_mode((600, 500))
pygame.display.set_caption("Table of 55")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)

# Font
font = pygame.font.Font(None, 40)
title_font = pygame.font.Font(None, 55)

# Main loop
running = True

while running:

    screen.fill(WHITE)

    # Title
    title = title_font.render("Multiplication Table of 55", True, BLUE)
    screen.blit(title, (70, 30))

    # Print table
    for i in range(1, 11):
        text = font.render(f"55 x {i} = {55 * i}", True, BLACK)
        screen.blit(text, (200, 100 + i * 35))

    # Events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pygame.display.update()

pygame.quit()
sys.exit()