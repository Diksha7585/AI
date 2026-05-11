import tkinter as tk
import heapq

# ---------------- GRAPH (WITH COSTS) ----------------
graph = {
    'A': [('B',4), ('C',3)],
    'B': [('D',5), ('E',12)],
    'C': [('F',7)],
    'D': [],
    'E': [],
    'F': []
}

# Heuristic (estimated distance to goal F)
heuristic = {
    'A':10,
    'B':8,
    'C':5,
    'D':7,
    'E':3,
    'F':0
}

start = 'A'
goal = 'F'

# ---------------- A* SEARCH ----------------
def a_star():
    pq = []
    g_cost = {start: 0}
    parent = {}
    counter = 0

    heapq.heappush(pq, (heuristic[start], counter, start))

    visited = set()

    while pq:
        f, _, current = heapq.heappop(pq)

        if current == goal:
            # reconstruct path
            path = []
            cost = g_cost[current]

            while current in parent:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()

            return path, cost

        visited.add(current)

        for neighbor, weight in graph[current]:
            new_g = g_cost[current] + weight

            if neighbor not in g_cost or new_g < g_cost[neighbor]:
                g_cost[neighbor] = new_g
                parent[neighbor] = current
                counter += 1

                heapq.heappush(
                    pq,
                    (new_g + heuristic[neighbor],
                     counter,
                     neighbor)
                )
    return None, None

# ---------------- GUI ----------------
root = tk.Tk()
root.title("A* Cities Distance")

canvas = tk.Canvas(root, width=500, height=350, bg="white")
canvas.pack()

# Node positions
pos = {
    'A': (50,150),
    'B': (180,50),
    'C': (180,250),
    'D': (350,30),
    'E': (350,120),
    'F': (350,250)
}

# Draw edges
edges = [
    ('A','B'), ('A','C'),
    ('B','D'), ('B','E'),
    ('C','F')
]

line_ids = {}

for u,v in edges:
    x1,y1 = pos[u]
    x2,y2 = pos[v]
    line = canvas.create_line(x1,y1,x2,y2,width=2)
    line_ids[(u,v)] = line

# Draw nodes
for node,(x,y) in pos.items():
    color = "lightblue"
    if node == start:
        color = "blue"
    if node == goal:
        color = "green"

    canvas.create_oval(x-20,y-20,x+20,y+20,fill=color)
    canvas.create_text(x,y,text=node,fill="white")

# Label
result_label = tk.Label(root,text="Click Run",font=("Arial",14))
result_label.pack()

# ---------------- RUN ----------------
def run():
    path, cost = a_star()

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
        text=f"Path: {' → '.join(path)} | Cost: {cost} | Steps: {len(path)-1}"
    )

# Button
tk.Button(root,text="Run A*",command=run).pack()

root.mainloop()

# # Experiment: Cities Distance Problem using A* Algorithm

# ## Aim

# To implement the A* (A-Star) search algorithm for solving the Cities Distance (Shortest Path) problem in Python and visualize the optimal path traversal using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to determine the shortest path between two cities using the A* search algorithm. The program represents cities as graph nodes and road distances as weighted edges. The algorithm calculates the optimal route from the start city to the destination city using path cost and heuristic estimation.

# ---

# # Theory

# ## Introduction to Cities Distance Problem

# The Cities Distance problem is a graph traversal and shortest path problem in Artificial Intelligence.

# The problem consists of:

# * Cities represented as nodes
# * Roads represented as weighted edges
# * A start city
# * A goal city

# The objective is to find the minimum-cost path between the source and destination.

# ---

# # Graph Representation

# The graph is represented using an adjacency list.

# Example:

# ```text id="x3n7bz"
# A → B (4), C (3)
# B → D (5), E (12)
# C → F (7)
# ```

# where:

# * Nodes represent cities
# * Edge weights represent travel cost or distance

# ---

# # A* Search Algorithm

# A* (A-Star) is a heuristic search algorithm used for optimal pathfinding.

# The evaluation function is:

# f(n)=g(n)+h(n)

# where:

# * (g(n)) = actual cost from start node
# * (h(n)) = estimated cost to goal node
# * (f(n)) = estimated total cost

# The node with the smallest (f(n)) value is explored first.

# ---

# # Heuristic Function

# The program uses predefined heuristic values representing estimated distance from each city to the goal city.

# Example:

# ```text id="t7w4qs"
# h(A)=10
# h(B)=8
# h(C)=5
# h(F)=0
# ```

