BLOCK_SIZE = 20   # size of one square in pixels
WIDTH = 640       # window width in pixels
HEIGHT = 480      # window height in pixels
SPEED = 10        # game speed (frames per second)
MAX_STEPS_PER_FOOD = 100  # the snake is stopped if it goes this long without eating
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE1 = (0, 0, 255)
BLUE2 = (0, 100, 255)
BLACK = (0, 0, 0)
import random
import pygame
from collections import namedtuple

Point = namedtuple('Point', 'x, y')
from enum import Enum

class Direction(Enum):
    RIGHT = 1
    LEFT = 2 
    UP = 3
    DOWN = 4

class SnakeGameAI:
    def __init__(self, w=WIDTH, h=HEIGHT, render=False):
        self.w = w
        self.h = h
        self.render_enabled = render
        self.speed = SPEED
        pygame.init()
        self.display = None
        self.clock = None
        if self.render_enabled:
            self.display = pygame.display.set_mode((self.w, self.h))
            pygame.display.set_caption("Snake DQN")
            self.clock = pygame.time.Clock()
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
        self.frame_iteration = 0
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
            return Point(x, y)

        def play_step(self, action):
        self.frame_iteration += 1
        self.direction = self._new_direction(action)
        new_head = self._next_head(self.head, self.direction)

        # check for a crash before the snake moves
        if self.is_collision(new_head) or self.frame_iteration > MAX_STEPS_PER_FOOD * len(self.snake):
            return -10, True, self.score

        # the snake is safe, so move the head
        self.head = new_head
        self.snake.insert(0, self.head)

        reward = 0
        if self.head == self.food:
            self.score += 1
            reward = 10
            self._place_food()
        else:
            self.snake.pop()

        return reward, False, self.score