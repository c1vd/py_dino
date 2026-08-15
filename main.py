import random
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

# ----------- Спрайты ---------------
obstacle_image = pygame.image.load("cactus.png").convert_alpha()


# ------------ Игровой цикл ------------
running = True


start = -0.001

start_counter = time.perf_counter()

def get_spawn_delay():
    return random.randint(700, 1200)/1000

spawn_time = time.perf_counter() + get_spawn_delay()

game_over = False
game_over_text = drawer.font.render("GAME OVER", True, (255, 255, 255))


while running:
    end = time.perf_counter()
    start, start2 = time.perf_counter(), start

    frame_time = end - start2

    # ---- события ----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if not game_over:
                dino.jump()
            else:
                dino = Dino(GROUND_Y, GRAVITY, JUMP_SPEED)
                obstacles.clear()
                start_counter = time.perf_counter()
                game_over = False

        if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
            dino.jump_cut()

    # ---- логика ----

    if not game_over:
        dino.update(score, frame_time)
        for obs in obstacles[:]:          # копия списка для безопасного удаления
            obs.update(frame_time)
            if obs.off_screen():
                obstacles.remove(obs)
            elif obs.hitbox().colliderect(dino.hitbox()):
                game_over = True
            else:
                score = round((time.perf_counter() - start_counter)*2)           # прибавляем
    

    if spawn_time < start:
        spawn_time = time.perf_counter() + get_spawn_delay()
        obstacles.append(Obstacle(drawer.width, GROUND_Y, obstacle_image))

    # ---- отрисовка ----

    drawer.screen.fill((135, 206, 235))        # небо
    drawer.rect((139, 69, 19), (0, GROUND_Y, W, H - GROUND_Y))  # земля
    drawer.dino(dino)
    for obs in obstacles:
        drawer.obstacle(obs)

    if game_over:
        drawer.screen.blit(game_over_text, (W//2, H//2))

    score_text = drawer.font.render(f"Score: {int(score)}", True, (255, 255, 255))
    drawer.screen.blit(score_text, (10, 10))

    drawer.flip()
    

pygame.quit()
sys.exit()