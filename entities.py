import pygame
import settings


class Paddle:
    def __init__ (self):
        x = settings.WINDOW_WIDTH // 2 - settings.PADDLE_WIDTH // 2
        y = settings.WINDOW_HEIGHT - settings.PADDLE_BOTTOM_MARGIN - settings.PADDLE_HEIGHT 
        self.rect = pygame.Rect(x, y, settings.PADDLE_WIDTH, settings.PADDLE_HEIGHT)
        self.speed = settings.PADDLE_SPEED
        self.color = settings.PADDLE_COLOR
        self.x = float(self.rect.x)

    def update(self, dt):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.x -= self.speed * dt
        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.x += self.speed * dt
        self.rect.x = int(self.x)
        if self.rect.left < 0:
            self.rect.left = 0
            self.x = float(self.rect.x)
        if self.rect.right > settings.WINDOW_WIDTH:
            self.rect.right = settings.WINDOW_WIDTH
            self.x = float(self.rect.x)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)