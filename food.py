import random
from settings import WIDTH, HEIGHT, BLOCK

class Food:
    def __init__(self):
        self.position = self.spawn()

    def spawn(self):
        return [
            random.randrange(0, WIDTH, BLOCK),
            random.randrange(0, HEIGHT, BLOCK)
        ]