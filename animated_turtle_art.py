import turtle
import random
import math
import time

# Set up the screen
screen = turtle.Screen()
screen.title("Animated Turtle Art Studio")
screen.setup(width=800, height=600)
screen.bgcolor("#121212")  # Dark theme background
screen.tracer(0)  # Turn off animation for manual control

# Create main turtle for drawing
t = turtle.Turtle()
t.speed(0)
t.hideturtle()

# Create UI turtles
ui_pen = turtle.Turtle()
ui_pen.hideturtle()
ui_pen.speed(0)
ui_pen.penup()

button_pen = turtle.Turtle()
button_pen.hideturtle()
button_pen.speed(0)
button_pen.penup()

# Create particle system turtle
particles = []
particle_pen = turtle.Turtle()
particle_pen.hideturtle()
particle_pen.speed(0)
particle_pen.penup()

# Global variables
current_mode = "mandala"
current_color_mode = "rainbow"
animation_speed = 5
particle_count = 30
show_particles = True
drawing_in_progress = False
frame_count = 0

# Color schemes
color_schemes = {
    "rainbow": ["#FF0000", "#FF7F00", "#FFFF00", "#00FF00", "#0000FF", "#4B0082", "#9400D3"],
    "ocean": ["#0077be", "#009dc4", "#07beb8", "#54d2d2", "#25ccf7"],
    "sunset": ["#f9ed69", "#f08a5d", "#b83b5e", "#6a2c70", "#ff9a8b"],
    "neon": ["#00FFFF", "#FF00FF", "#00FF00", "#FFFF00", "#FF3131"]
}

current_colors = color_schemes["rainbow"]

# Button definitions
buttons = [
    {"x": -350, "y": 250, "width": 100, "height": 30, "text": "Mandala", "action": "mandala"},
    {"x": -350, "y": 210, "width": 100, "height": 30, "text": "Spiral", "action": "spiral"},
    {"x": -350, "y": 170, "width": 100, "height": 30, "text": "Particles", "action": "particles"},
    {"x": -350, "y": 130, "width": 100, "height": 30, "text": "Flower", "action": "flower"},
    {"x": -350, "y": 90, "width": 100, "height": 30, "text": "Starburst", "action": "starburst"},
    {"x": -350, "y": 50, "width": 100, "height": 30, "text": "Rainbow", "action": "color_rainbow"},
    {"x": -350, "y": 10, "width": 100, "height": 30, "text": "Ocean", "action": "color_ocean"},
    {"x": -350, "y": -30, "width": 100, "height": 30, "text": "Sunset", "action": "color_sunset"},
    {"x": -350, "y": -70, "width": 100, "height": 30, "text": "Neon", "action": "color_neon"},
    {"x": -350, "y": -110, "width": 100, "height": 30, "text": "Speed +", "action": "speed_up"},
    {"x": -350, "y": -150, "width": 100, "height": 30, "text": "Speed -", "action": "speed_down"},
    {"x": -350, "y": -190, "width": 100, "height": 30, "text": "Toggle Particles", "action": "toggle_particles"}
]

# Particle class
class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.size = random.uniform(0.5, 3)
        self.speed = random.uniform(0.5, 2)
        self.angle = random.uniform(0, 2 * math.pi)
        self.life = random.uniform(20, 100)
        
    def update(self):
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed
        self.life -= 1
        return self.life > 0
    
    def draw(self, pen):
        pen.penup()
        pen.goto(self.x, self.y)
        pen.pendown()
        pen.dot(self.size, self.color)

# Drawing functions with animation
def draw_mandala(animate=True):
    t.clear()
    t.pensize(2)
    
    # Number of animation steps
    steps = 36 if animate else 1
    petals_per_step = 1 if animate else 36
    
    for step in range(steps):
        for i in range(petals_per_step):
            petal_index = step * petals_per_step + i
            t.penup()
            t.goto(0, 0)
            t.pendown()
            
            # Get color with smooth transition
            color_index = petal_index % len(current_colors)
            next_index = (color_index + 1) % len(current_colors)
            blend_factor = (petal_index % 1)
            
            t.pencolor(current_colors[color_index])
            
            # Draw petal
            t.setheading(petal_index * 10)
            for j in range(2):
                t.circle(100, 90)
                t.circle(25, 90)
            
            # Add particles at the tip of each petal
            if show_particles and animate:
                angle = petal_index * 10 * math.pi / 180
                tip_x = 100 * math.sin(angle)
                tip_y = 100 * math.cos(angle)
                for _ in range(3):
                    particles.append(Particle(tip_x, tip_y, t.pencolor()))
            
            if animate:
                update_particles()
                screen.update()
                time.sleep(0.05 / animation_speed)

