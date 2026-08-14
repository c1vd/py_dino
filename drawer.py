import pygame as pg

from dino import Dino
from obstacle import Obstacle


class Drawer:
    def __init__(self, width: int, height: int):
        pg.init()

        self.width = width
        self.height = height

        self.screen = pg.display.set_mode((width, height))

        self.clock = pg.time.Clock()

        self.font = pg.font.SysFont(None, 36)

    def obstacle(self, obstacle: Obstacle):
        pg.draw.rect(self.screen, (200, 0, 0), (obstacle.x, obstacle.y, obstacle.w, obstacle.h))

    def dino(self, dino: Dino):
        pg.draw.rect(self.screen, (34, 139, 34), (dino.x, dino.y, dino.w, dino.h))