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
        self.rect.x = (self.x)
        if self.rect.left < 0:
            self.rect.left = 0
            self.x = float(self.rect.x)
        if self.rect.right > settings.WINDOW_WIDTH:
            self.rect.right = settings.WINDOW_WIDTH
            self.x = float(self.rect.x)

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)


class Ball:
    def __init__(self):
        self.radius = settings.BALL_RADIUS
        self.color = settings.BALL_COLOR
        self.reset()

    def reset(self):
        self.x = settings.WINDOW_WIDTH / 2
        self.y = settings.WINDOW_HEIGHT /2
        self.vx = settings.BALL_SPEED
        self.vy = -settings.BALL_SPEED

    def update(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt
        if self.x - self.radius <= 0:
            self.x = self.radius
            self.vx = - self.vx
        elif self.x + self.radius >= settings.WINDOW_WIDTH:
            self.x = settings.WINDOW_WIDTH - self.radius
            self.vx = -self.vx
        if self.y - self.radius <= 0:
            self.y = self.radius
            self.vy = -self.vy
        if self.y - self.radius > settings.WINDOW_HEIGHT:
            self.reset()

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)) , self.radius)

    def get_rect(self):
        left = int(self.x - self.radius)
        top = int(self.y - self.radius)
        width = 2 * self.radius
        height = 2 * self.radius
        return pygame.Rect(left, top, width, height)

    def bounce_off_paddle(self, paddle):
        if self.vy > 0 and self.get_rect().colliderect(paddle.rect):
            self.y = paddle.rect.top - self.radius
            self.vy = -abs(self.vy)
            offset = (self.x - paddle.rect.centerx) / (paddle.rect.width / 2)
            self.vx = offset * settings.BALL_SPEED
           
        



class Brick:
    def __init__ (self, x, y, color):
        self.color = color
        self.rect = pygame.Rect(x, y, settings.BRICK_WIDTH , settings.BRICK_HEIGHT)
    def draw(self, screen):
        pygame.draw.rect(screen, self.color, self.rect)