def draw_spiral(animate=True):
    t.clear()
    t.pensize(2)
    t.penup()
    t.goto(0, 0)
    t.pendown()
    
    # Number of animation steps
    steps = 150 if animate else 1
    segments_per_step = 1 if animate else 150
    
    size = 5
    for step in range(steps):
        for i in range(segments_per_step):
            segment_index = step * segments_per_step + i
            
            # Smooth color transition
            color_index = int(segment_index / 20) % len(current_colors)
            t.pencolor(current_colors[color_index])
            
            t.forward(size)
            t.right(91)
            size += 0.5
            
            # Add particles along the spiral
            if show_particles and animate and random.random() < 0.2:
                particles.append(Particle(t.xcor(), t.ycor(), t.pencolor()))
        
        if animate:
            update_particles()
            screen.update()
            time.sleep(0.02 / animation_speed)

def draw_particle_explosion(animate=True):
    t.clear()
    
    # Create initial burst of particles
    for _ in range(100):
        angle = random.uniform(0, 2 * math.pi)
        distance = random.uniform(0, 50)
        x = distance * math.cos(angle)
        y = distance * math.sin(angle)
        color = random.choice(current_colors)
        particles.append(Particle(x, y, color))
    
    # Animate the particles
    if animate:
        for _ in range(100):
            update_particles()
            screen.update()
            time.sleep(0.05 / animation_speed)

def draw_flower(animate=True):
    t.clear()
    t.pensize(2)
    
    # Draw stem
    t.penup()
    t.goto(0, -150)
    t.pendown()
    t.pencolor("#00AA00")
    t.setheading(90)
    
    if animate:
        for i in range(150):
            t.forward(1)
            if i % 10 == 0:
                screen.update()
                time.sleep(0.01 / animation_speed)
    else:
        t.forward(150)
    
    # Draw flower center
    t.penup()
    t.goto(0, 0)
    t.pendown()
    t.pencolor("#FFD700")
    t.fillcolor("#FFD700")
    t.begin_fill()
    t.circle(20)
    t.end_fill()
    
    if animate:
        screen.update()
        time.sleep(0.1 / animation_speed)
    
    # Draw petals
    petal_count = 12
    for i in range(petal_count):
        t.penup()
        t.goto(0, 0)
        t.pendown()
        
        # Get color with smooth transition
        color_index = i % len(current_colors)
        t.pencolor(current_colors[color_index])
        t.fillcolor(current_colors[color_index])
        
        # Position for petal
        t.setheading(i * (360 / petal_count))
        t.forward(20)
        
        # Draw petal
        t.begin_fill()
        t.right(45)
        t.circle(40, 90)
        t.left(90)
        t.circle(40, 90)
        t.end_fill()
        
        if animate:
            # Add particles at petal tip
            if show_particles:
                angle = i * (360 / petal_count) * math.pi / 180
                tip_x = 60 * math.cos(angle)
                tip_y = 60 * math.sin(angle)
                for _ in range(3):
                    particles.append(Particle(tip_x, tip_y, t.pencolor()))
            
            update_particles()
            screen.update()
            time.sleep(0.1 / animation_speed)

def draw_starburst(animate=True):
    t.clear()
    t.pensize(2)
    
    ray_count = 36
    for i in range(ray_count):
        t.penup()
        t.goto(0, 0)
        t.pendown()
        
        # Get color with smooth transition
        color_index = i % len(current_colors)
        t.pencolor(current_colors[color_index])
        
        # Draw ray
        t.setheading(i * (360 / ray_count))
        
        if animate:
            for j in range(10):
                t.forward(15)
                t.left(5)
                
                # Add particles at the tip
                if show_particles and j == 9:
                    for _ in range(2):
                        particles.append(Particle(t.xcor(), t.ycor(), t.pencolor()))
                
                screen.update()
                time.sleep(0.02 / animation_speed)
        else:
            for j in range(10):
                t.forward(15)
                t.left(5)
    
    if animate:
        update_particles()
        screen.update()

