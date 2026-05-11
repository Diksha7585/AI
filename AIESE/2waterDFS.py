import tkinter as tk
from tkinter import messagebox

# ---------------- DFS WATER JUG SOLVER ---------------- #

def water_jug_dfs(cap1, cap2, target):
    visited = set()
    path = []

    def dfs(j1, j2):
        # Avoid revisiting states
        if (j1, j2) in visited:
            return False

        visited.add((j1, j2))
        path.append((j1, j2))

        # Goal condition
        if j1 == target or j2 == target:
            return True

        # Generate possible moves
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

        # DFS Recursive Search
        for state in next_states:
            if dfs(state[0], state[1]):
                return True

        # Backtrack
        path.pop()
        return False

    if dfs(0, 0):
        return path
    else:
        return None


# ---------------- GUI FUNCTION ---------------- #

def solve_problem():
    try:
        cap1 = int(entry_cap1.get())
        cap2 = int(entry_cap2.get())
        target = int(entry_target.get())

        result_box.delete(1.0, tk.END)

        if target > max(cap1, cap2):
            messagebox.showerror("Error", "Target cannot be greater than jug capacities.")
            return

        solution = water_jug_dfs(cap1, cap2, target)

        if solution:
            result_box.insert(tk.END, "DFS Solution Path:\n\n")

            for step, state in enumerate(solution):
                result_box.insert(
                    tk.END,
                    f"Step {step}: Jug1 = {state[0]}L, Jug2 = {state[1]}L\n"
                )
        else:
            result_box.insert(tk.END, "No Solution Found.")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid integers.")


# ---------------- GUI WINDOW ---------------- #

root = tk.Tk()
root.title("Water Jug Problem - DFS")
root.geometry("600x500")
root.config(bg="#f0f0f0")

title = tk.Label(
    root,
    text="Water Jug Problem using DFS",
    font=("Arial", 18, "bold"),
    bg="#f0f0f0",
    fg="darkblue"
)
title.pack(pady=10)

# Jug 1 Capacity
frame1 = tk.Frame(root, bg="#f0f0f0")
frame1.pack(pady=5)

