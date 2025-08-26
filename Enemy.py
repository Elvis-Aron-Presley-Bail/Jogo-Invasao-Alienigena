import pygame
import random

class Enemy:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = pygame.image.load("assets/images/enemy.png")
        self.image = pygame.transform.scale(self.image, (40, 40)) 
        self.width, self.height = self.image.get_size()
        self.speed = random.randint(1, 3)
        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

    def move(self):
        self.y += self.speed
        self.rect.topleft = (self.x, self.y)

    def reset_position(self):
        self.x = random.randint(50, 750)
        self.y = random.randint(-600, -50)
