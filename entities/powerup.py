# entities/powerup.py
from __future__ import annotations
import pygame
from settings import POWERUP_SIZE, POWERUP_FALL_SPEED

POWERUP_TYPES = ("EXPAND", "SHRINK", "SLOW", "FAST", "LASER", "MULTIBALL")

class PowerUp:
    def __init__(self, kind: str, pos: pygame.Vector2) -> None:
        if kind not in POWERUP_TYPES:
            raise ValueError(f"Unknown powerup: {kind}")
        self.kind = kind
        self.pos = pygame.Vector2(pos)
        self.size = POWERUP_SIZE
        self.speed = POWERUP_FALL_SPEED
        self.alive = True

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.pos.x - self.size/2), int(self.pos.y - self.size/2), self.size, self.size)

    def update(self) -> None:
        self.pos.y += self.speed
        if self.pos.y > 2000:
            self.alive = False

    def draw(self, screen: pygame.Surface) -> None:
        # color por tipo
        palette = {
            "EXPAND": (120, 220, 140),
            "SHRINK": (220, 120, 120),
            "SLOW":   (140, 180, 255),
            "FAST":   (255, 170, 90),
            "LASER":  (255, 90, 210),
            "MULTIBALL": (240, 240, 120),
        }
        pygame.draw.rect(screen, palette.get(self.kind, (200,200,200)), self.rect, border_radius=6)
