BLOCK_SIZE = 20   # size of one square in pixels
WIDTH = 640       # window width in pixels
HEIGHT = 480      # window height in pixels
SPEED = 10        # game speed (frames per second)
from collections import namedtuple

Point = namedtuple('Point', 'x, y')
from enum import Enum

class Direction(Enum):
    RIGHT = 1
    LEFT = 2 
    UP = 3
    DOWN = 4

class SnakeGameAI:
    def __init__(self, w=WIDTH, h=HEIGHT):
        self.w = w
        self.h = h
        self.reset()

    def reset(self):
        self.direction = Direction.RIGHT
        self.head = Point(self.w // 2, self.h // 2)
        self.snake = [
            self.head,
            Point(self.head.x - BLOCK_SIZE, self.head.y),
            Point(self.head.x - 2 * BLOCK_SIZE, self.head.y),
        ]
        self.score = 0