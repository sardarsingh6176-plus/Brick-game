import asyncio

import pygame
import settings
from entities import Paddle
from entities import Ball
from levels import create_bricks 


async def main():
    pygame.init()
    screen = pygame.display.set_mode((settings.WINDOW_WIDTH,settings.WINDOW_HEIGHT))
    pygame.display.set_caption(settings.WINDOW_TITLE)
    clock = pygame.time.Clock()
    paddle = Paddle()
    ball = Ball()
    bricks = create_bricks()
    score = 0

    running = True
    
    while running:
        dt = clock.tick(settings.FPS)/1000
        events = pygame.event.get()
        paddle.update(dt)
        ball.update(dt)
        ball.bounce_off_paddle(paddle)
        ball_rect = ball.get_rect()
        for brick in bricks[:]:
            if ball_rect.colliderect(brick.rect):
                ball.vy = -ball.vy
                bricks.remove(brick)
                score += 10
                break
        for event in events:
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
        screen.fill(settings.WINDOW_COLOR)
        ball.draw(screen)
        paddle.draw(screen)
        for brick in bricks:
            brick.draw(screen)
        pygame.display.flip()
        await asyncio.sleep(0)
    pygame.quit()


if __name__ == "__main__":
    asyncio.run(main())

    
    