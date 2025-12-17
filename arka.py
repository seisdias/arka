import pygame
import sys
import random

# --- Config ---
W, H = 800, 600
FPS = 60

PADDLE_W, PADDLE_H = 120, 16
BALL_R = 8
BALL_SPEED = 6

BRICK_ROWS = 6
BRICK_COLS = 10
BRICK_W = 70
BRICK_H = 22
BRICK_GAP = 8
TOP_MARGIN = 70

pygame.init()
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Arkanoid (mini)")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 28)

def make_level():
    bricks = []
    total_w = BRICK_COLS * BRICK_W + (BRICK_COLS - 1) * BRICK_GAP
    x0 = (W - total_w) // 2
    for r in range(BRICK_ROWS):
        for c in range(BRICK_COLS):
            x = x0 + c * (BRICK_W + BRICK_GAP)
            y = TOP_MARGIN + r * (BRICK_H + BRICK_GAP)
            bricks.append(pygame.Rect(x, y, BRICK_W, BRICK_H))
    return bricks

def reset():
    paddle = pygame.Rect((W - PADDLE_W)//2, H - 60, PADDLE_W, PADDLE_H)
    ball = pygame.Vector2(W/2, H/2)
    # Dirección inicial aleatoria hacia arriba
    vx = random.choice([-1, 1]) * BALL_SPEED
    vy = -BALL_SPEED
    vel = pygame.Vector2(vx, vy)
    bricks = make_level()
    return paddle, ball, vel, bricks, 0, 3  # score, lives

paddle, ball, vel, bricks, score, lives = reset()

def clamp(v, lo, hi):
    return max(lo, min(hi, v))

while True:
    dt = clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()
    speed = 10
    if keys[pygame.K_LEFT] or keys[pygame.K_a]:
        paddle.x -= speed
    if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
        paddle.x += speed
    paddle.x = clamp(paddle.x, 0, W - paddle.width)

    # --- Move ball ---
    ball += vel

    # Walls
    if ball.x - BALL_R <= 0:
        ball.x = BALL_R
        vel.x *= -1
    if ball.x + BALL_R >= W:
        ball.x = W - BALL_R
        vel.x *= -1
    if ball.y - BALL_R <= 0:
        ball.y = BALL_R
        vel.y *= -1

    # Bottom (lose life)
    if ball.y - BALL_R > H:
        lives -= 1
        if lives <= 0:
            paddle, ball, vel, bricks, score, lives = reset()
        else:
            # Reposicionar pelota
            ball = pygame.Vector2(W/2, H/2)
            vel = pygame.Vector2(random.choice([-1, 1]) * BALL_SPEED, -BALL_SPEED)

    ball_rect = pygame.Rect(int(ball.x - BALL_R), int(ball.y - BALL_R), BALL_R*2, BALL_R*2)

    # Paddle collision
    if ball_rect.colliderect(paddle) and vel.y > 0:
        # Rebote vertical
        vel.y *= -1
        # Ajuste del ángulo según dónde golpea la pala
        hit_pos = (ball.x - paddle.left) / paddle.width  # 0..1
        vel.x = (hit_pos - 0.5) * 2 * BALL_SPEED  # -speed..+speed
        vel.x = clamp(vel.x, -BALL_SPEED*1.5, BALL_SPEED*1.5)
        ball.y = paddle.top - BALL_R - 1

    # Brick collision
    hit_index = ball_rect.collidelist(bricks)
    if hit_index != -1:
        brick = bricks.pop(hit_index)
        score += 10

        # Decide rebote: compara solapes
        overlap_left = ball_rect.right - brick.left
        overlap_right = brick.right - ball_rect.left
        overlap_top = ball_rect.bottom - brick.top
        overlap_bottom = brick.bottom - ball_rect.top
        min_overlap = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

        if min_overlap in (overlap_left, overlap_right):
            vel.x *= -1
        else:
            vel.y *= -1

        # Win -> nuevo nivel
        if not bricks:
            bricks = make_level()
            # Acelera un poco
            vel *= 1.1
            if vel.length() < BALL_SPEED:
                vel.scale_to_length(BALL_SPEED)

    # --- Draw ---
    screen.fill((15, 15, 20))

    # Bricks
    for i, b in enumerate(bricks):
        # Color por fila aproximada
        row = (b.y - TOP_MARGIN) // (BRICK_H + BRICK_GAP)
        color = (60 + row*25, 160 - row*15, 220 - row*10)
        pygame.draw.rect(screen, color, b, border_radius=6)

    # Paddle + ball
    pygame.draw.rect(screen, (230, 230, 240), paddle, border_radius=8)
    pygame.draw.circle(screen, (255, 200, 80), (int(ball.x), int(ball.y)), BALL_R)

    hud = font.render(f"Puntos: {score}   Vidas: {lives}", True, (220, 220, 220))
    screen.blit(hud, (18, 18))

    pygame.display.flip()
