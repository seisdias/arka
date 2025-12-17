# entities/laser.py
from __future__ import annotations
import pygame
from settings import LASER_SPEED, HEIGHT

class LaserShot:
    def __init__(self, x: int, y: int) -> None:
        self.rect = pygame.Rect(x - 2, y - 14, 4, 14)
        self.alive = True

    def update(self) -> None:
        self.rect.y -= LASER_SPEED
        if self.rect.bottom < 0:
            self.alive = False

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(screen, (255, 120, 240), self.rect, border_radius=2)
