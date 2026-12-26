BLOCK_SIZE = 20   # size of one square in pixels
WIDTH = 640       # window width in pixels
HEIGHT = 480      # window height in pixels
SPEED = 10        # game speed (frames per second)
import random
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
        self.food = None
        self._place_food()
    def _place_food(self):
        x = random.randint(0, (self.w - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        y = random.randint(0, (self.h - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE
        self.food = Point(x, y)
        if self.food in self.snake:
            self._place_food()
    
    def is_collision(self, pt=None):
        if pt is None:
            pt = self.head
        # hit a wall
        if pt.x > self.w - BLOCK_SIZE or pt.x < 0 or pt.y > self.h - BLOCK_SIZE or pt.y < 0:
            return True
        # hit its own body
        if pt in self.snake:
            return True
        return False
    
    def _new_direction(self, action):
        clock_wise = [Direction.RIGHT, Direction.DOWN, Direction.LEFT, Direction.UP]
        idx = clock_wise.index(self.direction)
        if action == [1, 0, 0]:           # straight
            return clock_wise[idx]
        if action == [0, 1, 0]:           # turn right
            return clock_wise[(idx + 1) % 4]
        return clock_wise[(idx - 1) % 4]  # turn left

    def _next_head(self, head, direction):
        x, y = head.x, head.y
        if direction == Direction.RIGHT:
            x += BLOCK_SIZE
        elif direction == Direction.LEFT:
            x -= BLOCK_SIZE
        elif direction == Direction.DOWN:
            y += BLOCK_SIZE
        elif direction == Direction.UP:
            y -= BLOCK_SIZE