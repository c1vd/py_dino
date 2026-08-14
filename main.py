import sys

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

# ------------ Игровой цикл ------------
running = True
while running:
    # ---- события ----
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == SPAWN:
            obstacles.append(Obstacle(drawer.width, GROUND_Y))
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            dino.jump()
        if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
            dino.jump_cut()

    # ---- логика ----
    dino.update(round(score))  # noqa: RUF057
    for obs in obstacles[:]:          # копия списка для безопасного удаления
        obs.update()
        if obs.off_screen():
            obstacles.remove(obs)
        elif obs.rect().colliderect(dino.hitbox()):
            # GAME OVER
            text = drawer.font.render(f"Game Over! Score: {round(score)}", True, (255, 255, 255))  # noqa: RUF057
            drawer.screen.blit(text, (W // 2 - 120, H // 2))
            drawer.flip()
            pygame.time.wait(2000)
            running = False
        else:
            score += 1 / FPS            # прибавляем за кадр

    # ---- отрисовка ----
    drawer.screen.fill((135, 206, 235))        # небо
    drawer.rect((139, 69, 19), (0, GROUND_Y, W, H - GROUND_Y))  # земля
    drawer.dino(dino)
    for obs in obstacles:
        drawer.obstacle(obs)

    score_text = drawer.font.render(f"Score: {int(score)}", True, (255, 255, 255))
    drawer.screen.blit(score_text, (10, 10))

    drawer.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()