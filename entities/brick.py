# entities/brick.py
from __future__ import annotations
import pygame

class Brick:
    def __init__(self, rect: pygame.Rect, hp: int = 1) -> None:
        self.rect = rect
        self.hp = hp

    @property
    def alive(self) -> bool:
        return self.hp > 0

    def hit(self) -> None:
        self.hp -= 1

    def draw(self, screen: pygame.Surface) -> None:
        # color por hp
        if self.hp >= 3:
            color = (120, 160, 255)
        elif self.hp == 2:
            color = (120, 220, 190)
        else:
            color = (240, 140, 160)
        pygame.draw.rect(screen, color, self.rect, border_radius=6)
