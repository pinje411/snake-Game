import sys

import pygame

from game import Direction, SnakeGameAI

GAME_SPEED = 9  # change freely, too slow and the game gets too "laggy"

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

def show_game_over(game, score):
    big_font = pygame.font.Font(None, 60)
    small_font = pygame.font.Font(None, 35)
    title = big_font.render("GAME OVER", True, (255, 255, 255))
    score_text = small_font.render("Score: " + str(score), True, (255, 255, 255))
    game.display.blit(title, title.get_rect(center=(game.w // 2, game.h // 2 - 20)))
    game.display.blit(score_text, score_text.get_rect(center=(game.w // 2, game.h // 2 + 25)))
    pygame.display.flip()
    pygame.time.wait(2000)

def show_start_screen(game):
    game._update_ui()
    big_font = pygame.font.Font(None, 70)
    small_font = pygame.font.Font(None, 32)
    title = big_font.render("SNAKE", True, (0, 200, 0))
    prompt = small_font.render("Press an arrow key to start", True, (255, 255, 255))
    game.display.blit(title, title.get_rect(center=(game.w // 2, game.h // 2 - 30)))
    game.display.blit(prompt, prompt.get_rect(center=(game.w // 2, game.h // 2 + 30)))
    pygame.display.flip()

    first_direction = None
    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key in KEY_TO_DIRECTION:
                first_direction = KEY_TO_DIRECTION[event.key]
                waiting = False
        pygame.time.wait(20)
    return first_direction

def main():
    game = SnakeGameAI(render=True)
    game.speed = GAME_SPEED
    pygame.display.set_caption("Snake - use the arrow keys")

    wanted = show_start_screen(game)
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
            show_game_over(game, score)
            game.reset()


if __name__ == "__main__":
    main()