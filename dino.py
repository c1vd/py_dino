import math

import pygame


class Dino:
    def __init__(self, GROUND_Y, GRAVITY, JUMP_SPEED):
        self.GROUND_Y = GROUND_Y
        self.GRAVITY = GRAVITY
        self.JUMP_SPEED = JUMP_SPEED

        self.images = [
            pygame.image.load("dino1.png").convert_alpha(),
            pygame.image.load("dino2.png").convert_alpha(),
            pygame.image.load("dino0.png").convert_alpha()
        ]

        self.current_index = 1

        self.counter = 0

        self.x, self.y = 60, GROUND_Y - 50
        self.w, self.h = 50, 50
        self.vy = 0


    def update(self, score: int, frame_time: float):
        self.vy += self.GRAVITY*60*frame_time
        self.y += self.vy*60*frame_time
        # столкновение с землёй
        if self.y > self.GROUND_Y - self.h:
            self.y = self.GROUND_Y - self.h
            self.vy = 0
        if self.vy == 0:
            self.counter += frame_time*60
            if self.counter >= 10/max(math.log(score + 1, 100), 1):
                self.counter = 0
                self.current_index = (self.current_index + 1)%2
        else:
            self.current_index = 2

        

    def jump(self):
        if self.vy == 0:          # прыгаем только на земле
            self.vy = self.JUMP_SPEED

    def jump_cut(self):
        if self.vy < 0:
            self.vy *= 0.5

    def hitbox(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

    def current_image(self):
        return self.images[self.current_index]
    