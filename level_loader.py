# level_loader.py
from __future__ import annotations
import json
from pathlib import Path
from typing import List

import pygame
from settings import WIDTH, BRICK_W, BRICK_H, BRICK_GAP, BRICK_TOP_MARGIN
from entities.brick import Brick

def load_level(path: str) -> List[Brick]:
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    layout: list[list[int]] = data["layout"]  # 0=vacío, >0=vida del ladrillo

    rows = len(layout)
    cols = max(len(r) for r in layout) if rows else 0

    total_w = cols * BRICK_W + (cols - 1) * BRICK_GAP
    x0 = (WIDTH - total_w) // 2

    bricks: List[Brick] = []
    for r, row in enumerate(layout):
        for c, hp in enumerate(row):
            if hp <= 0:
                continue
            x = x0 + c * (BRICK_W + BRICK_GAP)
            y = BRICK_TOP_MARGIN + r * (BRICK_H + BRICK_GAP)
            bricks.append(Brick(pygame.Rect(x, y, BRICK_W, BRICK_H), hp=hp))
    return bricks
