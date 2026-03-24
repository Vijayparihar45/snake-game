import pygame
from settings import WHITE

def draw_text(screen, text, x, y):
    font = pygame.font.SysFont("Arial", 25)
    img = font.render(text, True, WHITE)
    screen.blit(img, (x, y))
    