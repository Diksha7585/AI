import tkinter as tk
import heapq

# ---------------- GRAPH ----------------
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

# Heuristic (distance to goal F)
heuristic = {
    'A': 10,
    'B': 8,
    'C': 5,
    'D': 7,
    'E': 3,
    'F': 0
}

start = 'A'
goal = 'F'

# ---------------- BEST FIRST SEARCH ----------------
def best_first_search():
    pq = []
    visited = set()
    parent = {}
    counter = 0

    heapq.heappush(pq, (heuristic[start], counter, start))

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

        for neighbor in graph[current]:
            if neighbor not in visited:
                parent[neighbor] = current
                counter += 1
                heapq.heappush(
                    pq,
                    (heuristic[neighbor], counter, neighbor)
                )

    return None

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Cities Distance - Best First Search")

canvas = tk.Canvas(root, width=500, height=350, bg="white")
canvas.pack()

# Node positions
pos = {
    'A': (50, 150),
    'B': (180, 50),
    'C': (180, 250),
    'D': (350, 30),
    'E': (350, 120),
    'F': (350, 250)
}

# Draw edges
edges = [
    ('A','B'), ('A','C'),
    ('B','D'), ('B','E'),
    ('C','F')
]

line_ids = {}

for u, v in edges:
    x1, y1 = pos[u]
    x2, y2 = pos[v]
    line = canvas.create_line(x1, y1, x2, y2, width=2)
    line_ids[(u,v)] = line

# Draw nodes
node_ids = {}

for node, (x,y) in pos.items():
    color = "lightblue"
    if node == start:
        color = "blue"
    if node == goal:
        color = "green"

    oval = canvas.create_oval(x-20, y-20, x+20, y+20, fill=color)
    text = canvas.create_text(x, y, text=node, fill="white")
    node_ids[node] = oval

# Label
result_label = tk.Label(root, text="Click Run", font=("Arial", 14))
result_label.pack()

# ---------------- RUN ----------------
def run():
    path = best_first_search()

    # reset edges
    for line in line_ids.values():
        canvas.itemconfig(line, fill="black", width=2)

    if not path:
        result_label.config(text="No Path Found")
        return

    # highlight path
    for i in range(len(path)-1):
        u = path[i]
        v = path[i+1]

        if (u,v) in line_ids:
            canvas.itemconfig(line_ids[(u,v)], fill="red", width=4)

    result_label.config(
        text=f"Path: {' → '.join(path)} | Steps: {len(path)-1}"
    )

# Button
tk.Button(root, text="Run Search", command=run).pack()

root.mainloop()

# # Experiment: Cities Distance Problem using Best First Search Algorithm

# ## Aim

# To implement the Cities Distance problem using the Best First Search algorithm in Python and visualize the shortest path traversal between cities using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to find the optimal path between cities using the Best First Search algorithm. The program represents cities as graph nodes and selects the most promising city based on heuristic values indicating estimated distance from the goal city.

# ---

# # Theory

# ## Introduction to the Cities Distance Problem

# The Cities Distance problem is a graph traversal and pathfinding problem in Artificial Intelligence.

# The problem consists of:

# * Cities represented as nodes
# * Roads represented as edges
# * A start city
# * A destination city

# The objective is to determine a path from the start city to the goal city efficiently.

# ---

# # Graph Representation

# The cities are represented using a graph structure.

# Example:

# ```text id="8zjlwm"
# A → B, C
# B → D, E
# C → F
# ```

# where:

# * Nodes represent cities
# * Edges represent roads or connections

# ---

# # Best First Search Algorithm

# Best First Search is an informed search algorithm that selects the next node based on heuristic cost.

# The algorithm:

# 1. Uses a priority queue.
# 2. Expands the node with the smallest heuristic value.
# 3. Continues until the goal node is reached.

# The search is greedy because it prioritizes nodes estimated to be closest to the destination.

# ---

