import pygame


class Obstacle:
    def __init__(self, W, GROUND_Y: int, image):
        self.w, self.h = 25, 50
        self.x = W + self.w
        self.y = GROUND_Y - self.h
        self.speed = 5

        self.image = image

    def update(self, frame_time):
        self.x -= self.speed * frame_time*60

    def off_screen(self):
        return self.x + self.w < 0

    def hitbox(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)