import sys
import time

import pygame

from dino import Dino
from drawer import Drawer
from obstacle import Obstacle

# ------------ Константы ------------
W, H = 800, 400
FPS = 60
GRAVITY = 0.6
JUMP_SPEED = -12
GROUND_Y = H - 60



# ------------ Инициализация ------------

drawer = Drawer(W, H)
clock = pygame.time.Clock()

# ------------ Переменные ------------
dino = Dino(GROUND_Y, GRAVITY, JUMP_SPEED)
obstacles = []
score = 0
SPAWN = pygame.USEREVENT + 1
pygame.time.set_timer(SPAWN, 1200)

# ----------- Спрайты ---------------
obstacle_image = pygame.image.load("cactus.png").convert_alpha()


# ------------ Игровой цикл ------------
running = True

start = -0.001

start_counter = time.perf_counter()
while running:
    end = time.perf_counter()
    start, start2 = time.perf_counter(), start

    frame_time = end - start2

    # ---- события ----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == SPAWN:
            obstacles.append(Obstacle(drawer.width, GROUND_Y, obstacle_image))
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            dino.jump()
        if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
            dino.jump_cut()

    # ---- логика ----
    dino.update(score, frame_time)
    for obs in obstacles[:]:          # копия списка для безопасного удаления
        obs.update(frame_time)
        if obs.off_screen():
            obstacles.remove(obs)
        elif obs.hitbox().colliderect(dino.hitbox()):
            # GAME OVER
            text = drawer.font.render(f"Game Over! Score: {score}", True, (255, 255, 255))
            drawer.screen.blit(text, (W // 2 - 120, H // 2))
            drawer.flip()
            pygame.time.wait(2000)
            running = False
        else:
            score = round((time.perf_counter() - start_counter)*2)           # прибавляем за кадр

    # ---- отрисовка ----
    drawer.screen.fill((135, 206, 235))        # небо
    drawer.rect((139, 69, 19), (0, GROUND_Y, W, H - GROUND_Y))  # земля
    drawer.dino(dino)
    for obs in obstacles:
        drawer.obstacle(obs)

    score_text = drawer.font.render(f"Score: {int(score)}", True, (255, 255, 255))
    drawer.screen.blit(score_text, (10, 10))

    drawer.flip()
    

pygame.quit()
sys.exit()