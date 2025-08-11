import pygame
import time
import random

pygame.init()


#Window setup
width, height = 600, 400
win = pygame.display.set_mode((width, height))
pygame.display.set_caption("Snake Game 🐍")

# Colors
white = (255, 255, 255)
red = (213, 50, 80)
green = (0, 255, 0)
black = (0, 0, 0)

# Snake setup
snake_block = 10
snake_speed = 15
clock = pygame.time.Clock()
font = pygame.font.SysFont("bahnschrift", 25)

def draw_snake(snake_block, snake_list):
    for x in snake_list:
        pygame.draw.rect(win, green, [x[0], x[1], snake_block, snake_block])

def message(msg, color):
    text = font.render(msg, True, color)
    win.blit(text, [width / 6, height / 3])

def show_score(score):
    value = font.render("Score: " + str(score), True, white)
    win.blit(value, [10, 10])

def game_loop():
    game_over = False
    game_close =False

    x = width / 2
    y = height / 2

    dx = 0
    dy = 0

    snake_list = []
    length = 1


    food_x = round(random.randrange(0, width - snake_block) / 10.0) * 10
    food_y = round(random.randrange(0, height - snake_block) / 10.0) * 10

    while not game_over:
        while game_close:
            win.fill(black)
            message("Game Over! Press Q to Quit or press C to Play Again", red)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    elif event.key == pygame.K_c:
                        game_loop()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True
            if event.type == pygame.KEYDOWN:
               if event.key == pygame.K_LEFT:
                  dx = -snake_block
                  dy = 0
               if event.key == pygame.K_RIGHT:
                  dx = snake_block
                  dy = 0
               if event.key == pygame.K_UP:
                  dy = -snake_block
                  dx = 0
               if event.key == pygame.K_DOWN:
                  dy = snake_block
                  dx = 0

        x += dx
        y += dy

        if x >= width or x < 0 or y >= height or y < 0:
            game_close = True



        win.fill(black)
        pygame.draw.rect(win, red, [food_x, food_y, snake_block, snake_block])
        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > length:
            del snake_list[0]

        for segment in snake_list[:-1]:
            if segment == snake_head:
                game_close = True

        draw_snake(snake_block, snake_list)
        show_score(length - 1)
        pygame.display.update()


        if x == food_x and y == food_y:
            food_x = round(random.randrange(0, width - snake_block) / 10.0) * 10
            food_y = round(random.randrange(0, height - snake_block) / 10.0) * 10
            length += 1

        clock.tick(snake_speed)

    pygame.quit()
    quit()


game_loop()








