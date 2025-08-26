import pygame

class Bullet:
    def __init__(self, x, y):
        self.x = x - 3
        self.y = y
        self.image = pygame.Surface((6, 15)) 
        self.image.fill((255, 0, 0))
        self.width, self.height = self.image.get_size()
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)
        self.speed = 7

    def move(self):
        self.y -= self.speed
        self.rect.topleft = (self.x, self.y)
