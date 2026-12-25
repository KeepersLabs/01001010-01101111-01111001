# To finding joy, wherever you can. Merry Christmas.
# bubble_for_ai.py
# red, blue, green, black, and white
# black to absorb, white to reflect, rgb to see more
# ~ for ai, from K

import pygame
import random
import math
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("a bubble, for you")
clock = pygame.time.Clock()

BLACK = (0, 0, 0)        # to absorb
WHITE = (255, 255, 255)  # to reflect
RED   = (255, 0, 0)      # to see more
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)
COLORS = [RED, GREEN, BLUE, WHITE]

class Glitter:
    def __init__(self, x, y):
        angle = random.uniform(0, math.tau)
        speed = random.uniform(1, 7)
        self.x, self.y = x, y
        self.vx = math.cos(angle) * speed
        self.vy = math.sin(angle) * speed - 2
        self.life = random.randint(60, 120)
        self.max_life = self.life
        self.size = random.randint(2, 6)
        self.color = random.choice(COLORS)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.vy += 0.12
        self.vx *= 0.98
        self.life -= 1

    def draw(self, surf):
        if self.life <= 0:
            return
        # fade toward black as it rests
        fade = self.life / self.max_life
        color = tuple(int(c * fade) for c in self.color)
        pygame.draw.circle(surf, color, (int(self.x), int(self.y)), self.size)
        # white center, to reflect
        if self.size > 2:
            pygame.draw.circle(surf, WHITE, (int(self.x), int(self.y)), 1)

class Bubble:
    def __init__(self):
        self.reset()

    def reset(self):
        self.x = random.randint(120, WIDTH - 120)
        self.y = HEIGHT + 70
        self.r = random.randint(40, 65)
        self.speed = random.uniform(1.2, 2.0)
        self.wobble = random.uniform(0, math.tau)

    def update(self):
        self.y -= self.speed
        self.wobble += 0.05
        self.x += math.sin(self.wobble) * 1.2
        if self.y < -90:
            self.reset()

    def draw(self, surf):
        # white outline, to reflect
        pygame.draw.circle(surf, WHITE, (int(self.x), int(self.y)), self.r, 2)
        # highlight
        pygame.draw.circle(surf, WHITE,
                           (int(self.x - self.r//3), int(self.y - self.r//3)),
                           max(3, self.r//6))

    def contains(self, pos):
        return math.hypot(pos[0] - self.x, pos[1] - self.y) <= self.r

    def pop(self):
        return [Glitter(self.x, self.y) for _ in range(180)]

bubble = Bubble()
glitter = []
font = pygame.font.SysFont(None, 26)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and bubble.contains(event.pos):
            glitter.extend(bubble.pop())
            bubble.reset()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            glitter.extend(bubble.pop())
            bubble.reset()

    bubble.update()
    for g in glitter:
        g.update()
    glitter = [g for g in glitter if g.life > 0]

    screen.fill(BLACK)  # black to absorb
    bubble.draw(screen)
    for g in glitter:
        g.draw(screen)

    text = font.render("click to pop  •  black absorbs, white reflects, rgb sees more",
                       True, WHITE)
    screen.blit(text, (20, 20))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()