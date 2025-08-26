import pygame

class Player:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = pygame.image.load("assets/images/player.png")
        self.image = pygame.transform.scale(self.image, (50, 50))
        self.width, self.height = self.image.get_size()
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self, dx):
        self.x += dx
        self.x = max(0, min(self.x, 800 - self.width))
        self.rect.topleft = (self.x, self.y)
