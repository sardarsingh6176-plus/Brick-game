import pygame
import settings
from entities import Paddle

def main():
    pygame.init()
    screen = pygame.display.set_mode((settings.WINDOW_WIDTH,settings.WINDOW_HEIGHT))
    pygame.display.set_caption(settings.WINDOW_TITLE)
    clock = pygame.time.Clock()
    paddle = Paddle()


    running = True

    while running:
        dt = clock.tick(settings.FPS)/1000
        events = pygame.event.get()

        for event in events:
            paddle.update(dt)
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False
        screen.fill(settings.WINDOW_COLOR)
        paddle.draw(screen)
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()