import tkinter as tk
import random
import time
import copy

GOAL = [[1,2,3],
        [4,5,6],
        [7,8,0]]

MOVES = [(-1,0),(1,0),(0,-1),(0,1)]

class Puzzle:
    def __init__(self, state=None):
        if state:
            self.state = state
        else:
            self.state = self.random_state()

    def random_state(self):
        nums = list(range(9))
        random.shuffle(nums)
        return [nums[i:i+3] for i in range(0,9,3)]

    def find_zero(self):
        for i in range(3):
            for j in range(3):
                if self.state[i][j] == 0:
                    return i, j

    def heuristic(self):
        # Manhattan distance
        dist = 0
        for i in range(3):
            for j in range(3):
                val = self.state[i][j]
                if val != 0:
                    x = (val-1)//3
                    y = (val-1)%3
                    dist += abs(x-i) + abs(y-j)
        return dist

    def neighbors(self):
        x, y = self.find_zero()
        neigh = []
        for dx, dy in MOVES:
            nx, ny = x+dx, y+dy
            if 0 <= nx < 3 and 0 <= ny < 3:
                new_state = copy.deepcopy(self.state)
                new_state[x][y], new_state[nx][ny] = new_state[nx][ny], new_state[x][y]
                neigh.append(Puzzle(new_state))
        return neigh


def hill_climbing(start):
    current = start
    path = [current]

    while True:
        neighbors = current.neighbors()
        next_state = min(neighbors, key=lambda x: x.heuristic())

        if next_state.heuristic() >= current.heuristic():
            return None  # stuck

        current = next_state
        path.append(current)

        if current.heuristic() == 0:
            return path


def random_restart():
    while True:
        p = Puzzle()
        result = hill_climbing(p)
        if result:
            return result


# ---------------- GUI ----------------

class PuzzleGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("8 Puzzle - Hill Climbing")

        self.buttons = [[None]*3 for _ in range(3)]
        self.puzzle = Puzzle()

        frame = tk.Frame(root)
        frame.pack()

        for i in range(3):
            for j in range(3):
                btn = tk.Button(frame, text="", width=5, height=2,
                                font=("Arial", 24))
                btn.grid(row=i, column=j)
                self.buttons[i][j] = btn

        tk.Button(root, text="Shuffle", command=self.shuffle).pack()
        tk.Button(root, text="Solve", command=self.solve).pack()

        self.update_gui()

    def update_gui(self):
        for i in range(3):
            for j in range(3):
                val = self.puzzle.state[i][j]
                self.buttons[i][j].config(text=str(val) if val != 0 else "")

        self.root.update()

    def shuffle(self):
        self.puzzle = Puzzle()
        self.update_gui()

    def solve(self):
        path = random_restart()

        for step in path:
            self.puzzle = step
            self.update_gui()
            time.sleep(0.5)


if __name__ == "__main__":
    root = tk.Tk()
    app = PuzzleGUI(root)
    root.mainloop()


# # Experiment: Solving the 8-Puzzle Problem using Hill Climbing Algorithm

# ## Aim

# To implement the 8-Puzzle problem using the Hill Climbing search algorithm with Random Restart strategy in Python and visualize the solution using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to solve the 8-Puzzle problem using the Hill Climbing algorithm. The program rearranges numbered tiles on a 3×3 board to achieve the goal state by minimizing the heuristic cost using Manhattan Distance. Random Restart Hill Climbing is used to overcome local optima and improve solution success.

# ---

# # Theory

# ## Introduction to the 8-Puzzle Problem

# The 8-Puzzle problem is a classical Artificial Intelligence search problem.

# The puzzle consists of:

# * Eight numbered tiles
# * One empty space
# * A 3×3 board

# The objective is to move tiles into the correct arrangement by sliding them into the empty position.

# ---

# # Goal State

# The target configuration is:

# ```text id="hf8zh1"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 5 | 6 |
# -------------
# | 7 | 8 |   |
# -------------
# ```

# where `0` represents the blank space.

# ---

# # Hill Climbing Algorithm

# Hill Climbing is a heuristic-based local search algorithm.

# The algorithm:

# 1. Starts from an initial state.
# 2. Evaluates neighboring states.
# 3. Selects the neighbor with the lowest heuristic value.
# 4. Repeats the process until:

#    * the goal state is reached, or
#    * no better neighboring state exists.

# This approach is called **Greedy Local Search** because it always chooses the best immediate move.

# ---

# # Heuristic Function

# The program uses the **Manhattan Distance Heuristic**.

# The Manhattan Distance calculates the total distance of each tile from its goal position.

# h(n)=\sum |x_i-x_g| + |y_i-y_g|

# where:

# * (x_i, y_i) = current tile position
# * (x_g, y_g) = goal tile position

