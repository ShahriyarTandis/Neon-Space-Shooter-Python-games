
import pygame
import random
import math

pygame.init()

WIDTH = 900
HEIGHT = 650

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("NEON SPACE SHOOTER")

clock = pygame.time.Clock()

FONT = pygame.font.SysFont("arial", 25, bold=True)
BIG_FONT = pygame.font.SysFont("arial", 65, bold=True)
SMALL_FONT = pygame.font.SysFont("arial", 18)

WHITE = (255, 255, 255)
CYAN = (0, 230, 255)
PURPLE = (170, 60, 255)
RED = (255, 60, 90)
YELLOW = (255, 220, 50)
BLACK = (5, 5, 18)

MENU = 0
PLAYING = 1
GAME_OVER = 2

state = MENU

stars = []

for i in range(100):
    stars.append([
        random.randint(0, WIDTH),
        random.randint(0, HEIGHT),
        random.randint(1, 4)
    ])


def draw_text(text, font, color, x, y, center=True):
    image = font.render(text, True, color)
    rect = image.get_rect()

    if center:
        rect.center = (x, y)
    else:
        rect.topleft = (x, y)

    screen.blit(image, rect)


def draw_background():
    screen.fill(BLACK)

    for star in stars:
        star[1] += star[2] * 0.8

        if star[1] > HEIGHT:
            star[0] = random.randint(0, WIDTH)
            star[1] = 0

        pygame.draw.circle(
            screen,
            (100, 100, 150),
            (int(star[0]), int(star[1])),
            star[2] // 2 + 1
        )


def draw_button(text, x, y, w, h, mouse):
    rect = pygame.Rect(x, y, w, h)
    hover = rect.collidepoint(mouse)

    color = (40, 80, 140) if hover else (25, 35, 75)
    border = CYAN if hover else PURPLE

    pygame.draw.rect(
        screen, color, rect, border_radius=12
    )

    pygame.draw.rect(
        screen, border, rect, 3, border_radius=12
    )

    draw_text(
        text, FONT, WHITE,
        x + w // 2, y + h // 2
    )

    return rect


def create_game():
    return {
        "player": pygame.Rect(425, 540, 50, 55),
        "bullets": [],
        "enemies": [],
        "coins": [],
        "particles": [],
        "score": 0,
        "lives": 3,
        "level": 1,
        "spawn": 0,
        "shoot": 0,
        "coin_spawn": 0
    }


game = create_game()


def explosion(x, y, color):
    for i in range(18):
        angle = random.uniform(0, math.pi * 2)
        speed = random.uniform(1, 5)

        game["particles"].append({
            "x": x,
            "y": y,
            "dx": math.cos(angle) * speed,
            "dy": math.sin(angle) * speed,
            "life": 35,
            "color": color
        })


def draw_player(rect):
    x = rect.centerx
    y = rect.centery

    points = [
        (x, y - 32),
        (x - 24, y + 24),
        (x, y + 12),
        (x + 24, y + 24)
    ]

    pygame.draw.polygon(screen, CYAN, points)
    pygame.draw.polygon(screen, WHITE, points, 2)

    pygame.draw.circle(
        screen, PURPLE, (x, y), 7
    )

    pygame.draw.polygon(
        screen,
        (255, 120, 40),
        [
            (x - 9, y + 20),
            (x, y + 38),
            (x + 9, y + 20)
        ]
    )


def draw_enemy(enemy):
    rect = enemy["rect"]

    pygame.draw.rect(
        screen, RED, rect, border_radius=8
    )

    pygame.draw.rect(
        screen, (255, 160, 170),
        rect, 2, border_radius=8
    )

    x = rect.centerx
    y = rect.centery

    pygame.draw.circle(
        screen, WHITE, (x - 8, y), 4
    )

    pygame.draw.circle(
        screen, WHITE, (x + 8, y), 4
    )


def start_game():
    global game, state

    game = create_game()
    state = PLAYING


running = True

