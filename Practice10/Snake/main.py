import pygame
import random

# Initialize pygame
pygame.init()

# Screen settings
WIDTH = 600
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

# Colors
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
WHITE = (255, 255, 255)

# Cell size
CELL_SIZE = 20

# Game clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 50)

# Initial snake
snake = [
    [100, 100],
    [80, 100],
    [60, 100]
]

# Initial direction
dx = CELL_SIZE
dy = 0

# Score and level
score = 0
level = 1
speed = 10

# Game state
game_over = False
running = True


# Generate food in a random position
def generate_food():

    while True:

        x = random.randrange(0, WIDTH, CELL_SIZE)
        y = random.randrange(0, HEIGHT, CELL_SIZE)

        food = [x, y]

        # Food must not appear inside the snake
        if food not in snake:
            return food


food = generate_food()


# Main game loop
while running:

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # Keyboard controls
        if event.type == pygame.KEYDOWN and not game_over:

            if event.key == pygame.K_UP and dy == 0:
                dx = 0
                dy = -CELL_SIZE

            elif event.key == pygame.K_DOWN and dy == 0:
                dx = 0
                dy = CELL_SIZE

            elif event.key == pygame.K_LEFT and dx == 0:
                dx = -CELL_SIZE
                dy = 0

            elif event.key == pygame.K_RIGHT and dx == 0:
                dx = CELL_SIZE
                dy = 0

        # Restart game
        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_r and game_over:

                snake = [
                    [100, 100],
                    [80, 100],
                    [60, 100]
                ]

                dx = CELL_SIZE
                dy = 0

                score = 0
                level = 1
                speed = 10

                food = generate_food()

                game_over = False

    if not game_over:

        # Calculate new head position
        new_head = [
            snake[0][0] + dx,
            snake[0][1] + dy
        ]

        # Check wall collision
        if (
            new_head[0] < 0
            or new_head[0] >= WIDTH
            or new_head[1] < 0
            or new_head[1] >= HEIGHT
        ):

            game_over = True

        else:

            # Check whether snake eats food
            eating = new_head == food

            # Check collision with snake body
            # Moving into the old tail position is allowed
            body = snake if eating else snake[:-1]

            if new_head in body:

                game_over = True

            else:

                # Add new head
                snake.insert(0, new_head)

                # Increase score if food is eaten
                if eating:

                    score += 1

                    # Increase level every 3 foods
                    new_level = score // 3 + 1

                    if new_level > level:

                        level = new_level
                        speed += 2

                    # Generate new food
                    food = generate_food()

                else:

                    # Remove last part if food was not eaten
                    snake.pop()

    # Draw background
    screen.fill(BLACK)

    # Draw snake
    for part in snake:

        pygame.draw.rect(
            screen,
            GREEN,
            (part[0], part[1], CELL_SIZE, CELL_SIZE)
        )

    # Draw food
    pygame.draw.rect(
        screen,
        RED,
        (food[0], food[1], CELL_SIZE, CELL_SIZE)
    )

    # Display score
    score_text = font.render(
        "Score: " + str(score),
        True,
        WHITE
    )

    screen.blit(score_text, (10, 10))

    # Display level
    level_text = font.render(
        "Level: " + str(level),
        True,
        WHITE
    )

    screen.blit(level_text, (10, 40))

    # Game over screen
    if game_over:

        game_text = big_font.render(
            "GAME OVER",
            True,
            RED
        )

        restart_text = font.render(
            "Press R to restart",
            True,
            WHITE
        )

        screen.blit(game_text, (150, 250))
        screen.blit(restart_text, (190, 320))

    # Update display
    pygame.display.flip()

    # Control snake speed
    clock.tick(speed)


# Quit pygame
pygame.quit()