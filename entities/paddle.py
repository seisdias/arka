# entities/paddle.py
from __future__ import annotations
import pygame
from settings import WIDTH, HEIGHT, PADDLE_W, PADDLE_H, PADDLE_SPEED, PADDLE_Y_OFFSET

class Paddle:
    def __init__(self) -> None:
        self.rect = pygame.Rect((WIDTH - PADDLE_W)//2, HEIGHT - PADDLE_Y_OFFSET, PADDLE_W, PADDLE_H)
        self.speed = PADDLE_SPEED
        self.laser_enabled = False

    def update(self, keys: pygame.key.ScancodeWrapper) -> None:
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += self.speed
        self.rect.x = max(0, min(WIDTH - self.rect.w, self.rect.x))

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.rect(screen, (235, 235, 245), self.rect, border_radius=10)

    def set_width(self, w: int) -> None:
        cx = self.rect.centerx
        self.rect.w = max(60, min(220, w))
        self.rect.centerx = cx
        self.rect.x = max(0, min(WIDTH - self.rect.w, self.rect.x))
