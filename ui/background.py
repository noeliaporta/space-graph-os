import pygame
import random
from config import WIDTH, HEIGHT, CYAN_GLOW

class Star:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(35, HEIGHT)
        self.size = random.uniform(0.5, 2.0)
        self.brightness = random.randint(100, 255)
        self.alpha_speed = random.choice([-2, -1, 1, 2])

    def update(self):
        self.brightness += self.alpha_speed
        self.brightness = max(80, min(255, self.brightness))
        if self.brightness >= 255 or self.brightness <= 80:
            self.alpha_speed *= -1

    def draw(self, surface):
        b = int(self.brightness)
        pygame.draw.circle(surface, (b, b, min(255, b + 30)), (int(self.x), int(self.y)), max(1, int(self.size)))

class DataPulse:
    def __init__(self, idx_a, idx_b):
        self.idx_a = idx_a
        self.idx_b = idx_b
        self.progress = random.uniform(0.0, 1.0)
        self.speed = random.uniform(0.005, 0.015)

    def update(self):
        self.progress += self.speed
        if self.progress >= 1.0:
            self.progress = 0.0

    def draw(self, surface, nodes):
        if self.idx_a < len(nodes) and self.idx_b < len(nodes):
            nA, nB = nodes[self.idx_a], nodes[self.idx_b]
            px = nA.x + (nB.x - nA.x) * self.progress
            py = nA.y + (nB.y - nA.y) * self.progress
            pygame.draw.circle(surface, CYAN_GLOW, (int(px), int(py)), 3)