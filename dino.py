import pygame


class Dino:
    def __init__(self, GROUND_Y, GRAVITY, JUMP_SPEED):
        self.GROUND_Y = GROUND_Y
        self.GRAVITY = GRAVITY
        self.JUMP_SPEED = JUMP_SPEED

        self.x, self.y = 60, GROUND_Y - 50
        self.w, self.h = 50, 50
        self.vy = 0

    def update(self):
        self.vy += self.GRAVITY
        self.y += self.vy
        # столкновение с землёй
        if self.y > self.GROUND_Y - self.h:
            self.y = self.GROUND_Y - self.h
            self.vy = 0

    def jump(self):
        if self.vy == 0:          # прыгаем только на земле
            self.vy = self.JUMP_SPEED

    def jump_cut(self):
        if self.vy < 0:
            self.vy *= 0.5

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)