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