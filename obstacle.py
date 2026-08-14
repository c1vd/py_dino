import pygame


class Obstacle:
    def __init__(self, W, GROUND_Y: int):
        self.w, self.h = 25, 50
        self.x = W + self.w
        self.y = GROUND_Y - self.h
        self.speed = 5

    def update(self):
        self.x -= self.speed

    def off_screen(self):
        return self.x + self.w < 0

    def rect(self):
            return pygame.Rect(self.x, self.y, self.w, self.h)