# The heuristic guides the search toward the goal efficiently.

# ---

# # Working of the Algorithm

# The A* algorithm performs the following operations:

# 1. Insert the start city into the priority queue.
# 2. Calculate:

#    * Actual path cost
#    * Heuristic value
#    * Total estimated cost
# 3. Remove the city with minimum (f(n)).
# 4. Check whether the goal city is reached.
# 5. Explore neighboring cities.
# 6. Update path costs if a shorter path is found.
# 7. Store parent information for path reconstruction.
# 8. Repeat until:

#    * Goal city is reached, or
#    * No valid path exists.

# ---

# # Path Cost Calculation

# The actual cost is calculated using:

# g(n)=\sum \text{edge weights}

# The total estimated cost becomes:

# f(n)=g(n)+h(n)

# ---

# # Time Complexity

# Worst-case complexity:

# [
# O(E \log V)
# ]

# where:

# * (V) = number of vertices
# * (E) = number of edges

# Priority queue operations require logarithmic time.

# Space complexity:

# [
# O(V)
# ]

# for storing:

# * path costs
# * visited nodes
# * parent information

# ---

# # Advantages of A* Algorithm

# * Guarantees optimal shortest path
# * Efficient heuristic-guided search
# * Faster than uninformed search techniques
# * Suitable for weighted graph problems

# ---

# # Relevance in Artificial Intelligence

# The Cities Distance problem demonstrates important AI concepts such as:

# * Heuristic search
# * Graph traversal
# * Path optimization
# * Intelligent routing
# * Decision-making systems

# Applications include:

# * GPS navigation
# * Route optimization
# * Network routing
# * Transportation systems
# * Logistics planning

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define graph nodes and edge costs.
# 3. Define heuristic values.
# 4. Insert the start node into the priority queue.
# 5. Calculate:

#    * (g(n))
#    * (h(n))
#    * (f(n))
# 6. Repeat until queue becomes empty:

#    * Remove node with smallest (f(n))
#    * Check goal condition
#    * Explore neighboring nodes
#    * Update path costs
#    * Store parent nodes
#    * Insert neighbors into queue
# 7. Reconstruct the shortest path.
# 8. Display the final route and total cost.
# 9. End the program.

# ---

# # Pseudocode

# ```text id="v8x2mc"
# START

# DEFINE graph
# DEFINE heuristic values

# FUNCTION A_star()

#     CREATE priority queue

#     INSERT start node

#     WHILE queue not empty

#         REMOVE node with minimum f(n)

#         IF goal reached

#             RECONSTRUCT path

#             RETURN path

#         FOR each neighboring node

#             CALCULATE new path cost

#             IF shorter path found

#                 UPDATE cost

#                 STORE parent

#                 INSERT into queue

# DISPLAY shortest path

# STOP
# ```

# ---

# # Diagram

# ## A* Search Flow for Cities Distance Problem

# ```text id="m4k2wd"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#            ┌────────────────────────┐
#            │ Insert Start City      │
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
#           Reconstruct      Explore
#              Path         Neighbors
#                                │
#                                ▼
#                     Calculate f(n)
#                                │
#                                ▼
#                      Insert into Queue
# ```

# ---

# # Graph Diagram

# ```text id="d6f1rz"
#           A
#         /   \
#       4/     \3
#       B       C
#      / \       \
#    5/  12\      \7
#    D      E      F
# ```

# ---

# # Expected Output

# ## Initial Graph

# ```text id="u7g5pz"
# Start Node : A
# Goal Node  : F
# ```

# ---

# # Path Traversal

# ```text id="q2m4ky"
# Highlighted red edges represent the
# optimal shortest path selected by A*.
# ```

# ---

# # Final Output

# ```text id="h5y8wb"
# Path : A → C → F
# Cost : 10
# Steps: 2
# ```

# ---

# # GUI Representation

# ```text id="r9v3na"
# Graphical interface displaying:
# - Cities as nodes
# - Roads as weighted edges
# - Start node in blue
# - Goal node in green
# - Optimal path highlighted in red
# - Total path cost
# - Step count
# - Run A* button
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the A* algorithm for solving the Cities Distance shortest path problem. The algorithm efficiently combines actual path cost and heuristic estimation to determine the optimal route between cities. The heuristic-guided search significantly improves performance and guarantees the shortest path solution. The graphical visualization enhances understanding of graph traversal, path optimization, and intelligent routing techniques used in Artificial Intelligence systems.