while running:

    dt = min(clock.tick(60) / 1000, 0.04)
    mouse = pygame.mouse.get_pos()

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_ESCAPE:
                if state == PLAYING:
                    state = MENU
                else:
                    running = False

            if event.key == pygame.K_RETURN:
                if state == MENU or state == GAME_OVER:
                    start_game()

            if event.key == pygame.K_r:
                if state == GAME_OVER:
                    start_game()

        if event.type == pygame.MOUSEBUTTONDOWN:

            if event.button == 1:

                if state == MENU:
                    if play_button.collidepoint(event.pos):
                        start_game()

                elif state == GAME_OVER:
                    if restart_button.collidepoint(event.pos):
                        start_game()

    draw_background()

    if state == MENU:

        draw_text(
            "NEON SPACE",
            BIG_FONT, CYAN,
            WIDTH // 2, 180
        )

        draw_text(
            "SHOOTER",
            BIG_FONT, PURPLE,
            WIDTH // 2, 250
        )

        play_button = draw_button(
            "PLAY GAME",
            325, 350, 250, 65, mouse
        )

        draw_text(
            "ARROWS / WASD : MOVE",
            SMALL_FONT, WHITE,
            WIDTH // 2, 470
        )

        draw_text(
            "SPACE : SHOOT",
            SMALL_FONT, WHITE,
            WIDTH // 2, 500
        )

        draw_text(
            "ESC : EXIT",
            SMALL_FONT, WHITE,
            WIDTH // 2, 530
        )

    elif state == PLAYING:

        player = game["player"]
        keys = pygame.key.get_pressed()

        move_speed = 350 * dt

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player.x -= move_speed

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player.x += move_speed

        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player.y -= move_speed

        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player.y += move_speed

        player.clamp_ip(screen.get_rect())

        game["shoot"] -= dt

        if keys[pygame.K_SPACE] and game["shoot"] <= 0:

            bullet = pygame.Rect(
                player.centerx - 4,
                player.top - 15,
                8, 22
            )

            game["bullets"].append(bullet)
            game["shoot"] = 0.22

        game["spawn"] += dt
        game["coin_spawn"] += dt

        game["level"] = 1 + game["score"] // 100

        spawn_delay = max(
            0.35,
            1.0 - game["level"] * 0.06
        )

        if game["spawn"] >= spawn_delay:

            game["spawn"] = 0

            size = random.randint(32, 48)

            enemy = {
                "rect": pygame.Rect(
                    random.randint(0, WIDTH - size),
                    -size,
                    size, size
                ),
                "speed": random.randint(130, 200)
                + game["level"] * 12
            }

            game["enemies"].append(enemy)

        if game["coin_spawn"] >= 3:

            game["coin_spawn"] = 0

            coin = pygame.Rect(
                random.randint(20, WIDTH - 40),
                -25, 24, 24
            )

            game["coins"].append(coin)

        for bullet in game["bullets"][:]:

            bullet.y -= int(550 * dt)

            if bullet.bottom < 0:
                game["bullets"].remove(bullet)

        for enemy in game["enemies"][:]:

            enemy["rect"].y += int(enemy["speed"] * dt)

            if enemy["rect"].top > HEIGHT:

                game["enemies"].remove(enemy)
                game["lives"] -= 1

            elif enemy["rect"].colliderect(player):

                game["enemies"].remove(enemy)
                game["lives"] -= 1

                explosion(
                    enemy["rect"].centerx,
                    enemy["rect"].centery,
                    RED
                )

        for bullet in game["bullets"][:]:

            for enemy in game["enemies"][:]:

                if bullet.colliderect(enemy["rect"]):

                    if bullet in game["bullets"]:
                        game["bullets"].remove(bullet)

                    if enemy in game["enemies"]:
                        game["enemies"].remove(enemy)

                    game["score"] += 10

                    explosion(
                        enemy["rect"].centerx,
                        enemy["rect"].centery,
                        PURPLE
                    )

                    break

        for coin in game["coins"][:]:

            coin.y += int(170 * dt)

            if coin.colliderect(player):

                game["coins"].remove(coin)
                game["score"] += 25

                explosion(
                    coin.centerx,
                    coin.centery,
                    YELLOW
                )

            elif coin.top > HEIGHT:
                game["coins"].remove(coin)

        for particle in game["particles"][:]:

            particle["x"] += particle["dx"]
            particle["y"] += particle["dy"]
            particle["life"] -= 1

            if particle["life"] <= 0:
                game["particles"].remove(particle)

        for bullet in game["bullets"]:

            pygame.draw.rect(
                screen, CYAN, bullet,
                border_radius=4
            )

            pygame.draw.circle(
                screen, WHITE, bullet.center, 4
            )

        for enemy in game["enemies"]:
            draw_enemy(enemy)

        for coin in game["coins"]:

            pygame.draw.circle(
                screen, YELLOW, coin.center, 12
            )

            pygame.draw.circle(
                screen, WHITE, coin.center, 5
            )

        for particle in game["particles"]:

            pygame.draw.circle(
                screen,
                particle["color"],
                (int(particle["x"]), int(particle["y"])),
                3
            )

        draw_player(player)

        pygame.draw.rect(
            screen,
            (20, 30, 60),
            (10, 10, 230, 100),
            border_radius=10
        )

        draw_text(
            "SCORE: " + str(game["score"]),
            FONT, WHITE, 25, 20, False
        )

        draw_text(
            "LIVES: " + str(game["lives"]),
            FONT, RED, 25, 52, False
        )

        draw_text(
            "LEVEL: " + str(game["level"]),
            FONT, CYAN, 25, 82, False
        )

        if game["lives"] <= 0:
            state = GAME_OVER

    elif state == GAME_OVER:

        draw_text(
            "GAME OVER",
            BIG_FONT, RED,
            WIDTH // 2, 210
        )

        draw_text(
            "FINAL SCORE: " + str(game["score"]),
            FONT, WHITE,
            WIDTH // 2, 300
        )

        draw_text(
            "LEVEL REACHED: " + str(game["level"]),
            FONT, CYAN,
            WIDTH // 2, 345
        )

        restart_button = draw_button(
            "PLAY AGAIN",
            325, 410, 250, 65, mouse
        )

        draw_text(
            "PRESS R OR ENTER TO RESTART",
            SMALL_FONT, WHITE,
            WIDTH // 2, 510
        )

    pygame.display.flip()

pygame.quit()
