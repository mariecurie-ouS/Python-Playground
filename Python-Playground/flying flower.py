import pygame
import sys
import math

# --- 1. Initialization ---
pygame.init()

# Define screen size
WIDTH, HEIGHT = 800, 400
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flying Pink Flower Animation")

# Define colors
BLACK = (0, 0, 0)
PINK = (255, 182, 193) # A nice light pink
DARK_PINK = (255, 105, 180) # A darker pink for outlines/details
YELLOW = (255, 255, 0) # For the flower center

# --- 2. Flower Shape and Animation Variables ---

# Starting position (off-screen left)
flower_x = -50
flower_y = HEIGHT // 2
speed = 3 # Slightly slower speed for a gentle flower
clock = pygame.time.Clock()

def draw_flower_shape(surface, x, y):
    """Draws a stylized pink flower with a yellow center."""
    
    # 1. Petals (draw multiple circles/ovals around a center point)
    petal_radius = 20
    petal_offset = 15 # How far petals are from the center
    num_petals = 6

    # Draw petals around the center
    for i in range(num_petals):
        angle = 2 * math.pi * i / num_petals
        petal_center_x = x + petal_offset * math.cos(angle)
        petal_center_y = y + petal_offset * math.sin(angle)
        pygame.draw.circle(surface, PINK, (int(petal_center_x), int(petal_center_y)), petal_radius)
        # Optional: draw a darker outline for petals
        pygame.draw.circle(surface, DARK_PINK, (int(petal_center_x), int(petal_center_y)), petal_radius, 1)

    # 2. Center of the flower
    center_radius = 15
    pygame.draw.circle(surface, YELLOW, (x, y), center_radius)
    pygame.draw.circle(surface, DARK_PINK, (x, y), center_radius, 1) # Outline for center


# --- 3. Main Animation Loop ---
running = True
while running:
    # 1. Event Handling (to allow closing the window)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # 2. Update Animation State (Movement)
    flower_x += speed
    
    # Make flower wrap around to the left when it flies off the right side
    if flower_x > WIDTH + 100:
        flower_x = -100
    
    # Use sine wave to add a gentle up-and-down (flying) motion
    flower_y = (HEIGHT // 2) + 70 * math.sin(flower_x * 0.015) # Increased wave height
    
    # 3. Drawing
    SCREEN.fill(BLACK) # Clear the screen (necessary for animation)
    
    # Draw the animated flower
    draw_flower_shape(SCREEN, int(flower_x), int(flower_y)) 
    
    # 4. Update the Display
    pygame.display.flip()
    
    # Control the frame rate (60 FPS)
    clock.tick(60)

# --- 4. Quit Pygame ---
pygame.quit()
sys.exit()
