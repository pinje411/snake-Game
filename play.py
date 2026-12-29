import sys

import pygame

from game import Direction, SnakeGameAI

GAME_SPEED = 10  # slower than the AI's default so you can play comfortably

KEY_TO_DIRECTION = {
    pygame.K_RIGHT: Direction.RIGHT,
    pygame.K_LEFT: Direction.LEFT,
    pygame.K_UP: Direction.UP,
    pygame.K_DOWN: Direction.DOWN,
}

CLOCK_WISE = [Direction.RIGHT, Direction.DOWN, Direction.LEFT, Direction.UP]


def key_to_action(game, wanted):
    """Turn the arrow key you pressed into the game's [straight, right, left] format."""
    if wanted is None or wanted == game.direction:
        return [1, 0, 0]
    idx = CLOCK_WISE.index(game.direction)
    if wanted == CLOCK_WISE[(idx + 1) % 4]:
        return [0, 1, 0]   # turn right
    if wanted == CLOCK_WISE[(idx - 1) % 4]:
        return [0, 0, 1]   # turn left
    return [1, 0, 0]       # opposite direction: not allowed, keep going straight


def main():
    game = SnakeGameAI(render=True)
    game.speed = GAME_SPEED
    pygame.display.set_caption("Snake - use the arrow keys")

    wanted = None
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key in KEY_TO_DIRECTION:
                wanted = KEY_TO_DIRECTION[event.key]

        action = key_to_action(game, wanted)
        wanted = None

        _, game_over, score = game.play_step(action)
        if game_over:
            print("Game over! Score:", score)
            pygame.time.wait(1000)   # pause so you can see the result
            game.reset()


if __name__ == "__main__":
    main()