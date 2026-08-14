import pygame as pg

from dino import Dino
from obstacle import Obstacle


class Drawer:
    def __init__(self, width: int, height: int):
        pg.init()

        self.width = width
        self.height = height

        self.screen = pg.display.set_mode((width, height))

        self.font = pg.font.SysFont(None, 36)

    def obstacle(self, obstacle: Obstacle):
        image = obstacle.image
        scaled_image = pg.transform.scale(image, (obstacle.w, obstacle.h))
        self.screen.blit(scaled_image, (obstacle.x, obstacle.y))

    def dino(self, dino: Dino):
        image = dino.current_image()
        tg_image = image.get_height()/image.get_width()
        scaled_image = pg.transform.scale(image, (dino.w, dino.w*tg_image))
        self.screen.blit(scaled_image, (dino.x, dino.y))

    def rect(self, color, rect):
        pg.draw.rect(self.screen, color, rect)

    def flip(self):
        pg.display.flip()