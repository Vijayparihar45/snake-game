import pygame
from settings import BLOCK, GREEN

class Snake:
    def __init__(self):
        self.body = [[100, 100]]
        self.direction = [BLOCK, 0]

    def move(self):
        head = [
            self.body[0][0] + self.direction[0],
            self.body[0][1] + self.direction[1]
        ]
        self.body.insert(0, head)
        self.body.pop()

    def grow(self):
        self.body.append(self.body[-1])

    def draw(self, screen):
        for part in self.body:
            pygame.draw.rect(screen, GREEN, (*part, BLOCK, BLOCK))