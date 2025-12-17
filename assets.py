# assets.py
from __future__ import annotations
import pygame
from settings import HUD_COLOR

class Assets:
    def __init__(self) -> None:
        pygame.font.init()
        self.font = pygame.font.SysFont(None, 24)
        self.big = pygame.font.SysFont(None, 42)

    def text(self, s: str, *, big: bool = False) -> pygame.Surface:
        f = self.big if big else self.font
        return f.render(s, True, HUD_COLOR)
