import tkinter as tk
import heapq

# ---------------- GRID ----------------
grid = [
    [0,0,0,0,0],
    [1,1,0,1,0],
    [0,0,0,0,0],
    [0,1,1,0,1],
    [0,0,0,0,0]
]

ROWS, COLS = 5, 5
start = (0,0)
goal = (4,4)

# ---------------- HEURISTIC ----------------
def heuristic(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

# ---------------- A* SEARCH ----------------
def a_star():
    pq = []
    g_cost = {start: 0}
    parent = {}
    counter = 0

    heapq.heappush(pq, (heuristic(start, goal), counter, start))

    visited = set()

    while pq:
        f, _, current = heapq.heappop(pq)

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

        x,y = current
        for dx,dy in [(0,1),(1,0),(0,-1),(-1,0)]:
            nx,ny = x+dx,y+dy

            if 0<=nx<ROWS and 0<=ny<COLS:
                if grid[nx][ny]==0:
                    new_g = g_cost[current] + 1

                    if (nx,ny) not in g_cost or new_g < g_cost[(nx,ny)]:
                        g_cost[(nx,ny)] = new_g
                        parent[(nx,ny)] = current
                        counter += 1

                        heapq.heappush(
                            pq,
                            (new_g + heuristic((nx,ny),goal),
                             counter,
                             (nx,ny))
                        )
    return None

# ---------------- GUI ----------------
root = tk.Tk()
root.title("A* Robot Navigation")

cells = [[tk.Label(root,width=6,height=3,relief="solid")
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
        cells[i][j].grid(row=i,column=j)

step_label = tk.Label(root,text="Steps: 0",font=("Arial",14))
step_label.grid(row=ROWS,columnspan=COLS)

path = []
step_index = 0

# ---------------- ANIMATION ----------------
def animate():
    global step_index

    if step_index >= len(path):
        return

    x,y = path[step_index]

    if (x,y) != start and (x,y) != goal:
        cells[x][y].config(bg="yellow")

    step_label.config(text=f"Steps: {step_index}")

    step_index += 1
    root.after(400, animate)

# ---------------- RUN ----------------
def run():
    global path, step_index

    # reset grid colors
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

    path = a_star()

    if not path:
        step_label.config(text="No Path Found")
        return

    step_index = 0
    animate()

# ---------------- BUTTON ----------------
tk.Button(root,text="Find Path (A*)",command=run)\
    .grid(row=ROWS+1,columnspan=COLS)

root.mainloop()

# # Experiment: Robot Navigation Problem using A* Algorithm

# ## Aim

# To implement the Robot Navigation problem using the A* (A-Star) search algorithm in Python and visualize the optimal path traversal using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to develop a robot navigation system using the A* search algorithm. The robot must move from a start position to a goal position in a grid environment while avoiding obstacles. The algorithm determines the optimal path using heuristic estimation and path cost calculation.

# ---

# # Theory

# ## Introduction to Robot Navigation

# Robot Navigation is an Artificial Intelligence pathfinding problem in which a robot moves through an environment to reach a target destination.

# The environment contains:

# * Free cells
# * Obstacles
# * Start position
# * Goal position

# The robot can move in four directions:

# * Up
# * Down
# * Left
# * Right

# The objective is to find the shortest possible path efficiently.

# ---

# # Grid Representation

# The environment is represented using a matrix.

# ```text id="3gw3hg"
# 0 → Free Cell
# 1 → Obstacle
# ```

# Example Grid:

# ```text id="4h9ywp"
# -------------------------
# | S |   |   |   |   |
# -------------------------
# | X | X |   | X |   |
# -------------------------
# |   |   |   |   |   |
# -------------------------
# |   | X | X |   | X |
# -------------------------
# |   |   |   |   | G |
# -------------------------
# ```

# where:

# * `S` = Start Node
# * `G` = Goal Node
# * `X` = Obstacle

# ---

# # A* Search Algorithm

# A* (A-Star) is an informed search algorithm that combines:

# * Actual path cost
# * Estimated heuristic cost

# The evaluation function is:

# f(n)=g(n)+h(n)

# where:

# * (g(n)) = actual distance from start node
# * (h(n)) = estimated distance to goal
# * (f(n)) = total estimated cost

# The algorithm always selects the node with the minimum (f(n)).

# ---

# # Heuristic Function

# The program uses the **Manhattan Distance Heuristic**.

# The heuristic is calculated as:

# h(n)=|x_1-x_2|+|y_1-y_2|

# where:

# * ((x_1,y_1)) = current node coordinates
# * ((x_2,y_2)) = goal node coordinates

# This heuristic estimates the shortest distance between two points in a grid.

# ---

# # Working of the Algorithm

# The algorithm performs the following operations:

# 1. Insert the start node into the priority queue.
# 2. Compute:

#    * (g(n))
#    * (h(n))
#    * (f(n))
# 3. Remove the node with minimum (f(n)).
# 4. Check whether the goal node is reached.
# 5. Generate neighboring nodes.
# 6. Ignore:

#    * Obstacles
#    * Invalid positions
# 7. Update costs for neighboring nodes.
# 8. Insert valid neighboring nodes into the priority queue.
# 9. Repeat until:

#    * Goal node is reached, or
#    * No path exists.

# ---

# # Path Reconstruction

# The algorithm stores parent information for each node.

# When the goal node is reached:

# * The final path is reconstructed by tracing parent nodes backward from goal to start.

# ---

# # Time Complexity

# Let:

# * (V) = number of vertices (grid cells)
# * (E) = number of edges

# Worst-case complexity:

# [
# O(E \log V)
# ]

# because priority queue operations require logarithmic time.

# Space complexity:

# [
# O(V)
# ]

# for storing:

# * visited nodes
# * path costs
# * parent nodes

# ---

# # Advantages of A* Algorithm

# * Finds optimal shortest path
# * Efficient heuristic-based search
# * Faster than uninformed search
# * Widely used in navigation systems

# ---

# # Relevance in Artificial Intelligence

# Robot Navigation demonstrates important AI concepts such as:

# * Heuristic search
# * Pathfinding
# * State-space exploration
# * Autonomous navigation
# * Intelligent decision making

# Applications include:

# * Autonomous robots
# * GPS systems
# * Drone navigation
# * Video game AI
# * Warehouse automation

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define the grid environment.
# 3. Mark:

#    * Start node
#    * Goal node
#    * Obstacles
# 4. Insert the start node into the priority queue.
# 5. Calculate:

#    * (g(n))
#    * (h(n))
#    * (f(n))
# 6. Repeat until queue becomes empty:

#    * Remove node with smallest (f(n))
#    * Check goal condition
#    * Generate neighboring nodes
#    * Ignore obstacles
#    * Update path costs
#    * Insert valid neighbors into queue
# 7. Reconstruct the final path.
# 8. Display path animation.
# 9. End the program.

# ---

# # Pseudocode

# ```text id="y7n8vc"
# START

# DEFINE grid

# DEFINE start node
# DEFINE goal node

# FUNCTION heuristic(node, goal)

#     RETURN Manhattan distance

# FUNCTION A_star()

#     CREATE priority queue

#     INSERT start node

#     WHILE queue not empty

#         REMOVE node with minimum f(n)

#         IF node == goal
#             RECONSTRUCT path
#             RETURN path

#         GENERATE neighboring nodes

#         FOR each valid neighbor

#             CALCULATE g(n)

#             CALCULATE h(n)

#             CALCULATE f(n)

#             INSERT neighbor into queue

#     RETURN failure

# DISPLAY path animation

# STOP
# ```

# ---

# # Diagram

# ## A* Robot Navigation Flow

# ```text id="6x7wha"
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
#                     Calculate f(n)
#                                │
#                                ▼
#                      Insert into Queue
# ```

# ---

# # Expected Output

# ## Initial Grid

# ```text id="b1a8zk"
# -------------------------
# | S |   |   |   |   |
# -------------------------
# | X | X |   | X |   |
# -------------------------
# |   |   |   |   |   |
# -------------------------
# |   | X | X |   | X |
# -------------------------
# |   |   |   |   | G |
# -------------------------
# ```

# ---

# # Path Traversal

# ```text id="v4q2mn"
# Yellow-colored cells indicate the optimal
# path traversed by the robot.
# ```

# ---

# # Final Output

# ```text id="4q6fyt"
# Optimal Path Found Successfully
# Steps: 8
# ```

# ---

# # GUI Representation

# ```text id="g2n5pd"
# Graphical interface displaying:
# - Grid environment
# - Obstacles in black
# - Start node in blue
# - Goal node in green
# - Optimal path animation in yellow
# - Step counter
# - Find Path (A*) button
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Robot Navigation problem using the A* algorithm. The algorithm efficiently combines actual path cost and heuristic estimation to determine the optimal path from the start node to the goal node while avoiding obstacles. The Manhattan Distance heuristic improves search efficiency and guarantees an optimal solution. The graphical visualization enhances understanding of heuristic pathfinding and intelligent navigation techniques used in Artificial Intelligence applications.
