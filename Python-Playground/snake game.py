import pygame
import sys
import random

# --- 1. Initialization and Setup ---
pygame.init()

# Game Constants
WIDTH, HEIGHT = 600, 600
GRID_SIZE = 20
GRID_WIDTH = WIDTH // GRID_SIZE
GRID_HEIGHT = HEIGHT // GRID_SIZE
GAME_SPEED = 5

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 200, 0) # Snake color
RED = (200, 0, 0)   # Food color
BLACK = (0, 0, 0)   # Background

# Setup Screen
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Python Snake Game")
clock = pygame.time.Clock()

# --- 2. Game Objects ---

# Initial Snake
snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
snake_direction = (1, 0) # Start moving right

# Initial Food placement
def place_food():
    while True:
        food_pos = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
        if food_pos not in snake:
            return food_pos

food_pos = place_food()
score = 0
font = pygame.font.SysFont("arial", 24)

# --- 3. Drawing Functions ---

def draw_grid():
    # Draw faint grid lines to help visualize movement
    for x in range(0, WIDTH, GRID_SIZE):
        pygame.draw.line(SCREEN, (50, 50, 50), (x, 0), (x, HEIGHT))
    for y in range(0, HEIGHT, GRID_SIZE):
        pygame.draw.line(SCREEN, (50, 50, 50), (0, y), (WIDTH, y))

def draw_object(color, pos):
    rect = pygame.Rect(pos[0] * GRID_SIZE, pos[1] * GRID_SIZE, GRID_SIZE, GRID_SIZE)
    pygame.draw.rect(SCREEN, color, rect)

def draw_score():
    score_text = font.render(f"Score: {score}", True, WHITE)
    SCREEN.blit(score_text, (5, 5))

# --- 4. Game Logic (The Main Update Function) ---

def update_snake():
    global snake, snake_direction, food_pos, score, GAME_SPEED

    # Calculate new head position
    head_x, head_y = snake[0]
    dir_x, dir_y = snake_direction
    new_head = (head_x + dir_x, head_y + dir_y)

    # Check for Wall Collision (Game Over)
    if not (0 <= new_head[0] < GRID_WIDTH and 0 <= new_head[1] < GRID_HEIGHT):
        return False

    # Check for Self-Collision (Game Over)
    if new_head in snake[1:]:
        return False

    # Move Snake
    snake.insert(0, new_head)

    # Check for Food Collision
    if new_head == food_pos:
        score += 10
        food_pos = place_food() # Place new food
        # Optionally speed up the game slightly
        # GAME_SPEED += 0.5 
    else:
        snake.pop() # Remove tail if no food was eaten

    return True

# --- 5. Main Game Loop ---

running = True
game_over = False

while running:
    # 1. Handle Events (User Input)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        
        # Check for key presses to change direction
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and snake_direction != (0, 1):
                snake_direction = (0, -1)
            elif event.key == pygame.K_DOWN and snake_direction != (0, -1):
                snake_direction = (0, 1)
            elif event.key == pygame.K_LEFT and snake_direction != (1, 0):
                snake_direction = (-1, 0)
            elif event.key == pygame.K_RIGHT and snake_direction != (-1, 0):
                snake_direction = (1, 0)

    # 2. Game Update
    if not game_over:
        if not update_snake():
            game_over = True

    # 3. Drawing
    SCREEN.fill(BLACK) # Clear screen

    # Draw game objects
    draw_object(RED, food_pos)
    for segment in snake:
        draw_object(GREEN, segment)

    draw_score()

    # Draw Game Over Message
    if game_over:
        game_over_text = font.render("GAME OVER! Press ESC to Quit", True, RED)
        text_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        SCREEN.blit(game_over_text, text_rect)

    # 4. Update the Display and Control Speed
    pygame.display.flip()
    clock.tick(GAME_SPEED)

# --- 6. Quit Pygame ---
pygame.quit()
sys.exit()
