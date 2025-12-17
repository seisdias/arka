# settings.py
from __future__ import annotations

WIDTH, HEIGHT = 960, 540
FPS = 60
TITLE = "Arkanoid Pro (Python)"

BG_COLOR = (12, 12, 18)
HUD_COLOR = (230, 230, 240)

PADDLE_Y_OFFSET = 48
PADDLE_W = 120
PADDLE_H = 16
PADDLE_SPEED = 10

BALL_R = 8
BALL_BASE_SPEED = 6.5
BALL_MAX_SPEED = 10.0

BRICK_W = 64
BRICK_H = 22
BRICK_GAP = 8
BRICK_TOP_MARGIN = 80

POWERUP_SIZE = 18
POWERUP_FALL_SPEED = 4.0
POWERUP_DROP_CHANCE = 0.25  # probabilidad al romper ladrillo

LASER_SPEED = 12
LASER_COOLDOWN_MS = 140
LASER_DURATION_MS = 9000

MULTIBALL_COUNT = 2          # cuántas pelotas extra spawnear
MULTIBALL_SPREAD = 0.35      # dispersión angular

EFFECT_DURATION_MS = {
    "EXPAND": 12000,
    "SHRINK": 12000,
    "SLOW": 9000,
    "FAST": 9000,
    "LASER": LASER_DURATION_MS,
    "MULTIBALL": 0,          # instantáneo
}
