import tkinter as tk
from tkinter import messagebox
from collections import deque

# ---------------- BFS WATER JUG SOLVER ---------------- #

def water_jug_bfs(cap1, cap2, target):
    visited = set()
    queue = deque()

    # Store: (jug1, jug2, path)
    queue.append((0, 0, []))

    while queue:
        j1, j2, path = queue.popleft()

        # Skip visited states
        if (j1, j2) in visited:
            continue

        visited.add((j1, j2))

        # Add current state to path
        path = path + [(j1, j2)]

        # Goal condition
        if j1 == target or j2 == target:
            return path

        # Generate next possible states

        next_states = []

        # Fill Jug1
        next_states.append((cap1, j2))

        # Fill Jug2
        next_states.append((j1, cap2))

        # Empty Jug1
        next_states.append((0, j2))

        # Empty Jug2
        next_states.append((j1, 0))

        # Pour Jug1 -> Jug2
        transfer = min(j1, cap2 - j2)
        next_states.append((j1 - transfer, j2 + transfer))

        # Pour Jug2 -> Jug1
        transfer = min(j2, cap1 - j1)
        next_states.append((j1 + transfer, j2 - transfer))

        # Add new states to queue
        for state in next_states:
            if state not in visited:
                queue.append((state[0], state[1], path))

    return None


# ---------------- GUI FUNCTION ---------------- #

def solve_problem():
    try:
        cap1 = int(entry_cap1.get())
        cap2 = int(entry_cap2.get())
        target = int(entry_target.get())

        result_box.delete(1.0, tk.END)

        if target > max(cap1, cap2):
            messagebox.showerror(
                "Error",
                "Target cannot be greater than jug capacities."
            )
            return

        solution = water_jug_bfs(cap1, cap2, target)

        if solution:
            result_box.insert(tk.END, "BFS Solution Path:\n\n")

            for step, state in enumerate(solution):
                result_box.insert(
                    tk.END,
                    f"Step {step}: Jug1 = {state[0]}L, Jug2 = {state[1]}L\n"
                )
        else:
            result_box.insert(tk.END, "No Solution Found.")

    except ValueError:
        messagebox.showerror(
            "Input Error",
            "Please enter valid integer values."
        )


# ---------------- GUI WINDOW ---------------- #

root = tk.Tk()
root.title("Water Jug Problem - BFS")
root.geometry("650x500")
root.config(bg="#f2f2f2")

# Title
title = tk.Label(
    root,
    text="Water Jug Problem using Breadth First Search (BFS)",
    font=("Arial", 16, "bold"),
    bg="#f2f2f2",
    fg="darkgreen"
)
title.pack(pady=10)

# Jug 1 Capacity
frame1 = tk.Frame(root, bg="#f2f2f2")
frame1.pack(pady=5)

tk.Label(
    frame1,
    text="Jug 1 Capacity:",
    font=("Arial", 12),
    bg="#f2f2f2"
).pack(side=tk.LEFT)

entry_cap1 = tk.Entry(frame1, font=("Arial", 12))
entry_cap1.pack(side=tk.LEFT)

# Jug 2 Capacity
frame2 = tk.Frame(root, bg="#f2f2f2")
frame2.pack(pady=5)

tk.Label(
    frame2,
    text="Jug 2 Capacity:",
    font=("Arial", 12),
    bg="#f2f2f2"
).pack(side=tk.LEFT)

entry_cap2 = tk.Entry(frame2, font=("Arial", 12))
entry_cap2.pack(side=tk.LEFT)

# Target Amount
frame3 = tk.Frame(root, bg="#f2f2f2")
frame3.pack(pady=5)

tk.Label(
    frame3,
    text="Target Amount:",
    font=("Arial", 12),
    bg="#f2f2f2"
).pack(side=tk.LEFT)

entry_target = tk.Entry(frame3, font=("Arial", 12))
entry_target.pack(side=tk.LEFT)

# Solve Button
solve_btn = tk.Button(
    root,
    text="Solve Using BFS",
    font=("Arial", 12, "bold"),
    bg="darkgreen",
    fg="white",
    padx=10,
    pady=5,
    command=solve_problem
)
solve_btn.pack(pady=15)

# Result Box
result_box = tk.Text(
    root,
    width=70,
    height=15,
    font=("Courier New", 11)
)
result_box.pack(pady=10)

# Run Application
root.mainloop()

# # Experiment: Solving the Water Jug Problem using Breadth First Search (BFS)

# ## Aim

# To implement the Water Jug Problem using the Breadth First Search (BFS) algorithm in Python with a graphical user interface using the Tkinter library.

# ---

# # Problem Statement

# The objective of this experiment is to solve the Water Jug Problem using the Breadth First Search (BFS) algorithm. Given two water jugs with fixed capacities and a target quantity of water, the program determines the shortest sequence of operations required to obtain the target amount using valid operations such as filling, emptying, and transferring water between the jugs.

# ---

# # Theory

# ## Introduction to the Water Jug Problem

# The Water Jug Problem is a classical Artificial Intelligence and state-space search problem.

# The problem consists of:

# * Two jugs having fixed capacities
# * An unlimited water source
# * A target amount of water to measure

# The allowed operations are:

# 1. Fill a jug completely
# 2. Empty a jug completely
# 3. Pour water from one jug to another

# The objective is to achieve the target amount in either jug.

# ---

# # Breadth First Search (BFS)

