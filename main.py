# main.py
from __future__ import annotations
import pygame
from settings import WIDTH, HEIGHT, TITLE
from game import Game

def main() -> None:
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)

    g = Game(screen)
    while True:
        g.run_frame()

if __name__ == "__main__":
    main()
