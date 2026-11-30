import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (100, 100, 100)
GREEN = (0, 150, 0)
RED = (255, 0, 0)
YELLOW = (255, 220, 0)

# Game clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", 30)
big_font = pygame.font.SysFont("Arial", 50)

# Player settings
player_width = 50
player_height = 90

player_x = 225
player_y = 560

player_speed = 7

# Enemy settings
enemy_width = 50
enemy_height = 90

enemy_x = random.randint(120, 330)
enemy_y = -100

enemy_speed = 5

# Coin settings
coin_radius = 12

coin_x = random.randint(120, 380)
coin_y = -300

coin_speed = 5

# Score counter
coins = 0

# Game state
game_over = False
running = True


# Main game loop
while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Restart game
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r and game_over:

                player_x = 225
                enemy_y = -100
                coin_y = -300

                coins = 0
                game_over = False

    # Get keyboard input
    keys = pygame.key.get_pressed()

    if not game_over:

        # Move player
        if keys[pygame.K_LEFT]:
            player_x -= player_speed

        if keys[pygame.K_RIGHT]:
            player_x += player_speed

        # Keep player inside the road
        if player_x < 105:
            player_x = 105

        if player_x > 345:
            player_x = 345

        # Move enemy car
        enemy_y += enemy_speed

        # Create a new enemy
        if enemy_y > HEIGHT:

            enemy_y = -100
            enemy_x = random.randint(120, 330)

        # Move coin
        coin_y += coin_speed

        # Create a new coin
        if coin_y > HEIGHT:

            coin_y = -100
            coin_x = random.randint(120, 380)

        # Player rectangle
        player_rect = pygame.Rect(
            player_x,
            player_y,
            player_width,
            player_height
        )

        # Enemy rectangle
        enemy_rect = pygame.Rect(
            enemy_x,
            enemy_y,
            enemy_width,
            enemy_height
        )

        # Coin rectangle
        coin_rect = pygame.Rect(
            coin_x - coin_radius,
            coin_y - coin_radius,
            coin_radius * 2,
            coin_radius * 2
        )

        # Check collision with enemy
        if player_rect.colliderect(enemy_rect):

            game_over = True

        # Check collision with coin
        if player_rect.colliderect(coin_rect):

            coins += 1

            # Move coin to a new random position
            coin_y = -100
            coin_x = random.randint(120, 380)

    # Draw background
    screen.fill(GREEN)

    # Draw road
    pygame.draw.rect(
        screen,
        GRAY,
        (80, 0, 340, HEIGHT)
    )

    # Draw road lines
    for y in range(0, HEIGHT, 100):

        pygame.draw.rect(
            screen,
            WHITE,
            (245, y, 10, 50)
        )

    # Draw player car
    pygame.draw.rect(
        screen,
        RED,
        (player_x, player_y, player_width, player_height)
    )

    # Draw enemy car
    pygame.draw.rect(
        screen,
        BLACK,
        (enemy_x, enemy_y, enemy_width, enemy_height)
    )

    # Draw coin
    if not game_over:

        pygame.draw.circle(
            screen,
            YELLOW,
            (coin_x, coin_y),
            coin_radius
        )

    # Show coin counter
    coin_text = font.render(
        "Coins: " + str(coins),
        True,
        WHITE
    )

    screen.blit(coin_text, (330, 20))

    # Show game over
    if game_over:

        text = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        restart_text = font.render(
            "Press R to restart",
            True,
            WHITE
        )

        screen.blit(text, (100, 300))
        screen.blit(restart_text, (130, 370))

    # Update display
    pygame.display.flip()

    # Control FPS
    clock.tick(60)


# Quit pygame
pygame.quit()