# A lower heuristic value indicates a state closer to the solution.

# ---

# # Random Restart Hill Climbing

# Standard Hill Climbing may become stuck in:

# * Local maxima
# * Plateaus
# * Dead ends

# To overcome this problem, the program uses **Random Restart Hill Climbing**.

# If the algorithm gets stuck:

# * A new random puzzle state is generated.
# * Hill Climbing starts again.
# * The process repeats until a solution is found.

# ---

# # Working of the Algorithm

# The algorithm performs the following operations:

# 1. Generate a random puzzle configuration.
# 2. Find the blank tile position.
# 3. Generate neighboring states by moving the blank tile:

#    * Up
#    * Down
#    * Left
#    * Right
# 4. Calculate heuristic values for all neighbors.
# 5. Select the best neighbor.
# 6. Continue until:

#    * heuristic becomes `0`, or
#    * no improvement exists.
# 7. If stuck:

#    * restart with a new random state.

# ---

# # Time Complexity

# The exact complexity depends on the number of explored states.

# ### Neighbor Generation

# Each state has at most 4 neighbors:

# [
# O(1)
# ]

# ### Heuristic Calculation

# For 8 tiles:

# [
# O(8) \approx O(1)
# ]

# ### Overall Complexity

# Worst-case complexity may become exponential due to repeated restarts:

# [
# O(b^d)
# ]

# where:

# * (b) = branching factor
# * (d) = search depth

# ---

# # Relevance in Artificial Intelligence

# The 8-Puzzle problem demonstrates important AI concepts such as:

# * Heuristic search
# * Local search optimization
# * State-space representation
# * Greedy algorithms
# * Problem-solving agents

# Applications include:

# * Robotics
# * Automated planning
# * Pathfinding systems
# * Optimization problems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Generate a random puzzle state.
# 3. Compute heuristic value using Manhattan Distance.
# 4. Generate neighboring states.
# 5. Select the neighbor with minimum heuristic value.
# 6. Compare heuristic values:

#    * If improved:

#      * move to next state.
#    * Otherwise:

#      * stop current search.
# 7. If goal state is reached:

#    * display solution.
# 8. If stuck:

#    * perform random restart.
# 9. Continue until solution is found.
# 10. Display the puzzle movement graphically.
# 11. End the program.

# ---

# # Pseudocode

# ```text id="svt3zw"
# START

# DEFINE goal state

# GENERATE random puzzle state

# FUNCTION heuristic(state)

#     CALCULATE Manhattan distance

#     RETURN distance

# FUNCTION neighbors(state)

#     FIND blank tile

#     GENERATE all valid moves

#     RETURN neighboring states

# FUNCTION hill_climbing(start)

#     current = start

#     WHILE True

#         GENERATE neighbors

#         SELECT neighbor with minimum heuristic

#         IF no improvement
#             RETURN failure

#         MOVE to better neighbor

#         IF heuristic == 0
#             RETURN solution path

# FUNCTION random_restart()

#     WHILE solution not found

#         GENERATE random puzzle

#         APPLY hill climbing

# DISPLAY graphical solution

# STOP
# ```

# ---

# # Diagram

# ## Hill Climbing Search Flow

# ```text id="l2j1x4"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#            ┌────────────────────────┐
#            │ Generate Random State  │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Calculate Heuristic    │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Generate Neighbors     │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Select Best Neighbor   │
#            └───────┬─────────┬──────┘
#                    │Better   │Not Better
#                    ▼         ▼
#            Move to Next    Random Restart
#                State
#                    │
#                    ▼
#            ┌────────────────────────┐
#            │ Goal State Reached ?   │
#            └───────┬─────────┬──────┘
#                    │Yes      │No
#                    ▼         ▼
#               Display       Repeat
#               Solution
# ```

# ---

# # Expected Output

# ## Initial Random Puzzle

# ```text id="xupxvt"
# -------------
# | 2 | 8 | 3 |
# -------------
# | 1 | 6 | 4 |
# -------------
# | 7 |   | 5 |
# -------------
# ```

# ---

# # Intermediate Puzzle States

# ```text id="8itjoc"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 6 |   |
# -------------
# | 7 | 5 | 8 |
# -------------
# ```

# ---

# # Goal State Output

# ```text id="6s76ek"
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

# ```text id="8frv22"
# Graphical interface displaying:
# - 3×3 puzzle board
# - Shuffle button
# - Solve button
# - Animated tile movements toward solution
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the 8-Puzzle problem using the Hill Climbing algorithm with Random Restart strategy. The program efficiently uses heuristic evaluation through Manhattan Distance to search for improved states. Random Restart helps overcome local optima and increases the probability of reaching the goal state. The experiment provides practical understanding of heuristic search, local optimization, and intelligent problem-solving techniques used in Artificial Intelligence.
