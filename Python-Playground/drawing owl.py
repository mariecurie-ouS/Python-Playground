import turtle

# 1. Setup the Drawing Screen
screen = turtle.Screen()
screen.setup(width=800, height=600)
screen.bgcolor("black") 
screen.title("Toothless by Turtle Graphics")

# 2. Create the Turtle (The 'Pen')
t = turtle.Turtle()
t.hideturtle()       # Make the cursor invisible for a cleaner drawing
t.speed(0)           # Set speed to fastest for instant drawing
t.color("darkgrey")  # Toothless's main color
t.pensize(3)         # Set the line thickness

# ----------------------------------------------------
# 3. Define Drawing Functions (Your building blocks)
# You can define functions to draw specific parts like the head, eyes, or wings.

def draw_eye(x, y, size):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.dot(size, "yellowgreen") # Draw the main eye color
    t.dot(size / 2, "black")   # Draw the pupil

def draw_spike(start_x, start_y, length, angle, fill_color):
    t.penup()
    t.goto(start_x, start_y)
    t.setheading(angle) # Point the turtle in the correct direction
    t.pendown()
    t.color(fill_color)
    t.begin_fill()
    t.forward(length)
    t.left(135) # Angle for the spike
    t.forward(length / 1.5)
    t.left(135)
    t.forward(length * 0.7)
    t.end_fill()
    t.color("darkgrey") # Reset color for main body drawing

def draw_nostril(x, y, radius):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color("black")
    t.dot(radius)
    t.color("darkgrey") # Reset color

# ----------------------------------------------------
# 4. Main Drawing Sequence

# --- Body / Head Shape ---
t.penup()
t.goto(-100, 0)
t.pendown()
t.begin_fill()
t.setheading(90) # Face upwards
t.circle(150, 100) # Draw an arc for the body curve (upper left)
t.left(80)         # Turn to start drawing the right side of the head
t.forward(120)     # Draw a segment for the right side
t.setheading(270)  # Face downwards
t.circle(150, 100) # Draw an arc for the body curve (lower right)
t.goto(-100, 0)    # Complete the shape by returning to start
t.end_fill()

# --- Eyes ---
draw_eye(-20, 100, 25)  # Left Eye
draw_eye(40, 100, 25)   # Right Eye

# --- Ears/Horns ---
# Left Horn (Larger)
draw_spike(-60, 150, 70, 120, "darkgrey") 
# Left Ear (Smaller)
draw_spike(-80, 120, 40, 150, "darkgrey")

# Right Horn (Larger)
draw_spike(70, 150, 70, 60, "darkgrey")
# Right Ear (Smaller)
draw_spike(90, 120, 40, 30, "darkgrey")


# --- Nostrils ---
draw_nostril(-30, 60, 8) # Left Nostril
draw_nostril(10, 60, 8)  # Right Nostril

# --- Smile ---
t.penup()
t.goto(-40, 30) # Starting point for the smile
t.pendown()
t.color("lightgrey") # A lighter color for the smile line
t.pensize(2)
t.setheading(270) # Point downwards
t.circle(50, 90) # Draw an arc for a wide smile

# Reset to main color
t.color("darkgrey") 
t.pensize(3)

# ----------------------------------------------------
# 5. Finish and Keep Window Open
print("Drawing complete!")
turtle.done()
