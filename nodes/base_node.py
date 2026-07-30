import pygame
import math
import random
from config import WHITE, GOLD_NODE, GREEN_GLOW

class BaseNode:
    def __init__(self, name, x, y, node_type="BASE"):
        self.name = name
        self.base_x = x
        self.base_y = max(50, y)
        self.x = self.base_x
        self.y = self.base_y
        self.radius = 15
        self.angle = random.uniform(0, math.pi * 2)
        self.orbit_radius = random.uniform(4, 10)
        self.orbit_speed = random.uniform(0.01, 0.02)
        self.node_type = node_type
        self.is_dragging = False
        self.is_hovered = False
        self.color = WHITE
        self.icon = "📌"

    def update(self, mouse_pos):
        dist = math.hypot(self.x - mouse_pos[0], self.y - mouse_pos[1])
        self.is_hovered = dist <= self.radius + 5

        if self.is_dragging:
            self.base_x, self.base_y = mouse_pos[0], max(50, mouse_pos[1])

        self.angle += self.orbit_speed
        self.x = self.base_x + math.cos(self.angle) * self.orbit_radius
        self.y = self.base_y + math.sin(self.angle) * self.orbit_radius

    def draw(self, surface, font, is_selected, is_linking=False):
        glow_factor = 3 if (self.is_hovered or is_selected or is_linking) else 2
        glow_color = GREEN_GLOW if is_linking else (GOLD_NODE if is_selected else self.color)

        glow_surf = pygame.Surface((self.radius * 6, self.radius * 6), pygame.SRCALPHA)
        pygame.draw.circle(glow_surf, (*glow_color, 35), (self.radius * 3, self.radius * 3), self.radius * glow_factor)
        pygame.draw.circle(glow_surf, (*glow_color, 90), (self.radius * 3, self.radius * 3), int(self.radius * 1.3))
        surface.blit(glow_surf, (self.x - self.radius * 3, self.y - self.radius * 3))

        core_color = WHITE if (self.is_hovered or is_selected or is_linking) else glow_color
        pygame.draw.circle(surface, core_color, (int(self.x), int(self.y)), self.radius // 2)
        pygame.draw.circle(surface, glow_color, (int(self.x), int(self.y)), self.radius, 2)

        text_color = GOLD_NODE if is_selected else WHITE
        text = font.render(f"{self.icon} {self.name}", True, text_color)
        surface.blit(text, (self.x + 22, self.y - 8))

    def to_dict(self):
        return {
            "name": self.name,
            "base_x": self.base_x,
            "base_y": self.base_y,
            "node_type": self.node_type
        }