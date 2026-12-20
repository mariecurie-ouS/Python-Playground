import pygame
import sys
import math

# --- 1. Initialization ---
pygame.init()

# Define screen size
WIDTH, HEIGHT = 800, 400
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Toothless Flying Animation")

# Define colors
BLACK = (0, 0, 0)
DARK_GREY = (50, 50, 50)
WHITE = (255, 255, 255)

# --- 2. Toothless Shape and Animation Variables ---

# Starting position (off-screen left)
toothless_x = -50
toothless_y = HEIGHT // 2
speed = 5
clock = pygame.time.Clock()

def draw_toothless_shape(surface, x, y):
    """Draws a simplified, stylized Toothless head shape."""
    
    # 1. Main Head Shape (A dark, filled blob)
    head_points = [
        (x + 0, y + 0),
        (x + 50, y + 20),
        (x + 80, y + 50),
        (x + 100, y + 0),
        (x + 80, y - 50),
        (x + 50, y - 20)
    ]
    pygame.draw.polygon(surface, DARK_GREY, head_points)

    # 2. Eyes (Large and Green)
    eye_size = 15
    pygame.draw.circle(surface, (100, 255, 100), (x + 30, y - 10), eye_size)
    pygame.draw.circle(surface, (100, 255, 100), (x + 60, y - 10), eye_size)
    
    # Pupils
    pygame.draw.circle(surface, BLACK, (x + 30, y - 10), eye_size // 3)
    pygame.draw.circle(surface, BLACK, (x + 60, y - 10), eye_size // 3)
    
    # 3. Horns (Small triangles at the top)
    horn_offset = 25
    pygame.draw.polygon(surface, DARK_GREY, [
        (x + 20, y - horn_offset), (x + 40, y - horn_offset - 20), (x + 60, y - horn_offset)
    ])


# --- 3. Main Animation Loop ---
running = True
while running:
    # 1. Event Handling (to allow closing the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update Animation State (Movement)
    toothless_x += speed
    
    # Make Toothless wrap around to the left when he flies off the right side
    if toothless_x > WIDTH + 100:
        toothless_x = -100
    
    # Use sine wave to add a gentle up-and-down (flying) motion
    toothless_y = (HEIGHT // 2) + 50 * math.sin(toothless_x * 0.02)
    
    # 3. Drawing
    SCREEN.fill(BLACK) # Clear the screen (necessary for animation)
    
    # Draw the animated Toothless
    draw_toothless_shape(SCREEN, int(toothless_x), int(toothless_y)) 
    
    # 4. Update the Display
    pygame.display.flip()
    
    # Control the frame rate (60 FPS)
    clock.tick(60)

# --- 4. Quit Pygame ---
pygame.quit()
sys.exit()