# # Heuristic Function

# The heuristic value represents the estimated distance from a city to the goal city.

# Example heuristic values:

# ```text id="4r17af"
# A = 10
# B = 8
# C = 5
# D = 7
# E = 3
# F = 0
# ```

# The goal node always has heuristic value:

# h(goal)=0

# The algorithm selects the node with the smallest heuristic value.

# ---

# # Working of the Algorithm

# The algorithm works as follows:

# 1. Insert the start city into a priority queue.
# 2. Remove the city with minimum heuristic value.
# 3. Check whether the current city is the destination.
# 4. Explore neighboring cities.
# 5. Add unvisited neighboring cities into the priority queue.
# 6. Store parent information for path reconstruction.
# 7. Repeat until the goal city is reached.

# ---

# # Path Reconstruction

# When the destination city is found:

# * Parent nodes are traced backward.
# * The final path is reconstructed from goal to start.

# ---

# # Time Complexity

# Let:

# * (V) = number of vertices (cities)
# * (E) = number of edges (roads)

# Worst-case complexity:

# [
# O(E \log V)
# ]

# because priority queue insertion and removal require logarithmic time.

# Space complexity:

# [
# O(V)
# ]

# for storing visited nodes and parent information.

# ---

# # Relevance in Artificial Intelligence

# The Cities Distance problem demonstrates important AI concepts such as:

# * Graph traversal
# * Heuristic search
# * Pathfinding
# * Search optimization
# * Decision making

# Applications include:

# * GPS navigation systems
# * Route optimization
# * Transportation planning
# * Network routing
# * Logistics systems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define the graph structure.
# 3. Define heuristic values for all cities.
# 4. Insert the start city into the priority queue.
# 5. Repeat until the queue becomes empty:

#    * Remove the city with minimum heuristic value.
#    * Check whether the goal city is reached.
#    * Mark city as visited.
#    * Explore neighboring cities.
#    * Insert unvisited neighbors into the priority queue.
# 6. Reconstruct the path using parent nodes.
# 7. Display the final path graphically.
# 8. End the program.

# ---

# # Pseudocode

# ```text id="3m1hmn"
# START

# DEFINE graph

# DEFINE heuristic values

# DEFINE start city
# DEFINE goal city

# FUNCTION best_first_search()

#     CREATE priority queue

#     INSERT start city

#     WHILE queue not empty

#         REMOVE node with minimum heuristic

#         IF node == goal
#             RECONSTRUCT path
#             RETURN path

#         MARK node as visited

#         FOR each neighboring city

#             IF city not visited

#                 STORE parent

#                 INSERT city into queue

#     RETURN failure

# DISPLAY final path

# STOP
# ```

# ---

# # Diagram

# ## Graph Representation of Cities

# ```text id="g3s94l"
#                  A
#                /   \
#               B     C
#             /   \     \
#            D     E     F
# ```

# ---

# # Best First Search Traversal

# ```text id="9pc0uk"
# Step 1: Start at A
# Step 2: Compare heuristic values of B and C
# Step 3: Select C because h(C)=5
# Step 4: Move to F because h(F)=0
# Goal Reached
# ```

# ---

# # Expected Output

# ## Initial Graph

# ```text id="6g7dqt"
# Cities connected using edges with heuristic values.
# ```

# ---

# # Final Output

# ```text id="9sl6i9"
# Path: A → C → F
# Steps: 2
# ```

# ---

# # GUI Representation

# ```text id="wq2l9f"
# Graphical interface displaying:
# - Cities as nodes
# - Roads as edges
# - Start node in blue
# - Goal node in green
# - Final path highlighted in red
# - Path details and step count
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Cities Distance problem using the Best First Search algorithm. The algorithm intelligently selects cities based on heuristic estimates and efficiently finds a path to the destination. The graphical visualization enhances understanding of heuristic graph traversal and informed search techniques used in Artificial Intelligence and pathfinding applications.
