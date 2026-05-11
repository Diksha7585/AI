import tkinter as tk
from tkinter import messagebox, simpledialog
import heapq

# ---------------- GOAL ----------------
GOAL = [[1,2,3],[4,5,6],[7,8,0]]

# ---------------- HEURISTIC ----------------
def heuristic(state):
    return sum(
        1 for i in range(3) for j in range(3)
        if state[i][j] != 0 and state[i][j] != GOAL[i][j]
    )

# ---------------- SOLVABILITY ----------------
def is_solvable(state):
    arr = [num for row in state for num in row if num != 0]
    inv = 0
    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[i] > arr[j]:
                inv += 1
    return inv % 2 == 0

# ---------------- HELPERS ----------------
def find_blank(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j

def get_neighbors(state):
    x, y = find_blank(state)
    moves = [(-1,0),(1,0),(0,-1),(0,1)]
    neighbors = []

    for dx, dy in moves:
        nx, ny = x+dx, y+dy
        if 0 <= nx < 3 and 0 <= ny < 3:
            new = [row[:] for row in state]
            new[x][y], new[nx][ny] = new[nx][ny], new[x][y]
            neighbors.append(new)
    return neighbors

# ---------------- BEST FIRST SEARCH ----------------
def best_first_search(start):
    pq = []
    visited = set()
    counter = 0

    heapq.heappush(pq, (heuristic(start), counter, start, []))

    while pq:
        _, _, current, path = heapq.heappop(pq)

        if current == GOAL:
            return path + [current]

        visited.add(str(current))

        for neighbor in get_neighbors(current):
            if str(neighbor) not in visited:
                counter += 1
                heapq.heappush(
                    pq,
                    (heuristic(neighbor), counter, neighbor, path + [current])
                )
    return None

# ---------------- GUI ----------------
root = tk.Tk()
root.title("8 Puzzle - Best First Search")

cells = [[tk.Label(root, width=4, height=2, font=('Arial', 24),
                   relief="solid", bg="white")
          for _ in range(3)] for _ in range(3)]

for i in range(3):
    for j in range(3):
        cells[i][j].grid(row=i, column=j)

step_label = tk.Label(root, text="Steps: 0", font=("Arial", 14))
step_label.grid(row=3, columnspan=3)

current_path = []
step_index = 0

# ---------------- UPDATE GRID ----------------
def update_grid(state, prev=None):
    for i in range(3):
        for j in range(3):
            val = state[i][j]
            cells[i][j]['text'] = "" if val == 0 else str(val)
            cells[i][j]['bg'] = "white"

    if prev:
        for i in range(3):
            for j in range(3):
                if prev[i][j] != state[i][j] and state[i][j] != 0:
                    cells[i][j]['bg'] = "yellow"

# ---------------- ANIMATION ----------------
def animate():
    global step_index

    if step_index >= len(current_path):
        return

    prev = current_path[step_index-1] if step_index > 0 else None
    update_grid(current_path[step_index], prev)

    step_label.config(text=f"Steps: {step_index}")

    step_index += 1
    root.after(600, animate)

# ---------------- RUN ----------------
def run():
    global current_path, step_index

    try:
        start = []
        nums = []

        for i in range(3):
            row = []
            for j in range(3):
                val = cells[i][j]['text']
                if val == "":
                    val = "0"
                num = int(val)
                row.append(num)
                nums.append(num)
            start.append(row)

        if sorted(nums) != list(range(9)):
            messagebox.showerror("Error", "Use numbers 0–8 exactly once")
            return

        if not is_solvable(start):
            messagebox.showerror("Result", "This puzzle is NOT solvable")
            return

        path = best_first_search(start)

        if not path:
            messagebox.showerror("Result", "No Solution Found")
            return

        current_path = path
        step_index = 0
        animate()

    except Exception as e:
        messagebox.showerror("Error", str(e))

# ---------------- EDIT TILE ----------------
def edit_tile(i, j):
    val = simpledialog.askinteger("Input", "Enter number (0–8):")
    if val is not None:
        cells[i][j]['text'] = "" if val == 0 else str(val)

for i in range(3):
    for j in range(3):
        cells[i][j].bind("<Button-1>", lambda e, i=i, j=j: edit_tile(i,j))

# ---------------- BUTTONS ----------------
tk.Button(root, text="Solve", command=run).grid(row=4, columnspan=3)

def load_sample():
    sample = [[1,2,3],[4,0,6],[7,5,8]]
    update_grid(sample)

tk.Button(root, text="Sample", command=load_sample).grid(row=5, columnspan=3)

load_sample()

root.mainloop()

# # Experiment: Solving the 8-Puzzle Problem using Best First Search Algorithm

# ## Aim

# To implement the Best First Search algorithm for solving the 8-Puzzle problem in Python and visualize the solution process using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to solve the 8-Puzzle problem using the Best First Search algorithm. The program rearranges numbered tiles on a 3×3 board to reach the goal state by selecting the most promising state based on a heuristic function.

# ---

# # Theory

# ## Introduction to the 8-Puzzle Problem

# The 8-Puzzle problem is a classical Artificial Intelligence search problem consisting of:

# * Eight numbered tiles
# * One blank space
# * A 3×3 grid

# The goal is to rearrange the tiles from an initial configuration into the target configuration by sliding tiles into the blank space.

# ---

# # Goal State

# ```text id="1wzzn9"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 5 | 6 |
# -------------
# | 7 | 8 |   |
# -------------
# ```

# where `0` represents the blank tile.

# ---

# # Best First Search Algorithm

# Best First Search is an informed search algorithm that selects the most promising node based on a heuristic value.

# The algorithm:

# 1. Expands the state with the lowest heuristic cost.
# 2. Uses a priority queue to store states.
# 3. Continues searching until the goal state is reached.

# The search strategy is greedy because it always chooses the state estimated to be closest to the goal.

# ---

# # Heuristic Function

# The program uses the **Misplaced Tiles Heuristic**.

# The heuristic value is calculated as:

# h(n)=\text{Number of misplaced tiles}

# where:

# * Tiles not in their correct positions are counted.
# * The blank tile is ignored.

# Example:

# ```text id="pjlwm0"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 |   | 6 |
# -------------
# | 7 | 5 | 8 |
# -------------
# ```

# Misplaced tiles:

# * `5`
# * `8`

# Therefore:

# [
# h(n) = 2
# ]

# ---

# # Solvability Condition

# The program first checks whether the puzzle is solvable using inversion count.

# A puzzle is solvable if:

# \text{Number of inversions is even}

# An inversion occurs when a larger number appears before a smaller number.

# ---

# # Working of the Algorithm

# The algorithm performs the following steps:

# 1. Accept the initial puzzle configuration.
# 2. Check puzzle solvability.
# 3. Compute heuristic values.
# 4. Store states in a priority queue.
# 5. Select the state with minimum heuristic value.
# 6. Generate neighboring states.
# 7. Continue exploring until:

#    * Goal state is reached, or
#    * No solution exists.

# ---

# # Time Complexity

# Let:

# * (b) = branching factor
# * (d) = depth of solution

# Worst-case complexity:

# [
# O(b^d)
# ]

# The priority queue operations require:

# [
# O(\log n)
# ]

# Space complexity:

# [
# O(b^d)
# ]

# due to storage of visited states and search frontier.

# ---

# # Relevance in Artificial Intelligence

# The 8-Puzzle problem demonstrates key AI concepts such as:

# * Heuristic search
# * State-space representation
# * Greedy search strategy
# * Problem-solving agents
# * Search optimization

# Applications include:

# * Robotics
# * Automated planning
# * Navigation systems
# * Pathfinding algorithms

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept the initial puzzle configuration.
# 3. Verify that numbers `0–8` are used exactly once.
# 4. Check puzzle solvability.
# 5. Insert the initial state into the priority queue.
# 6. Repeat until the queue becomes empty:

#    * Remove the state with minimum heuristic value.
#    * Check if goal state is reached.
#    * Generate neighboring states.
#    * Insert valid neighbors into the priority queue.
# 7. Store visited states to avoid repetition.
# 8. Display the solution path graphically.
# 9. End the program.

# ---

# # Pseudocode

# ```text id="1bsvlp"
# START

# DEFINE goal state

# INPUT initial puzzle configuration

# FUNCTION heuristic(state)

#     COUNT misplaced tiles

#     RETURN count

# FUNCTION is_solvable(state)

#     CALCULATE inversion count

#     IF inversions are even
#         RETURN True
#     ELSE
#         RETURN False

# FUNCTION best_first_search(start)

#     CREATE priority queue

#     INSERT initial state

#     WHILE queue not empty

#         REMOVE state with minimum heuristic

#         IF current state is goal
#             RETURN solution path

#         MARK state as visited

#         GENERATE neighboring states

#         INSERT unvisited neighbors into queue

#     RETURN failure

# DISPLAY animated solution

# STOP
# ```

# ---

# # Diagram

# ## Best First Search Flow Diagram

# ```text id="tq9wci"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#           ┌────────────────────────┐
#           │ Input Initial Puzzle   │
#           └──────────┬─────────────┘
#                      │
#                      ▼
#           ┌────────────────────────┐
#           │ Check Solvability      │
#           └───────┬─────────┬──────┘
#                   │Yes      │No
#                   ▼         ▼
#       ┌─────────────────┐  Display
#       │ Insert into PQ  │  No Solution
#       └────────┬────────┘
#                │
#                ▼
#       ┌─────────────────┐
#       │ Remove Best Node│
#       └────────┬────────┘
#                │
#                ▼
#       ┌─────────────────┐
#       │ Goal Reached ?  │
#       └──────┬────┬─────┘
#              │Yes │No
#              ▼    ▼
#       Display   Generate
#       Solution  Neighbors
#                     │
#                     ▼
#              Insert into PQ
# ```

# ---

# # Expected Output

# ## Initial Puzzle State

# ```text id="h2f7yt"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 |   | 6 |
# -------------
# | 7 | 5 | 8 |
# -------------
# ```

# ---

# # Intermediate State

# ```text id="36lnwv"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 5 | 6 |
# -------------
# | 7 |   | 8 |
# -------------
# ```

# ---

# # Goal State

# ```text id="5tztgr"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 5 | 6 |
# -------------
# | 7 | 8 |   |
# -------------
# ```

# ---

# # GUI Representation

# ```text id="u9m3ew"
# Graphical interface displaying:
# - Editable puzzle board
# - Solve button
# - Sample button
# - Animated movement of puzzle states
# - Step counter
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Best First Search algorithm for solving the 8-Puzzle problem. The algorithm efficiently selects promising states using the misplaced tiles heuristic and explores the search space intelligently. The graphical animation improves understanding of heuristic search and state transitions. The experiment provides practical exposure to informed search techniques, heuristic evaluation, and problem-solving strategies used in Artificial Intelligence.
