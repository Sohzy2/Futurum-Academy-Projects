import tkinter as tk
from tkinter import messagebox
import math

# ================== SETUP ==================
root = tk.Tk()
root.title("Escape Maze Game")
root.geometry("720x620")
root.resizable(False, False)

canvas = tk.Canvas(root, width=700, height=600, bg="white")
canvas.pack(padx=10, pady=10)

# ================== MAZE SETUP ==================
maze_walls = [
    (0, 0, 700, 20),
    (0, 580, 700, 600),
    (0, 0, 20, 600),
    (680, 0, 700, 600),

    (100, 100, 600, 120),
    (100, 100, 120, 500),
    (580, 100, 600, 500),
    (120, 480, 580, 500),
    (200, 200, 500, 220),
    (200, 200, 220, 400),
    (480, 200, 500, 400),
    (220, 380, 480, 400),
]

walls = []
for x1, y1, x2, y2 in maze_walls:
    walls.append(canvas.create_rectangle(x1, y1, x2, y2, fill="black"))

# ================== PLAYER & EXIT ==================
player = canvas.create_rectangle(40, 40, 60, 60, fill="blue")
exit_rect = canvas.create_rectangle(640, 540, 660, 560, fill="green")

# ================== FOG SYSTEM ==================
fog_parts = []

def draw_fog(cx, cy, r):
    global fog_parts

    # Remove old fog
    # for part in fog_parts:
    #     canvas.delete(part)
    # fog_parts.clear()

    step = 1  # smaller = smoother circle

    # Create circular hole using slices
    for y in range(int(cy - r), int(cy + r), step):
        dy = y - cy
        dx = math.sqrt(max(0, r*r - dy*dy))

        left = cx - dx
        right = cx + dx

        # Left fog
        fog_parts.append(canvas.create_rectangle(0, y, left, y + step, fill="blue", outline=""))

        # Right fog
        fog_parts.append(canvas.create_rectangle(right, y, 700, y + step, fill="green", outline=""))

    #Top fog
    fog_parts.append(canvas.create_rectangle(0, 0, 700, cy - r, fill="blue", outline=""))

    # Bottom fog
    fog_parts.append(canvas.create_rectangle(0, cy + r, 700, 600, fill="red", outline=""))

def update_vision():
    x1, y1, x2, y2 = canvas.coords(player)
    cx = (x1 + x2) / 2
    cy = (y1 + y2) / 2

    radius = 80  # adjust vision size here

    draw_fog(cx, cy, radius)

    # Keep important objects on top
    canvas.tag_raise(player)
    # canvas.tag_raise(exit_rect)

# ================== FUNCTIONS ==================
def move_player(dx, dy):
    x1, y1, x2, y2 = canvas.coords(player)
    new_x1, new_y1 = x1 + dx, y1 + dy
    new_x2, new_y2 = x2 + dx, y2 + dy

    # Collision check
    for wall in walls:
        wx1, wy1, wx2, wy2 = canvas.coords(wall)
        if not (new_x2 <= wx1 or new_x1 >= wx2 or new_y2 <= wy1 or new_y1 >= wy2):
            return

    canvas.move(player, dx, dy)
    update_vision()
    check_win()

def check_win():
    px1, py1, px2, py2 = canvas.coords(player)
    ex1, ey1, ex2, ey2 = canvas.coords(exit_rect)

    if not (px2 <= ex1 or px1 >= ex2 or py2 <= ey1 or py1 >= ey2):
        messagebox.showinfo("Congratulations!", "You escaped the maze!")
        reset_game()

def reset_game():
    canvas.coords(player, 40, 40, 60, 60)
    update_vision()

# ================== KEY BINDINGS ==================
def on_key_press(event):
    key = event.keysym
    if key == "Up":
        move_player(0, -10)
    elif key == "Down":
        move_player(0, 10)
    elif key == "Left":
        move_player(-10, 0)
    elif key == "Right":
        move_player(10, 0)

root.bind("<Key>", on_key_press)

# ================== START ==================
update_vision()
root.mainloop()