import settings
from entities import Brick


def create_bricks():
    bricks = []
    total_width = settings.BRICK_WIDTH * settings.BRICK_COLS + (settings.BRICK_COLS -1) * settings.BRICK_PADDING
    start_x = (settings.WINDOW_WIDTH - total_width) // 2
    for row in range(settings.BRICK_RAWS):
        for col in range(settings.BRICK_COLS):
            x = start_x + col * (settings.BRICK_WIDTH + settings.BRICK_PADDING)
            y = settings.BRICK_TOP_OFFSET + row * (settings.BRICK_HEIGHT + settings.BRICK_PADDING)
            color = settings.BRICK_COLORS[row % len(settings.BRICK_COLORS)]
            bricks.append(Brick(x, y, color))

    return bricks
