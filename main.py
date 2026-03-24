import pygame
import math
from settings import *
from snake import Snake
from food import Food
from ui import draw_text

pygame.init()

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game PRO 😎")

clock = pygame.time.Clock()

# 💀 Game Over Screen
def game_over_screen(screen, score):
    font = pygame.font.SysFont("Arial", 35)

    while True:
        screen.fill((0, 0, 0))

        text1 = font.render("GAME OVER 💀", True, (255, 0, 0))
        text2 = font.render(f"Score: {score}", True, (255, 255, 255))
        text3 = font.render("Press R to Retry", True, (0, 255, 100))
        text4 = font.render("Press Q to Quit", True, (255, 255, 255))

        screen.blit(text1, [180, 120])
        screen.blit(text2, [200, 170])
        screen.blit(text3, [150, 220])
        screen.blit(text4, [150, 260])

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r:
                    return True
                if event.key == pygame.K_q:
                    return False


# 🎨 Gradient Background
def draw_background():
    for y in range(HEIGHT):
        color = (10, 10 + y // 20, 40)
        pygame.draw.line(screen, color, (0, y), (WIDTH, y))


def main():
    snake = Snake()
    food = Food()
    score = 0

    running = True

    while running:
        draw_background()

        # Events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT:
                    snake.direction = [-BLOCK, 0]
                elif event.key == pygame.K_RIGHT:
                    snake.direction = [BLOCK, 0]
                elif event.key == pygame.K_UP:
                    snake.direction = [0, -BLOCK]
                elif event.key == pygame.K_DOWN:
                    snake.direction = [0, BLOCK]

        # Move snake
        snake.move()

        # 💀 Wall collision
        if (snake.body[0][0] < 0 or snake.body[0][0] >= WIDTH or
            snake.body[0][1] < 0 or snake.body[0][1] >= HEIGHT):

            # 💥 Crash effect
            for i in range(8):
                screen.fill((255, 0, 0))
                pygame.display.update()
                pygame.time.delay(40)

            if game_over_screen(screen, score):
                return main()
            else:
                pygame.quit()
                quit()

        # 💀 Self collision
        for part in snake.body[1:]:
            if part == snake.body[0]:

                for i in range(8):
                    screen.fill((255, 0, 0))
                    pygame.display.update()
                    pygame.time.delay(40)

                if game_over_screen(screen, score):
                    return main()
                else:
                    pygame.quit()
                    quit()

        # 🍎 Food collision
        if snake.body[0] == food.position:
            snake.grow()
            food.position = food.spawn()
            score += 1

        # 🍎 Food pulse
        time_now = pygame.time.get_ticks() / 200
        size = int(BLOCK + 4 * math.sin(time_now))

        pygame.draw.rect(
            screen,
            RED,
            (food.position[0], food.position[1], size, size),
            border_radius=6
        )

        # 🐍 Draw snake
        snake.draw(screen)

        # Score
        draw_text(screen, f"Score: {score}", 10, 10)

        pygame.display.update()
        clock.tick(8)  # ✅ PERFECT SPEED

    pygame.quit()


# Run
main()