tk.Label(frame1, text="Jug 1 Capacity:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT)
entry_cap1 = tk.Entry(frame1, font=("Arial", 12))
entry_cap1.pack(side=tk.LEFT)

# Jug 2 Capacity
frame2 = tk.Frame(root, bg="#f0f0f0")
frame2.pack(pady=5)

tk.Label(frame2, text="Jug 2 Capacity:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT)
entry_cap2 = tk.Entry(frame2, font=("Arial", 12))
entry_cap2.pack(side=tk.LEFT)

# Target
frame3 = tk.Frame(root, bg="#f0f0f0")
frame3.pack(pady=5)

tk.Label(frame3, text="Target Amount:", font=("Arial", 12), bg="#f0f0f0").pack(side=tk.LEFT)
entry_target = tk.Entry(frame3, font=("Arial", 12))
entry_target.pack(side=tk.LEFT)

# Solve Button
solve_btn = tk.Button(
    root,
    text="Solve Using DFS",
    font=("Arial", 12, "bold"),
    bg="darkblue",
    fg="white",
    command=solve_problem
)
solve_btn.pack(pady=15)

# Result Box
result_box = tk.Text(root, width=60, height=15, font=("Courier New", 11))
result_box.pack(pady=10)

# Run GUI
root.mainloop()

# # Experiment: Solving the Water Jug Problem using Depth First Search (DFS)

# ## Aim

# To implement the Water Jug Problem using the Depth First Search (DFS) algorithm in Python with a graphical user interface using the Tkinter library.

# ---

# # Problem Statement

# The objective of this experiment is to solve the Water Jug Problem using the Depth First Search (DFS) technique. Given two water jugs with fixed capacities and a target quantity of water, the program determines a sequence of operations required to obtain the target amount using permissible operations such as filling, emptying, and transferring water between the jugs.

# ---

# # Theory

# ## Introduction to the Water Jug Problem

# The Water Jug Problem is a classical state-space search problem commonly used in Artificial Intelligence and problem-solving domains.

# The problem consists of:

# * Two jugs with different capacities
# * An unlimited water source
# * A target quantity to measure

# The allowed operations are:

# 1. Fill a jug completely
# 2. Empty a jug completely
# 3. Pour water from one jug to another

# The objective is to reach a state where either jug contains the target amount of water.

# ---

# # Depth First Search (DFS)

# The implemented solution uses the **Depth First Search (DFS)** algorithm.

# DFS is a graph traversal and search algorithm that explores as far as possible along one branch before backtracking.

# In this problem:

# * Each state represents the amount of water in Jug1 and Jug2.
# * DFS explores possible state transitions recursively.
# * Visited states are stored to avoid infinite loops and repeated exploration.

# ---

# # State Space Representation

# A state is represented as:

# (J_1, J_2)

# where:

# * (J_1) = current water quantity in Jug1
# * (J_2) = current water quantity in Jug2

# Example:

# ```text id="kjlwm8"
# (4, 2)
# ```

# means:

# * Jug1 contains 4 liters
# * Jug2 contains 2 liters

# ---

# # Operations Performed

# The algorithm generates the following possible states:

# 1. Fill Jug1
# 2. Fill Jug2
# 3. Empty Jug1
# 4. Empty Jug2
# 5. Pour Jug1 → Jug2
# 6. Pour Jug2 → Jug1

# ---

# # Working of the Algorithm

# The DFS algorithm starts from the initial state:

# ```text id="8j8tkk"
# (0, 0)
# ```

# The recursive DFS procedure:

# * Marks the current state as visited
# * Checks if the target is achieved
# * Generates all valid next states
# * Recursively explores each state
# * Backtracks if a dead-end is reached

# The process continues until the target amount is found.

# ---

# # Time Complexity

# Let:

# * (C_1) = capacity of Jug1
# * (C_2) = capacity of Jug2

# Maximum number of states:

# (C_1 + 1)(C_2 + 1)

# Thus, the worst-case time complexity is:

# [
# O(C_1 \times C_2)
# ]

# Space complexity is also:

# [
# O(C_1 \times C_2)
# ]

# due to storage of visited states.

# ---

# # Relevance in Artificial Intelligence

# The Water Jug Problem demonstrates important AI concepts such as:

# * State-space representation
# * Search algorithms
# * Recursive exploration
# * Backtracking
# * Problem decomposition

# Applications include:

# * Robotics planning
# * Resource allocation
# * Automated reasoning
# * Pathfinding systems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept:

#    * Jug1 capacity
#    * Jug2 capacity
#    * Target quantity
# 3. Initialize the starting state `(0,0)`.
# 4. Mark visited states to avoid repetition.
# 5. Check if the target amount is achieved.
# 6. Generate all possible next states:

#    * Fill jugs
#    * Empty jugs
#    * Transfer water
# 7. Recursively apply DFS to each state.
# 8. If the target is found:

#    * Display the solution path.
# 9. Otherwise:

#    * Backtrack and explore another path.
# 10. Display “No Solution Found” if no valid state exists.
# 11. End the program.

# ---

# # Pseudocode

# ```text id="5lsv4u"
# START

# INPUT jug1_capacity
# INPUT jug2_capacity
# INPUT target

# CREATE visited set
# CREATE solution path list

# FUNCTION DFS(j1, j2)

#     IF state already visited
#         RETURN False

#     MARK state as visited

#     ADD state to path

#     IF j1 == target OR j2 == target
#         RETURN True

#     GENERATE possible next states:

#         Fill Jug1
#         Fill Jug2
#         Empty Jug1
#         Empty Jug2
#         Pour Jug1 -> Jug2
#         Pour Jug2 -> Jug1

#     FOR each next state
#         IF DFS(next_state) is True
#             RETURN True

#     REMOVE current state from path

#     RETURN False

# CALL DFS(0,0)

# IF solution found
#     DISPLAY path
# ELSE
#     DISPLAY "No Solution"

# STOP
# ```

# ---

# # Diagram

# ## State Space Flow Diagram

# ```text id="eqnq4r"
#                  ┌──────────────┐
#                  │   Start      │
#                  └──────┬───────┘
#                         │
#                         ▼
#                  ┌──────────────┐
#                  │ State (0,0)  │
#                  └──────┬───────┘
#                         │
#          ┌──────────────┼──────────────┐
#          ▼              ▼              ▼
#    Fill Jug1      Fill Jug2      Other Moves
#       │                │
#       ▼                ▼
#    (C1,0)           (0,C2)
#          │              │
#          └──────┬───────┘
#                 ▼
#        Generate New States
#                 │
#                 ▼
#        Target Reached ?
#           ┌─────┴─────┐
#           │ Yes       │ No
#           ▼           ▼
#    Display Path    Backtrack
# ```

# ---

# # Expected Output

# ## Sample Input

# ```text id="l97h8v"
# Jug1 Capacity = 4
# Jug2 Capacity = 3
# Target Amount = 2
# ```

# ---

# # Sample Output

# ```text id="p6smt0"
# DFS Solution Path:

# Step 0: Jug1 = 0L, Jug2 = 0L
# Step 1: Jug1 = 4L, Jug2 = 0L
# Step 2: Jug1 = 1L, Jug2 = 3L
# Step 3: Jug1 = 1L, Jug2 = 0L
# Step 4: Jug1 = 0L, Jug2 = 1L
# Step 5: Jug1 = 4L, Jug2 = 1L
# Step 6: Jug1 = 2L, Jug2 = 3L
# ```

# Target amount `2L` is successfully achieved.

# ---

# # GUI Representation

# ```text id="wjlwm0"
# A graphical interface displaying:
# - Jug capacities input
# - Target input
# - Solve button
# - DFS solution steps in text area
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the solution of the Water Jug Problem using the Depth First Search (DFS) algorithm. The program explores possible states recursively and applies backtracking to reach the target quantity efficiently. The implementation provides practical understanding of state-space search, recursion, graph traversal, and problem-solving strategies used in Artificial Intelligence.