# UI functions
def draw_ui():
    ui_pen.clear()
    
    # Draw title
    ui_pen.penup()
    ui_pen.goto(0, 260)
    ui_pen.pencolor("#FFFFFF")
    ui_pen.write("Animated Turtle Art Studio", align="center", font=("Arial", 20, "bold"))
    
    # Draw current settings
    ui_pen.goto(0, 230)
    ui_pen.pencolor("#AAAAAA")
    ui_pen.write(f"Mode: {current_mode.title()} | Colors: {current_color_mode.title()} | Speed: {animation_speed}", 
                 align="center", font=("Arial", 12, "normal"))
    
    # Draw buttons
    draw_buttons()
    
    # Draw instructions
    ui_pen.goto(0, -250)
    ui_pen.pencolor("#AAAAAA")
    ui_pen.write("Click on buttons to change settings. Click anywhere else to exit.", 
                 align="center", font=("Arial", 10, "normal"))
    
    screen.update()

def draw_buttons():
    button_pen.clear()
    
    for button in buttons:
        # Draw button background
        button_pen.penup()
        button_pen.goto(button["x"], button["y"])
        
        # Highlight current mode/color buttons
        if (button["action"] == current_mode or 
            button["action"] == "color_" + current_color_mode):
            button_pen.pencolor("#FFFFFF")
            button_pen.fillcolor("#555555")
        else:
            button_pen.pencolor("#AAAAAA")
            button_pen.fillcolor("#333333")
        
        button_pen.pendown()
        button_pen.begin_fill()
        for _ in range(2):
            button_pen.forward(button["width"])
            button_pen.right(90)
            button_pen.forward(button["height"])
            button_pen.right(90)
        button_pen.end_fill()
        
        # Draw button text
        button_pen.penup()
        button_pen.goto(button["x"] + button["width"]/2, button["y"] + 5)
        button_pen.pencolor("#FFFFFF")
        button_pen.write(button["text"], align="center", font=("Arial", 10, "normal"))

def update_particles():
    if not show_particles:
        return
        
    particle_pen.clear()
    
    # Update and draw particles
    global particles
    new_particles = []
    
    for particle in particles:
        if particle.update():
            particle.draw(particle_pen)
            new_particles.append(particle)
    
    particles = new_particles

def check_button_click(x, y):
    for button in buttons:
        if (button["x"] <= x <= button["x"] + button["width"] and
            button["y"] <= y <= button["y"] + button["height"]):
            handle_button_action(button["action"])
            return True
    return False

def handle_button_action(action):
    global current_mode, current_color_mode, animation_speed, show_particles, drawing_in_progress
    
    if drawing_in_progress:
        return
    
    drawing_in_progress = True
    
    # Handle color scheme changes
    if action.startswith("color_"):
        current_color_mode = action[6:]  # Remove "color_" prefix
        current_colors = color_schemes[current_color_mode]
        redraw_current()
    
    # Handle drawing mode changes
    elif action in ["mandala", "spiral", "particles", "flower", "starburst"]:
        current_mode = action
        redraw_current()
    
    # Handle speed changes
    elif action == "speed_up":
        animation_speed = min(10, animation_speed + 1)
        draw_ui()
    
    elif action == "speed_down":
        animation_speed = max(1, animation_speed - 1)
        draw_ui()
    
    # Toggle particles
    elif action == "toggle_particles":
        show_particles = not show_particles
        redraw_current()
    
    drawing_in_progress = False

def redraw_current():
    if current_mode == "mandala":
        draw_mandala()
    elif current_mode == "spiral":
        draw_spiral()
    elif current_mode == "particles":
        draw_particle_explosion()
    elif current_mode == "flower":
        draw_flower()
    elif current_mode == "starburst":
        draw_starburst()
    
    draw_ui()

# Animation loop
def animation_loop():
    global frame_count
    
    while True:
        frame_count += 1
        
        # Update particles every frame
        if show_particles:
            update_particles()
        
        # Add occasional new particles based on current mode
        if show_particles and frame_count % 10 == 0:
            if current_mode == "mandala":
                angle = random.uniform(0, 2 * math.pi)
                r = random.uniform(50, 150)
                x = r * math.cos(angle)
                y = r * math.sin(angle)
                particles.append(Particle(x, y, random.choice(current_colors)))
            
            elif current_mode == "spiral":
                angle = random.uniform(0, 2 * math.pi)
                r = random.uniform(10, 200)
                x = r * math.cos(angle)
                y = r * math.sin(angle)
                particles.append(Particle(x, y, random.choice(current_colors)))
        
        screen.update()
        time.sleep(0.05)

# Set up event handlers
screen.onclick(lambda x, y: exit() if not check_button_click(x, y) else None)

# Initial drawing
draw_mandala()
draw_ui()

# Start animation in a separate thread
import threading
animation_thread = threading.Thread(target=animation_loop)
animation_thread.daemon = True
animation_thread.start()

# Keep the window open until clicked
screen.exitonclick()