import pygame
import sys

class Menu:
    def __init__(self, screen):
        self.screen = screen
        self.title_font = pygame.font.SysFont("Arial", 60)
        self.instr_font = pygame.font.SysFont("Arial", 30)
        self.running = True

    def draw(self):
        self.screen.fill((0, 0, 20))
        
        title_text = self.title_font.render("INVASÃO ALIENÍGENA", True, (255, 255, 0))
        title_rect = title_text.get_rect(center=(400, 150))
        self.screen.blit(title_text, title_rect)
        
        instr1 = self.instr_font.render("← → : Mover | SPACE : Atirar", True, (255, 255, 255))
        instr2 = self.instr_font.render("Pressione ENTER para iniciar", True, (0, 255, 0))
        self.screen.blit(instr1, (200, 300))
        self.screen.blit(instr2, (220, 350))
        pygame.display.flip()

    def run(self):
        clock = pygame.time.Clock()
        while True:
            clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        return  
            self.draw()
