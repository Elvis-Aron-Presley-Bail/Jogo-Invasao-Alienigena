import pygame
import random
from Player import Player
from Enemy import Enemy
from Bullet import Bullet

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.player = Player(400, 520)
        self.enemies = [Enemy(random.randint(50, 750), random.randint(-600, -50)) for _ in range(6)]
        self.bullets = []
        self.score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        self.shoot_sound = pygame.mixer.Sound("assets/sounds/shoot.wav")
        self.explosion_sound = pygame.mixer.Sound("assets/sounds/explosion.wav")

        pygame.mixer.music.load("assets/sounds/background.mp3")  
        pygame.mixer.music.set_volume(0.5) 
        pygame.mixer.music.play(-1)  

        self.background = pygame.image.load("assets/images/background.png")
        self.background = pygame.transform.scale(self.background, (800, 600))

    def draw_score(self):
        score_text = self.font.render(f"Score: {self.score}", True, (255, 255, 255))
        self.screen.blit(score_text, (10, 10))

    def show_game_over(self):
        self.screen.fill((0, 0, 0))
        over_font = pygame.font.SysFont("Arial", 60)
        score_font = pygame.font.SysFont("Arial", 40)
        over_text = over_font.render("GAME OVER", True, (255, 0, 0))
        score_text = score_font.render(f"Sua pontuação: {self.score}", True, (255, 255, 255))
        restart_text = score_font.render("Pressione ENTER para voltar ao menu", True, (0, 255, 0))
        self.screen.blit(over_text, over_text.get_rect(center=(400, 200)))
        self.screen.blit(score_text, score_text.get_rect(center=(400, 300)))
        self.screen.blit(restart_text, restart_text.get_rect(center=(400, 400)))
        pygame.display.flip()
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        waiting = False

    def run(self):
        running = True
        while running:
            self.clock.tick(60)
            self.screen.blit(self.background, (0, 0))

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        bullet = Bullet(self.player.x + self.player.width//2, self.player.y)
                        self.bullets.append(bullet)
                        self.shoot_sound.play()

            keys = pygame.key.get_pressed()
            if keys[pygame.K_LEFT]:
                self.player.move(-8) 
            if keys[pygame.K_RIGHT]:
                self.player.move(8)   

            for enemy in self.enemies:
                enemy.move()
                self.screen.blit(enemy.image, (enemy.x, enemy.y))
                if enemy.rect.colliderect(self.player.rect) or enemy.y > 600:
                    running = False  

            for bullet in self.bullets[:]:
                bullet.move()
                self.screen.blit(bullet.image, (bullet.x, bullet.y))
                if bullet.y < 0:
                    self.bullets.remove(bullet)
                for enemy in self.enemies:
                    if bullet.rect.colliderect(enemy.rect):
                        self.explosion_sound.play()
                        self.score += 10
                        enemy.reset_position()
                        if bullet in self.bullets:
                            self.bullets.remove(bullet)

            self.screen.blit(self.player.image, (self.player.x, self.player.y))

            self.draw_score()

            pygame.display.flip()

        self.show_game_over()
