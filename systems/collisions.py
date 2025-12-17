# systems/collisions.py
from __future__ import annotations
import pygame
from typing import List

from entities.ball import Ball
from entities.brick import Brick
from entities.laser import LaserShot

def collide_ball_with_bricks(ball: Ball, bricks: List[Brick]) -> Brick | None:
    r = ball.rect
    idx = r.collidelist([b.rect for b in bricks])
    if idx == -1:
        return None

    brick = bricks[idx]

    # Decide rebote por menor solape
    overlap_left = r.right - brick.rect.left
    overlap_right = brick.rect.right - r.left
    overlap_top = r.bottom - brick.rect.top
    overlap_bottom = brick.rect.bottom - r.top
    m = min(overlap_left, overlap_right, overlap_top, overlap_bottom)

    if m in (overlap_left, overlap_right):
        ball.vel.x *= -1
    else:
        ball.vel.y *= -1

    return brick

def collide_lasers_with_bricks(lasers: List[LaserShot], bricks: List[Brick]) -> list[Brick]:
    hit: list[Brick] = []
    if not lasers or not bricks:
        return hit

    brick_rects = [b.rect for b in bricks]
    for s in lasers:
        if not s.alive:
            continue
        idx = s.rect.collidelist(brick_rects)
        if idx != -1:
            s.alive = False
            hit.append(bricks[idx])
    return hit
