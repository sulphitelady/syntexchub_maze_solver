    # Maze Solver using A* Search (Advanced Version with GUI)

import heapq
import math
import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Node Class
# -----------------------------
class Node:
    def __init__(self, position, parent=None):
        self.position = position
        self.parent = parent
        self.g = 0
        self.h = 0
        self.f = 0

    def __lt__(self, other):
        return self.f < other.f

# -----------------------------
# Heuristics
# -----------------------------
def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

# -----------------------------
# A* Algorithm
# -----------------------------
def astar(maze, start, goal):
    open_list = []
    closed_set = set()

    start_node = Node(start)
    heapq.heappush(open_list, start_node)

    while open_list:
        current_node = heapq.heappop(open_list)
        closed_set.add(current_node.position)

        if current_node.position == goal:
            path = []
            while current_node:
                path.append(current_node.position)
                current_node = current_node.parent
            return path[::-1]

        for move in [(0,1),(1,0),(0,-1),(-1,0)]:
            node_pos = (current_node.position[0]+move[0], current_node.position[1]+move[1])

            if node_pos[0] < 0 or node_pos[1] < 0 or node_pos[0] >= len(maze) or node_pos[1] >= len(maze[0]):
                continue

            if maze[node_pos[0]][node_pos[1]] == 1:
                continue

            if node_pos in closed_set:
                continue

            neighbor = Node(node_pos, current_node)
            neighbor.g = current_node.g + 1
            neighbor.h = manhattan(node_pos, goal)
            neighbor.f = neighbor.g + neighbor.h

            skip = False
            for open_node in open_list:
                if neighbor.position == open_node.position and neighbor.g >= open_node.g:
                    skip = True
                    break

            if not skip:
                heapq.heappush(open_list, neighbor)

    return None

# -----------------------------
# GUI Implementation
# -----------------------------
class MazeGUI:
    def __init__(self, root, rows=10, cols=10):
        self.root = root
        self.rows = rows
        self.cols = cols
        self.grid = [[0]*cols for _ in range(rows)]
        self.buttons = []
        self.start = None
        self.goal = None

        # Create frames to FIX pack/grid conflict
        self.grid_frame = tk.Frame(root)
        self.grid_frame.pack()

        self.control_frame = tk.Frame(root)
        self.control_frame.pack()

        self.create_grid()

        tk.Button(self.control_frame, text="Set Start", command=self.set_start_mode).pack(side="left")
        tk.Button(self.control_frame, text="Set Goal", command=self.set_goal_mode).pack(side="left")
        tk.Button(self.control_frame, text="Solve", command=self.solve).pack(side="left")

        self.mode = "wall"

    def create_grid(self):
        for i in range(self.rows):
            row = []
            for j in range(self.cols):
                btn = tk.Button(self.grid_frame, width=3, height=1,
                                command=lambda i=i,j=j: self.on_click(i,j))
                btn.grid(row=i, column=j)
                row.append(btn)
            self.buttons.append(row)

    def on_click(self, i, j):
        if self.mode == "start":
            self.start = (i, j)
            self.buttons[i][j].config(bg="green")
            self.mode = "wall"
        elif self.mode == "goal":
            self.goal = (i, j)
            self.buttons[i][j].config(bg="red")
            self.mode = "wall"
        else:
            self.grid[i][j] = 1 - self.grid[i][j]
            color = "black" if self.grid[i][j] == 1 else "white"
            self.buttons[i][j].config(bg=color)

    def set_start_mode(self):
        self.mode = "start"

    def set_goal_mode(self):
        self.mode = "goal"

    def solve(self):
        if not self.start or not self.goal:
            messagebox.showerror("Error", "Set start and goal first!")
            return

        path = astar(self.grid, self.start, self.goal)

        if not path:
            messagebox.showinfo("Result", "No path found!")
            return

        for i,j in path:
            if (i,j) != self.start and (i,j) != self.goal:
                self.buttons[i][j].config(bg="yellow")

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("A* Maze Solver")
    app = MazeGUI(root)
    root.mainloop()
