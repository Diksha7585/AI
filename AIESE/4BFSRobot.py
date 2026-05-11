import tkinter as tk
import heapq

# ---------------- GRID ----------------
grid = [
    [0,0,0,0],
    [1,1,0,1],
    [0,0,0,0],
    [0,1,1,0]
]

ROWS, COLS = 4, 4
start = (0,0)
goal = (3,3)

# ---------------- HEURISTIC ----------------
def heuristic(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

# ---------------- BEST FIRST SEARCH ----------------
def best_first_search():
    pq = []
    visited = set()
    parent = {}
    counter = 0

    heapq.heappush(pq, (heuristic(start, goal), counter, start))

    while pq:
        _, _, current = heapq.heappop(pq)

        if current == goal:
            # reconstruct path
            path = []
            while current in parent:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            return path

        visited.add(current)

        x, y = current
        for dx, dy in [(0,1),(1,0),(0,-1),(-1,0)]:
            nx, ny = x+dx, y+dy

            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if grid[nx][ny] == 0 and (nx, ny) not in visited:
                    parent[(nx, ny)] = current
                    counter += 1
                    heapq.heappush(
                        pq,
                        (heuristic((nx, ny), goal), counter, (nx, ny))
                    )

    return None

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Robot Navigation - Best First Search")

cells = [[tk.Label(root, width=6, height=3, relief="solid")
          for _ in range(COLS)] for _ in range(ROWS)]

for i in range(ROWS):
    for j in range(COLS):
        if grid[i][j] == 1:
            color = "black"
        else:
            color = "white"

        if (i,j) == start:
            color = "blue"
        if (i,j) == goal:
            color = "green"

        cells[i][j].config(bg=color)
        cells[i][j].grid(row=i, column=j)

step_label = tk.Label(root, text="Steps: 0", font=("Arial", 14))
step_label.grid(row=ROWS, columnspan=COLS)

path = []
step_index = 0

# ---------------- ANIMATION ----------------
def animate():
    global step_index

    if step_index >= len(path):
        return

    x, y = path[step_index]

    if (x,y) != start and (x,y) != goal:
        cells[x][y].config(bg="yellow")

    step_label.config(text=f"Steps: {step_index}")

    step_index += 1
    root.after(500, animate)

# ---------------- RUN ----------------
def run():
    global path, step_index

    # reset colors
    for i in range(ROWS):
        for j in range(COLS):
            if grid[i][j] == 1:
                cells[i][j].config(bg="black")
            else:
                cells[i][j].config(bg="white")

            if (i,j) == start:
                cells[i][j].config(bg="blue")
            if (i,j) == goal:
                cells[i][j].config(bg="green")

    path = best_first_search()

    if not path:
        step_label.config(text="No Path Found")
        return

    step_index = 0
    animate()

# ---------------- BUTTON ----------------
tk.Button(root, text="Find Path", command=run).grid(row=ROWS+1, columnspan=COLS)

root.mainloop()

# # Experiment: Robot Navigation Problem using Best First Search Algorithm

# ## Aim

# To implement the Robot Navigation problem using the Best First Search algorithm in Python and visualize the shortest path traversal using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to develop a robot navigation system using the Best First Search algorithm. The robot must move from a starting position to a goal position in a grid environment while avoiding obstacles. The algorithm selects the most promising path using a heuristic function.

# ---

# # Theory

# ## Introduction to Robot Navigation

# Robot Navigation is a pathfinding problem in Artificial Intelligence where a robot moves through an environment to reach a target location.

# The environment contains:

# * Free cells
# * Obstacles
# * Start position
# * Goal position

# The robot can move:

# * Up
# * Down
# * Left
# * Right

# The objective is to find a valid path from the start node to the goal node efficiently.

# ---

# # Best First Search Algorithm

# Best First Search is an informed search algorithm that expands the node estimated to be closest to the goal.

# The algorithm:

# 1. Uses a heuristic function to estimate cost.
# 2. Stores nodes in a priority queue.
# 3. Always selects the node with the minimum heuristic value.

# The search is greedy because it focuses on the most promising state.

# ---

# # Heuristic Function

# The program uses the **Manhattan Distance Heuristic**.

# The heuristic value is calculated as:

# h(n)=|x_1-x_2|+|y_1-y_2|

# where:

# * ((x_1,y_1)) = current node position
# * ((x_2,y_2)) = goal node position

# A smaller heuristic value indicates that the node is closer to the goal.

# ---

# # Grid Representation

# The grid is represented using a matrix.

# ```text id="j6by2p"
# 0 → Free Path
# 1 → Obstacle
# ```

# Example Grid:

# ```text id="lz1ccj"
# -------------
# | S |   |   |   |
# -------------
# | X | X |   | X |
# -------------
# |   |   |   |   |
# -------------
# |   | X | X | G |
# -------------
# ```

# where:

# * `S` = Start Node
# * `G` = Goal Node
# * `X` = Obstacle

# ---

# # Working of the Algorithm

# The algorithm works as follows:

# 1. Insert the start node into a priority queue.
# 2. Remove the node with minimum heuristic value.
# 3. Check whether the goal node is reached.
# 4. Generate neighboring nodes:

#    * Up
#    * Down
#    * Left
#    * Right
# 5. Ignore:

#    * Obstacles
#    * Visited nodes
# 6. Insert valid neighboring nodes into the priority queue.
# 7. Continue until:

#    * Goal node is reached, or
#    * No path exists.

# ---

# # Path Reconstruction

# The algorithm stores parent nodes.

# Once the goal node is found:

# * The path is reconstructed by tracing parent nodes backward from goal to start.

# ---

# # Time Complexity

# Let:

# * (V) = number of vertices (grid cells)
# * (E) = number of edges (possible movements)

# Worst-case complexity:

# [
# O(E \log V)
# ]

# due to priority queue operations.

# Space complexity:

# [
# O(V)
# ]

# for storing visited nodes and parent information.

# ---

# # Relevance in Artificial Intelligence

# Robot Navigation demonstrates important AI concepts such as:

# * Heuristic search
# * Pathfinding
# * State-space exploration
# * Autonomous decision making
# * Graph traversal

# Applications include:

# * Autonomous robots
# * GPS navigation
# * Game AI
# * Drone path planning
# * Automated warehouse systems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define the grid environment.
# 3. Mark:

#    * Obstacles
#    * Start node
#    * Goal node
# 4. Insert the start node into the priority queue.
# 5. Repeat until the queue becomes empty:

#    * Remove the best node.
#    * Check if goal is reached.
#    * Generate neighboring nodes.
#    * Ignore invalid or visited nodes.
#    * Store parent information.
#    * Insert valid nodes into the queue.
# 6. Reconstruct the final path.
# 7. Display the path graphically.
# 8. End the program.

# ---

# # Pseudocode

# ```text id="prndj6"
# START

# DEFINE grid

# DEFINE start node
# DEFINE goal node

# FUNCTION heuristic(node, goal)

#     RETURN Manhattan distance

# FUNCTION best_first_search()

#     CREATE priority queue

#     INSERT start node

#     WHILE queue not empty

#         REMOVE node with minimum heuristic

#         IF node == goal
#             RECONSTRUCT path
#             RETURN path

#         MARK node as visited

#         GENERATE neighboring nodes

#         FOR each valid neighbor

#             IF not obstacle AND not visited

#                 STORE parent

#                 INSERT into priority queue

#     RETURN failure

# DISPLAY path graphically

# STOP
# ```

# ---

# # Diagram

# ## Robot Navigation Search Flow

# ```text id="x8b7zq"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#            ┌────────────────────────┐
#            │ Insert Start Node      │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Remove Best Node       │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Goal Reached ?         │
#            └──────┬─────────┬───────┘
#                   │Yes      │No
#                   ▼         ▼
#          Reconstruct      Generate
#              Path         Neighbors
#                                │
#                                ▼
#                     Insert Valid Nodes
#                         into Queue
# ```

# ---

# # Expected Output

# ## Initial Grid

# ```text id="d31r0o"
# -------------
# | S |   |   |   |
# -------------
# | X | X |   | X |
# -------------
# |   |   |   |   |
# -------------
# |   | X | X | G |
# -------------
# ```

# ---

# # Path Traversal

# ```text id="s2g6nk"
# Yellow-colored cells indicate the path
# traversed by the robot toward the goal node.
# ```

# ---

# # Final Output

# ```text id="mk5n4j"
# Path Found Successfully
# Steps: 6
# ```

# ---

# # GUI Representation

# ```text id="yyc8g5"
# Graphical interface displaying:
# - Grid environment
# - Obstacles in black
# - Start node in blue
# - Goal node in green
# - Path traversal animation in yellow
# - Step counter
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Robot Navigation problem using the Best First Search algorithm. The algorithm intelligently selects the most promising nodes using the Manhattan Distance heuristic and efficiently finds a valid path while avoiding obstacles. The graphical animation enhances understanding of heuristic-based pathfinding and search strategies used in Artificial Intelligence applications.
