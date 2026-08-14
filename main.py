import sys

import pygame

# ------------ Константы ------------
W, H = 800, 400
FPS = 60
GRAVITY = 0.6
JUMP_SPEED = -12
GROUND_Y = H - 60

# ------------ Инициализация ------------
pygame.init()
screen = pygame.display.set_mode((W, H))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

# ------------ Классы ------------
class Dino:
    def __init__(self):
        self.x, self.y = 60, GROUND_Y - 50
        self.w, self.h = 50, 50
        self.vy = 0

    def update(self):
        self.vy += GRAVITY
        self.y += self.vy
        # столкновение с землёй
        if self.y > GROUND_Y - self.h:
            self.y = GROUND_Y - self.h
            self.vy = 0

    def jump(self):
        if self.vy == 0:          # прыгаем только на земле
            self.vy = JUMP_SPEED

    def jump_cut(self):
        if self.vy < 0:
            self.vy *= 0.5

    def draw(self, sc):
        pygame.draw.rect(sc, (34, 139, 34), (self.x, self.y, self.w, self.h))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

class Obstacle:
    def __init__(self):
        self.w, self.h = 25, 50
        self.x = W + self.w
        self.y = GROUND_Y - self.h
        self.speed = 5

    def update(self):
        self.x -= self.speed

    def off_screen(self):
        return self.x + self.w < 0

    def draw(self, sc):
        pygame.draw.rect(sc, (200, 0, 0), (self.x, self.y, self.w, self.h))

    def rect(self):
        return pygame.Rect(self.x, self.y, self.w, self.h)

# ------------ Переменные ------------
dino = Dino()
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
            obstacles.append(Obstacle())
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            dino.jump()
        if event.type == pygame.KEYUP and event.key == pygame.K_SPACE:
            dino.jump_cut()

    # ---- логика ----
    dino.update()
    for obs in obstacles[:]:          # копия списка для безопасного удаления
        obs.update()
        if obs.off_screen():
            obstacles.remove(obs)
        elif obs.rect().colliderect(dino.rect()):
            # GAME OVER
            text = font.render(f"Game Over! Score: {score}", True, (255, 255, 255))
            screen.blit(text, (W // 2 - 120, H // 2))
            pygame.display.flip()
            pygame.time.wait(2000)
            running = False
        else:
            score += 1 / FPS            # прибавляем за кадр

    # ---- отрисовка ----
    screen.fill((135, 206, 235))        # небо
    pygame.draw.rect(screen, (139, 69, 19), (0, GROUND_Y, W, H - GROUND_Y))  # земля
    dino.draw(screen)
    for obs in obstacles:
        obs.draw(screen)

    score_text = font.render(f"Score: {int(score)}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()