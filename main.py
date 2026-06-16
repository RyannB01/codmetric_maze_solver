import tkinter as tk
from collections import deque
import random
import time

# ==========================
# SETTINGS
# ==========================

ROWS = 15
COLS = 15
CELL_SIZE = 40

WALL_PROBABILITY = 0.25

# Colors
WALL = "black"
EMPTY = "white"
START = "green"
END = "red"
VISITED = "light blue"
PATH = "gold"

# ==========================
# MAZE GENERATION
# ==========================

maze = []
start = None
end = None

solving = False


def generate_maze():
    global maze, start, end

    maze = []

    for r in range(ROWS):
        row = []

        for c in range(COLS):

            if random.random() < WALL_PROBABILITY:
                row.append(1)
            else:
                row.append(0)

        maze.append(row)

    # Random Start
    while True:
        sr = random.randint(0, ROWS - 1)
        sc = random.randint(0, COLS - 1)

        if maze[sr][sc] == 0:
            start = (sr, sc)
            break

    # Random End
    while True:
        er = random.randint(0, ROWS - 1)
        ec = random.randint(0, COLS - 1)

        if maze[er][ec] == 0 and (er, ec) != start:
            end = (er, ec)
            break

    draw_maze()

    stats_label.config(
        text="Maze Generated"
    )


# ==========================
# DRAWING
# ==========================

def draw_maze():

    canvas.delete("all")

    for r in range(ROWS):
        for c in range(COLS):

            x1 = c * CELL_SIZE
            y1 = r * CELL_SIZE
            x2 = x1 + CELL_SIZE
            y2 = y1 + CELL_SIZE

            color = EMPTY

            if maze[r][c] == 1:
                color = WALL

            canvas.create_rectangle(
                x1,
                y1,
                x2,
                y2,
                fill=color,
                outline="gray"
            )

    draw_special_tiles()


def draw_special_tiles():

    sr, sc = start
    er, ec = end

    draw_cell(sr, sc, START)
    draw_cell(er, ec, END)


def draw_cell(r, c, color):

    x1 = c * CELL_SIZE
    y1 = r * CELL_SIZE
    x2 = x1 + CELL_SIZE
    y2 = y1 + CELL_SIZE

    canvas.create_rectangle(
        x1,
        y1,
        x2,
        y2,
        fill=color,
        outline="gray"
    )


# ==========================
# BFS VISUALIZATION
# ==========================

def solve_maze():

    global solving

    if solving:
        return

    solving = True

    queue = deque([start])

    visited = {start}

    parent = {}

    explored_nodes = 0

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    found = False

    while queue:

        current = queue.popleft()
        explored_nodes += 1

        if current != start and current != end:
            draw_cell(
                current[0],
                current[1],
                VISITED
            )

        root.update()
        time.sleep(0.05)

        if current == end:
            found = True
            break

        r, c = current

        for dr, dc in directions:

            nr = r + dr
            nc = c + dc

            if (
                0 <= nr < ROWS
                and 0 <= nc < COLS
                and maze[nr][nc] == 0
                and (nr, nc) not in visited
            ):

                visited.add((nr, nc))

                parent[(nr, nc)] = current

                queue.append((nr, nc))

    if found:

        path = []

        node = end

        while node != start:
            path.append(node)
            node = parent[node]

        path.append(start)
        path.reverse()

        for cell in path:

            if cell != start and cell != end:

                draw_cell(
                    cell[0],
                    cell[1],
                    PATH
                )

                root.update()
                time.sleep(0.08)

        draw_special_tiles()

        stats_label.config(
            text=f"Path Found | Length: {len(path)-1} | Explored: {explored_nodes}"
        )

    else:

        stats_label.config(
            text=f"No Path Found | Explored: {explored_nodes}"
        )

    solving = False


# ==========================
# GUI
# ==========================

root = tk.Tk()

root.title("Maze Solver using BFS")

window_width = COLS * CELL_SIZE
window_height = ROWS * CELL_SIZE

canvas = tk.Canvas(
    root,
    width=window_width,
    height=window_height,
    bg="white"
)

canvas.pack(pady=10)

button_frame = tk.Frame(root)
button_frame.pack()

generate_button = tk.Button(
    button_frame,
    text="Generate New Maze",
    font=("Arial", 12, "bold"),
    command=generate_maze
)

generate_button.grid(
    row=0,
    column=0,
    padx=10
)

solve_button = tk.Button(
    button_frame,
    text="Solve Maze",
    font=("Arial", 12, "bold"),
    command=solve_maze
)

solve_button.grid(
    row=0,
    column=1,
    padx=10
)

stats_label = tk.Label(
    root,
    text="Generate a Maze",
    font=("Arial", 12)
)

stats_label.pack(pady=10)

generate_maze()

root.mainloop()