# The implemented solution uses the **Breadth First Search (BFS)** algorithm.

# BFS is a graph traversal algorithm that explores all neighboring states level by level before moving deeper into the search tree.

# Unlike DFS, BFS guarantees:

# * The shortest path solution
# * Minimum number of operations

# The algorithm uses:

# * A **queue** for traversal
# * A **visited set** to avoid revisiting states

# ---

# # State Space Representation

# Each state is represented as:

# (J_1, J_2)

# where:

# * (J_1) = water quantity in Jug1
# * (J_2) = water quantity in Jug2

# Example:

# ```text id="xvk1a8"
# (4, 2)
# ```

# means:

# * Jug1 contains 4 liters
# * Jug2 contains 2 liters

# ---

# # Operations Performed

# The algorithm generates the following possible next states:

# 1. Fill Jug1
# 2. Fill Jug2
# 3. Empty Jug1
# 4. Empty Jug2
# 5. Pour Jug1 → Jug2
# 6. Pour Jug2 → Jug1

# ---

# # Working of the Algorithm

# The BFS algorithm starts from the initial state:

# ```text id="x3v5m0"
# (0, 0)
# ```

# The algorithm:

# * Removes the first state from the queue
# * Checks whether the target amount is achieved
# * Generates all possible next states
# * Adds unvisited states to the queue
# * Repeats the process until the target is found

# Because BFS explores states level by level, the first solution found is the shortest possible solution.

# ---

# # Time Complexity

# Let:

# * (C_1) = capacity of Jug1
# * (C_2) = capacity of Jug2

# Maximum possible states:

# (C_1 + 1)(C_2 + 1)

# Therefore:

# ### Time Complexity

# [
# O(C_1 \times C_2)
# ]

# ### Space Complexity

# [
# O(C_1 \times C_2)
# ]

# due to storage of visited states and queue elements.

# ---

# # Relevance in Artificial Intelligence

# The Water Jug Problem demonstrates several important AI concepts:

# * State-space search
# * Graph traversal
# * Problem decomposition
# * Shortest path finding
# * Search optimization

# Applications include:

# * Robotics
# * Navigation systems
# * Resource allocation
# * Automated planning systems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept:

#    * Jug1 capacity
#    * Jug2 capacity
#    * Target quantity
# 3. Initialize:

#    * Queue
#    * Visited state set
# 4. Insert initial state `(0,0)` into the queue.
# 5. Repeat until queue becomes empty:

#    * Remove front state from queue.
#    * Check if target amount is reached.
#    * Generate all possible next states.
#    * Add unvisited states into the queue.
# 6. If target state is found:

#    * Display the solution path.
# 7. Otherwise:

#    * Display “No Solution Found”.
# 8. End the program.

# ---

# # Pseudocode

# ```text id="6bq1n7"
# START

# INPUT jug1_capacity
# INPUT jug2_capacity
# INPUT target

# CREATE queue
# CREATE visited set

# ADD initial state (0,0) to queue

# WHILE queue is not empty

#     REMOVE front state

#     IF state already visited
#         CONTINUE

#     MARK state as visited

#     IF target achieved
#         RETURN solution path

#     GENERATE possible next states:

#         Fill Jug1
#         Fill Jug2
#         Empty Jug1
#         Empty Jug2
#         Pour Jug1 -> Jug2
#         Pour Jug2 -> Jug1

#     ADD unvisited states to queue

# IF no solution found
#     DISPLAY "No Solution"

# STOP
# ```

# ---

# # Diagram

# ## BFS State Space Traversal

# ```text id="2h4a2d"
#                  ┌──────────────┐
#                  │   Start      │
#                  └──────┬───────┘
#                         │
#                         ▼
#                  ┌──────────────┐
#                  │ State (0,0)  │
#                  └──────┬───────┘
#                         │
#           ┌─────────────┼─────────────┐
#           ▼             ▼             ▼
#       Fill J1       Fill J2      Other States
#           │             │
#           ▼             ▼
#        (C1,0)        (0,C2)
#           │             │
#           └──────┬──────┘
#                  ▼
#          Add States to Queue
#                  │
#                  ▼
#         Target State Reached?
#             ┌────┴────┐
#             │ Yes     │ No
#             ▼         ▼
#       Display Path   Continue BFS
# ```

# ---

# # Expected Output

# ## Sample Input

# ```text id="5km4m1"
# Jug1 Capacity = 4
# Jug2 Capacity = 3
# Target Amount = 2
# ```

# ---

# # Sample Output

# ```text id="otut4d"
# BFS Solution Path:

# Step 0: Jug1 = 0L, Jug2 = 0L
# Step 1: Jug1 = 0L, Jug2 = 3L
# Step 2: Jug1 = 3L, Jug2 = 0L
# Step 3: Jug1 = 3L, Jug2 = 3L
# Step 4: Jug1 = 4L, Jug2 = 2L
# ```

# Target amount `2L` is successfully obtained in Jug2.

# ---

# # GUI Representation

# ```text id="qavpkr"
# Graphical interface displaying:
# - Input fields for jug capacities
# - Target amount field
# - BFS Solve button
# - Solution steps displayed in output box
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Water Jug Problem using the Breadth First Search (BFS) algorithm. The program systematically explores all possible states level by level and guarantees the shortest solution path. The implementation provides practical understanding of graph traversal, queue-based search, state-space representation, and problem-solving techniques used in Artificial Intelligence.
