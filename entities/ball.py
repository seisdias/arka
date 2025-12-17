# entities/ball.py
from __future__ import annotations
import math
import pygame
from settings import BALL_R, BALL_BASE_SPEED, BALL_MAX_SPEED, WIDTH, HEIGHT

class Ball:
    def __init__(self, pos: pygame.Vector2, vel: pygame.Vector2 | None = None) -> None:
        self.pos = pygame.Vector2(pos)
        if vel is None:
            vel = pygame.Vector2(BALL_BASE_SPEED, -BALL_BASE_SPEED)
        self.vel = pygame.Vector2(vel)
        self.r = BALL_R
        self.alive = True

    @property
    def rect(self) -> pygame.Rect:
        return pygame.Rect(int(self.pos.x - self.r), int(self.pos.y - self.r), self.r*2, self.r*2)

    def update(self) -> None:
        self.pos += self.vel

        # paredes
        if self.pos.x - self.r <= 0:
            self.pos.x = self.r
            self.vel.x *= -1
        if self.pos.x + self.r >= WIDTH:
            self.pos.x = WIDTH - self.r
            self.vel.x *= -1
        if self.pos.y - self.r <= 0:
            self.pos.y = self.r
            self.vel.y *= -1

        # fuera por abajo
        if self.pos.y - self.r > HEIGHT:
            self.alive = False

        # clamp velocidad
        sp = self.vel.length()
        if sp > BALL_MAX_SPEED:
            self.vel.scale_to_length(BALL_MAX_SPEED)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, (255, 200, 90), (int(self.pos.x), int(self.pos.y)), self.r)

    def reflect_from_paddle(self, paddle_rect: pygame.Rect) -> None:
        # rebote hacia arriba + ángulo según punto de impacto
        self.vel.y = -abs(self.vel.y)
        hit = (self.pos.x - paddle_rect.left) / max(1, paddle_rect.w)  # 0..1
        self.vel.x = (hit - 0.5) * 2 * BALL_BASE_SPEED * 1.35
