import pygame
import random
import os

# --- Inicializimi ---
pygame.init()
pygame.mixer.init()

# --- Settings ---
WIDTH, HEIGHT = 600, 400
BLOCK = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game - Final Version")

clock = pygame.time.Clock()
initial_speed = 10

# --- Ngjyrat ---
BLACK = (0,0,0)
GREEN = (0,200,0)
RED = (200,0,0)
WHITE = (255,255,255)
DARK_GRAY = (40,40,40)
BLUE = (0,100,255)

font = pygame.font.SysFont("Arial", 25)
big_font = pygame.font.SysFont("Arial", 40)

# --- High Score File ---
HS_FILE = "highscore.txt"

def load_highscore():
    if os.path.exists(HS_FILE):
        with open(HS_FILE, "r") as f:
            return int(f.read())
    return 0

def save_highscore(score):
    with open(HS_FILE, "w") as f:
        f.write(str(score))

# --- Sound effects ---
try:
    eat_sound = pygame.mixer.Sound("eat.wav")
    gameover_sound = pygame.mixer.Sound("gameover.wav")
except Exception as e:
    print("Error loading sound:", e)
    eat_sound = None
    gameover_sound = None

# --- Funksionet ---
def draw_grid():
    for x in range(0, WIDTH, BLOCK):
        pygame.draw.line(screen, DARK_GRAY, (x,0), (x,HEIGHT))
    for y in range(0, HEIGHT, BLOCK):
        pygame.draw.line(screen, DARK_GRAY, (0,y), (WIDTH,y))

def draw_snake(snake_list):
    for block in snake_list:
        pygame.draw.rect(screen, GREEN, [block[0], block[1], BLOCK, BLOCK])

def draw_score(score, highscore):
    text = font.render(f"Score: {score}  High Score: {highscore}", True, WHITE)
    screen.blit(text, [10, 10])

def menu():
    waiting = True
    while waiting:
        screen.fill(BLACK)
        title = big_font.render("🐍 Snake Game 🐍", True, BLUE)
        screen.blit(title, [WIDTH//6, HEIGHT//4])
        instruction = font.render("Press ENTER to Start", True, WHITE)
        screen.blit(instruction, [WIDTH//4, HEIGHT//2])
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    waiting = False

def game():
    highscore = load_highscore()
    game_close = False

    x = WIDTH // 2
    y = HEIGHT // 2
    x_change = 0
    y_change = 0

    snake_list = []
    snake_length = 1
    speed = initial_speed

    foodx = random.randrange(0, WIDTH // BLOCK) * BLOCK
    foody = random.randrange(0, HEIGHT // BLOCK) * BLOCK

    score = 0

    while True:

        while game_close:
            screen.fill(BLACK)
            msg = big_font.render("Game Over!", True, RED)
            screen.blit(msg, [WIDTH//4, HEIGHT//3])
            msg2 = font.render("Press C to Play Again or Q to Quit", True, WHITE)
            screen.blit(msg2, [WIDTH//6, HEIGHT//2])
            pygame.display.update()
            if gameover_sound:
                gameover_sound.play()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        pygame.quit()
                        quit()
                    if event.key == pygame.K_c:
                        game()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and x_change == 0:
                    x_change = -BLOCK
                    y_change = 0
                elif event.key == pygame.K_RIGHT and x_change == 0:
                    x_change = BLOCK
                    y_change = 0
                elif event.key == pygame.K_UP and y_change == 0:
                    y_change = -BLOCK
                    x_change = 0
                elif event.key == pygame.K_DOWN and y_change == 0:
                    y_change = BLOCK
                    x_change = 0

        x += x_change
        y += y_change

        if x >= WIDTH or x < 0 or y >= HEIGHT or y < 0:
            game_close = True

        screen.fill(BLACK)
        draw_grid()
        pygame.draw.rect(screen, RED, [foodx, foody, BLOCK, BLOCK])

        snake_head = [x, y]
        snake_list.append(snake_head)
        if len(snake_list) > snake_length:
            del snake_list[0]

        for block in snake_list[:-1]:
            if block == snake_head:
                game_close = True

        draw_snake(snake_list)

        score = snake_length - 1
        if score > highscore:
            highscore = score
            save_highscore(highscore)

        draw_score(score, highscore)

        if x == foodx and y == foody:
            foodx = random.randrange(0, WIDTH // BLOCK) * BLOCK
            foody = random.randrange(0, HEIGHT // BLOCK) * BLOCK
            snake_length += 1
            speed += 0.5
            if eat_sound:
                eat_sound.play()

        pygame.display.update()
        clock.tick(speed)

# --- Run ---
menu()
game()