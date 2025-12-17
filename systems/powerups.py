# systems/powerups.py
from __future__ import annotations
import random
import pygame
from typing import Dict

from settings import EFFECT_DURATION_MS, PADDLE_W, BALL_BASE_SPEED
from entities.powerup import PowerUp, POWERUP_TYPES

class PowerUpManager:
    def __init__(self) -> None:
        self.active_until: Dict[str, int] = {}  # kind -> pygame.time.get_ticks() deadline

    def is_active(self, kind: str) -> bool:
        now = pygame.time.get_ticks()
        return self.active_until.get(kind, 0) > now

    def activate(self, kind: str) -> None:
        dur = EFFECT_DURATION_MS.get(kind, 0)
        if dur <= 0:
            return
        self.active_until[kind] = pygame.time.get_ticks() + dur

    def deactivate(self, kind: str) -> None:
        self.active_until.pop(kind, None)

    def choose_drop(self) -> str:
        # ponderación simple (ajustable)
        weights = {
            "EXPAND": 1.2,
            "SHRINK": 0.9,
            "SLOW": 1.0,
            "FAST": 1.0,
            "LASER": 1.0,
            "MULTIBALL": 1.0,
        }
        kinds = list(POWERUP_TYPES)
        w = [weights[k] for k in kinds]
        return random.choices(kinds, weights=w, k=1)[0]
