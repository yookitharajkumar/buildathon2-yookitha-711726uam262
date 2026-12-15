

import pygame
import random

# ---------- Setup ----------
pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Coin Collector Game")

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)
RED = (255, 70, 70)

PLAYER_SPEED = 7
COIN_SPEED = 4
ENEMY_SPEED = 5


def reset_game():
    global player, coin, enemy, score

    player = pygame.Rect(375, 500, 50, 50)
    coin = pygame.Rect(
        random.randint(20, WIDTH - 40), 0, 25, 25
    )
    enemy = pygame.Rect(
        random.randint(20, WIDTH - 50), 100, 40, 40
    )
    score = 0


def draw_text(text, the_font, color, center_y):
    surface = the_font.render(text, True, color)
    screen.blit(
        surface,
        surface.get_rect(center=(WIDTH // 2, center_y))
    )


reset_game()
state = "start"
running = True

# ---------- Game Loop ----------
while running:

    # EVENTS
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                if state in ("start", "game_over"):
                    reset_game()
                    state = "playing"

    # UPDATE
    if state == "playing":

        keys = pygame.key.get_pressed()

        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED

        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED

        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED

        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED

        player.clamp_ip(screen.get_rect())

        # Move coin
        coin.y += COIN_SPEED

        if coin.y > HEIGHT:
            coin.y = 0
            coin.x = random.randint(20, WIDTH - 40)

        # Move enemy
        enemy.y += ENEMY_SPEED

        if enemy.y > HEIGHT:
            enemy.y = 0
            enemy.x = random.randint(20, WIDTH - 50)

        # Collect coin
        if player.colliderect(coin):
            score += 1
            coin.y = 0
            coin.x = random.randint(20, WIDTH - 40)

        # Enemy collision
        if player.colliderect(enemy):
            state = "game_over"

    # DRAW
    screen.fill(BG)

    if state == "start":

        draw_text("COIN COLLECTOR", big_font, GOLD, 220)
        draw_text("Collect coins and avoid enemies!", font, WHITE, 310)
        draw_text("Use Arrow Keys to Move", font, WHITE, 360)
        draw_text("Press SPACE to Start", font, GOLD, 420)

    elif state == "playing":

        pygame.draw.rect(
            screen, PLAYER_COLOR, player, border_radius=8
        )

        pygame.draw.ellipse(screen, GOLD, coin)

        pygame.draw.rect(
            screen, RED, enemy, border_radius=8
        )

        screen.blit(
            font.render(f"Score: {score}", True, WHITE),
            (10, 10)
        )

    elif state == "game_over":

        draw_text("GAME OVER", big_font, RED, 220)
        draw_text(f"Your Score: {score}", font, WHITE, 310)
        draw_text("Press SPACE to Restart", font, GOLD, 380)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
