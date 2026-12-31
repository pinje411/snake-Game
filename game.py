BLOCK_SIZE = 40   # size of one square in pixels
WIDTH = 640       # window width in pixels
HEIGHT = 480      # window height in pixels
SPEED = 10        # game speed (frames per second)
MAX_STEPS_PER_FOOD = 100  # the snake is stopped if it goes this long without eating
WHITE = (255, 255, 255)
RED = (200, 0, 0)
BLUE1 = (0, 0, 255)
BLUE2 = (0, 100, 255)
BLACK = (0, 0, 0)
GRAY = (40, 40, 40)
GREEN = (0, 200, 0)
DARK_GREEN = (0, 110, 0)
BROWN = (110, 70, 30)
SNAKE_BODY = (255, 80, 80)
SNAKE_HEAD = (200, 40, 40)
BOARD_LIGHT = (255, 255, 255)
BOARD_DARK = (173, 216, 230)
import array
import math
import random
import sys
import pygame
from collections import namedtuple

Point = namedtuple('Point', 'x, y')
def make_tone(frequency, duration_ms, volume=0.2):
    sample_rate = 22050
    count = int(sample_rate * duration_ms / 1000)
    samples = array.array("h")
    for i in range(count):
        samples.append(int(volume * 32767 * math.sin(2 * math.pi * frequency * i / sample_rate)))
    return pygame.mixer.Sound(buffer=samples.tobytes())
from enum import Enum
pygame.mixer.pre_init(22050, -16, 1, 512)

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
            self.eat_sound = make_tone(880, 120, 0.3)
            self.move_sound = make_tone(200, 20, 0.05)
        self.best_score = 0 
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
        # hit its own body (skip the head, which is snake[0])
        if pt in self.snake[1:]:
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
        self._handle_quit()
        self.direction = self._new_direction(action)
        new_head = self._next_head(self.head, self.direction)
        old_snake = list(self.snake)

        # check for a crash before the snake moves
        if self.is_collision(new_head) or self.frame_iteration > MAX_STEPS_PER_FOOD * len(self.snake):
            return -10, True, self.score

        # the snake is safe, so move the head
        self.head = new_head
        self.snake.insert(0, self.head)

        reward = 0
        if self.head == self.food:
            self.score += 1
            if self.score > self.best_score:
                self.best_score = self.score
            reward = 10
            if self.render_enabled:
                self.eat_sound.play()
            self._place_food()
        else:
            self.snake.pop()
        if self.render_enabled:
            self.move_sound.play()
            self._animate(old_snake)
        return reward, False, self.score

    def _handle_quit(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
    def _update_ui(self, snake_positions=None):
        if snake_positions is None:
            snake_positions = self.snake
        for col, x in enumerate(range(0, self.w, BLOCK_SIZE)):
            for row, y in enumerate(range(0, self.h, BLOCK_SIZE)):
                color = BOARD_LIGHT if (col + row) % 2 == 0 else BOARD_DARK
                pygame.draw.rect(self.display, color, pygame.Rect(x, y, BLOCK_SIZE, BLOCK_SIZE))
        centers = [(round(pt.x) + BLOCK_SIZE // 2, round(pt.y) + BLOCK_SIZE // 2) for pt in snake_positions]
        body_width = BLOCK_SIZE - 4
        for i in range(len(centers) - 1):
            pygame.draw.line(self.display, SNAKE_BODY, centers[i + 1], centers[i], body_width + 2)
        for center in centers[1:]:
            pygame.draw.circle(self.display, SNAKE_BODY, center, body_width // 2)
        head_x, head_y = centers[0]
        head_radius = body_width // 2 + 3
        pygame.draw.circle(self.display, SNAKE_HEAD, (head_x, head_y), head_radius)
        dx, dy = {Direction.RIGHT: (3, 0), Direction.LEFT: (-3, 0), Direction.UP: (0, -3), Direction.DOWN: (0, 3)}[self.direction]
        for ex in (head_x - 7, head_x + 7):
            ey = head_y - 6
            pygame.draw.circle(self.display, WHITE, (ex, ey), 6)
            pygame.draw.circle(self.display, BLACK, (ex + dx, ey + dy), 3)
        cx = self.food.x + BLOCK_SIZE // 2
        cy = self.food.y + BLOCK_SIZE // 2
        radius = BLOCK_SIZE // 2 - 2
        pygame.draw.circle(self.display, RED, (cx, cy), radius)
        pygame.draw.line(self.display, BROWN, (cx, cy - radius), (cx + 2, cy - radius - 4), 2)
        pygame.draw.ellipse(self.display, GREEN, pygame.Rect(cx, cy - radius - 4, 7, 4))
        font = pygame.font.Font(None, 36)
        score_text = font.render("Score: " + str(self.score), True, BROWN)
        best_text = font.render("Best: " + str(self.best_score), True, BROWN)
        self.display.blit(score_text, [10, 8])
        self.display.blit(best_text, [self.w - best_text.get_width() - 10, 8])
        pygame.display.flip()    

    def _animate(self, old_snake):
        frames = max(1, 60 // self.speed)
        for f in range(1, frames + 1):
            t = f / frames
            positions = []
            for j, end in enumerate(self.snake):
                start = old_snake[j] if j < len(old_snake) else old_snake[-1]
                positions.append(Point(start.x + (end.x - start.x) * t, start.y + (end.y - start.y) * t))
            self._update_ui(positions)
            self.clock.tick(60)