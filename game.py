# game.py
from __future__ import annotations

import random
import pygame

from settings import (
    WIDTH, HEIGHT, FPS, BG_COLOR,
    POWERUP_DROP_CHANCE, MULTIBALL_COUNT, MULTIBALL_SPREAD,
    LASER_COOLDOWN_MS, BALL_BASE_SPEED, PADDLE_W
)
from assets import Assets
from level_loader import load_level

from entities.paddle import Paddle
from entities.ball import Ball
from entities.powerup import PowerUp
from entities.laser import LaserShot
from systems.collisions import collide_ball_with_bricks, collide_lasers_with_bricks
from systems.powerups import PowerUpManager

class Game:
    def __init__(self, screen: pygame.Surface) -> None:
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.assets = Assets()

        self.level_paths = ["levels/level1.json", "levels/level2.json"]
        self.level_index = 0

        self.power = PowerUpManager()
        self.reset(full=True)

    def reset(self, *, full: bool) -> None:
        self.paddle = Paddle()
        self.balls: list[Ball] = [Ball(pygame.Vector2(WIDTH/2, HEIGHT/2))]
        self.powerups: list[PowerUp] = []
        self.lasers: list[LaserShot] = []
        self.lives = 3 if full else self.lives
        self.score = 0 if full else self.score
        self.last_laser_ms = 0

        self.bricks = load_level(self.level_paths[self.level_index])

    def next_level(self) -> None:
        self.level_index = (self.level_index + 1) % len(self.level_paths)
        self.bricks = load_level(self.level_paths[self.level_index])
        # re-centrar pelota
        self.balls = [Ball(pygame.Vector2(WIDTH/2, HEIGHT/2), pygame.Vector2(BALL_BASE_SPEED, -BALL_BASE_SPEED))]
        self.powerups.clear()
        self.lasers.clear()
        self.power = PowerUpManager()
        self.paddle = Paddle()

    def spawn_powerup(self, pos: pygame.Vector2) -> None:
        kind = self.power.choose_drop()
        self.powerups.append(PowerUp(kind, pos))

    def apply_powerup(self, kind: str) -> None:
        if kind == "EXPAND":
            self.paddle.set_width(int(self.paddle.rect.w * 1.35))
            self.power.activate("EXPAND")
        elif kind == "SHRINK":
            self.paddle.set_width(int(self.paddle.rect.w * 0.75))
            self.power.activate("SHRINK")
        elif kind == "SLOW":
            for b in self.balls:
                b.vel *= 0.75
            self.power.activate("SLOW")
        elif kind == "FAST":
            for b in self.balls:
                b.vel *= 1.25
            self.power.activate("FAST")
        elif kind == "LASER":
            self.paddle.laser_enabled = True
            self.power.activate("LASER")
        elif kind == "MULTIBALL":
            self.spawn_multiball()
        # otros futuros: sticky, catch, shield, etc.

    def spawn_multiball(self) -> None:
        if not self.balls:
            return
        base = self.balls[0]
        for _ in range(MULTIBALL_COUNT):
            # pequeña variación angular
            ang = random.uniform(-MULTIBALL_SPREAD, MULTIBALL_SPREAD)
            v = pygame.Vector2(base.vel).rotate_rad(ang)
            self.balls.append(Ball(pygame.Vector2(base.pos), v))

    def update_laser_state(self) -> None:
        if self.power.is_active("LASER"):
            self.paddle.laser_enabled = True
        else:
            self.paddle.laser_enabled = False

    def shoot_if_possible(self, keys: pygame.key.ScancodeWrapper) -> None:
        if not self.paddle.laser_enabled:
            return
        if not keys[pygame.K_SPACE]:
            return
        now = pygame.time.get_ticks()
        if now - self.last_laser_ms < LASER_COOLDOWN_MS:
            return
        self.last_laser_ms = now
        # dos disparos: extremos de la pala
        y = self.paddle.rect.top
        self.lasers.append(LaserShot(self.paddle.rect.left + 10, y))
        self.lasers.append(LaserShot(self.paddle.rect.right - 10, y))

    def run_frame(self) -> None:
        self.clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise SystemExit

        keys = pygame.key.get_pressed()
        self.paddle.update(keys)
        self.update_laser_state()
        self.shoot_if_possible(keys)

        # update balls
        for b in self.balls:
            b.update()

        # paddle collision
        for b in self.balls:
            if b.rect.colliderect(self.paddle.rect) and b.vel.y > 0:
                b.pos.y = self.paddle.rect.top - b.r - 1
                b.reflect_from_paddle(self.paddle.rect)

        # ball vs bricks
        alive_bricks = []
        for brick in self.bricks:
            alive_bricks.append(brick)
        self.bricks = alive_bricks

        for b in self.balls:
            hit = collide_ball_with_bricks(b, self.bricks)
            if hit is not None:
                hit.hit()
                if not hit.alive:
                    self.score += 10
                    if random.random() < POWERUP_DROP_CHANCE:
                        self.spawn_powerup(pygame.Vector2(hit.rect.center))
                else:
                    self.score += 2

        # remove dead bricks
        self.bricks = [br for br in self.bricks if br.alive]

        # lasers
        for s in self.lasers:
            s.update()
        laser_hits = collide_lasers_with_bricks(self.lasers, self.bricks)
        for br in laser_hits:
            if br.alive:
                br.hit()
                if not br.alive:
                    self.score += 10
                    if random.random() < POWERUP_DROP_CHANCE:
                        self.spawn_powerup(pygame.Vector2(br.rect.center))
        self.bricks = [br for br in self.bricks if br.alive]
        self.lasers = [s for s in self.lasers if s.alive]

        # powerups fall + pickup
        for p in self.powerups:
            p.update()
            if p.rect.colliderect(self.paddle.rect):
                p.alive = False
                self.apply_powerup(p.kind)
        self.powerups = [p for p in self.powerups if p.alive]

        # handle lost balls
        self.balls = [b for b in self.balls if b.alive]
        if not self.balls:
            self.lives -= 1
            if self.lives <= 0:
                self.level_index = 0
                self.reset(full=True)
            else:
                self.balls = [Ball(pygame.Vector2(WIDTH/2, HEIGHT/2))]

        # win level
        if not self.bricks:
            self.next_level()

        self.draw()

    def draw(self) -> None:
        self.screen.fill(BG_COLOR)

        for br in self.bricks:
            br.draw(self.screen)

        for p in self.powerups:
            p.draw(self.screen)

        for s in self.lasers:
            s.draw(self.screen)

        self.paddle.draw(self.screen)

        for b in self.balls:
            b.draw(self.screen)

        hud = self.assets.text(f"Puntos: {self.score}   Vidas: {self.lives}   Nivel: {self.level_index+1}")
        self.screen.blit(hud, (16, 14))

        # indicadores activos
        active = [k for k in ("EXPAND","SHRINK","SLOW","FAST","LASER") if self.power.is_active(k)]
        if active:
            act = self.assets.text("Activos: " + ", ".join(active))
            self.screen.blit(act, (16, 40))

        pygame.display.flip()
