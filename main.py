import pygame
import random
import sys

pygame.init()


WIDTH = 600
HEIGHT = 400
BLOCK_SIZE = 20

window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game with Eyes")

WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLACK = (0, 0, 0)

clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 35)

def show_score(score):
    text = font.render("Score: " + str(score), True, WHITE)
    window.blit(text, [10, 10])

def draw_snake(snake_list):
    for i, block in enumerate(snake_list):
        pygame.draw.rect(window, GREEN, [block[0], block[1], BLOCK_SIZE, BLOCK_SIZE])

        
        if i == 0:
            head_x = block[0]
            head_y = block[1]

            eye_size = 3

            
            pygame.draw.circle(window, WHITE, (head_x + 5, head_y + 5), eye_size)
            
            pygame.draw.circle(window, WHITE, (head_x + BLOCK_SIZE - 5, head_y + 5), eye_size)

def game_loop():
    x = WIDTH // 2
    y = HEIGHT // 2

    x_change = 0
    y_change = 0

    snake = []
    snake_length = 1

    food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
    food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)

    score = 0
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -BLOCK_SIZE
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = BLOCK_SIZE
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -BLOCK_SIZE
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = BLOCK_SIZE
                    x_change = 0

        x += x_change
        y += y_change

        if x < 0 or x >= WIDTH or y < 0 or y >= HEIGHT:
            running = False

        window.fill(BLACK)
        pygame.draw.rect(window, RED, [food_x, food_y, BLOCK_SIZE, BLOCK_SIZE])
        head = [x, y]
        snake.append(head)

        if len(snake) > snake_length:
            del snake[0]

        for block in snake[:-1]:
            if block == head:
                running = False

        draw_snake(snake)

        
        if x == food_x and y == food_y:
            food_x = random.randrange(0, WIDTH - BLOCK_SIZE, BLOCK_SIZE)
            food_y = random.randrange(0, HEIGHT - BLOCK_SIZE, BLOCK_SIZE)
            snake_length += 1
            score += 1

        show_score(score)
        pygame.display.update()
        clock.tick(10)

    pygame.quit()
    sys.exit()


game_loop()
