import pygame
from Menu import Menu
from Game import Game

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Invasão Alienígena")

menu = Menu(screen)

while True:
    menu.run()  
    game = Game(screen)
    game.run()  
