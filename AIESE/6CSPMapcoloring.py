import tkinter as tk
from tkinter import messagebox

# ---------------- MAP DATA ---------------- #

# Neighboring states
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'C', 'D'],
    'C': ['A', 'B', 'D'],
    'D': ['B', 'C']
}

# Available colors
colors = ['Red', 'Green', 'Blue']

# Store final colors
solution = {}

# ---------------- CHECK VALID COLOR ---------------- #

def is_valid(state, color):

    for neighbor in graph[state]:

        if neighbor in solution and solution[neighbor] == color:
            return False

    return True

# ---------------- BACKTRACKING CSP ---------------- #

def solve(states, index=0):

    if index == len(states):
        return True

    state = states[index]

    for color in colors:

        if is_valid(state, color):

            solution[state] = color

            if solve(states, index + 1):
                return True

            # Backtrack
            del solution[state]

    return False

# ---------------- SOLVE BUTTON ---------------- #

def run():

    states = list(graph.keys())

    if solve(states):

        for state in states:

            labels[state].config(
                text=f"{state}\n{solution[state]}",
                bg=solution[state].lower(),
                fg="white"
            )

        messagebox.showinfo(
            "Result",
            "Map Coloring Solved"
        )

    else:
        messagebox.showerror(
            "Result",
            "No Solution Found"
        )

# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Map Coloring Problem - CSP")

title = tk.Label(
    root,
    text="Map Coloring using CSP",
    font=("Arial",16,"bold")
)

title.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

labels = {}

# Simple map layout
positions = {
    'A': (0,1),
    'B': (1,0),
    'C': (1,2),
    'D': (2,1)
}

for state,(r,c) in positions.items():

    lbl = tk.Label(
        frame,
        text=state,
        width=10,
        height=4,
        relief="solid",
        bg="lightgray",
        font=("Arial",14,"bold")
    )

    lbl.grid(row=r,column=c,padx=10,pady=10)

    labels[state] = lbl

# Solve Button
tk.Button(
    root,
    text="Solve Map Coloring",
    font=("Arial",12,"bold"),
    bg="green",
    fg="white",
    command=run
).pack(pady=10)

root.mainloop()

# # Experiment: Map Coloring Problem using Constraint Satisfaction Algorithm (CSP)

# ## Aim

# To implement the Map Coloring Problem using the Constraint Satisfaction Algorithm (CSP) with Backtracking in Python and visualize the solution using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to assign colors to different regions of a map such that no two adjacent regions have the same color. The program uses Constraint Satisfaction and Backtracking techniques to determine a valid coloring arrangement.

# ---

# # Theory

# ## Introduction to Map Coloring Problem

# The Map Coloring Problem is a classical Constraint Satisfaction Problem (CSP) in Artificial Intelligence.

# The problem involves:

# * A set of regions (states)
# * A set of colors
# * Constraints between neighboring regions

# The objective is to color all regions so that:

# * Adjacent regions never share the same color.

# ---

# # Constraint Satisfaction Problem (CSP)

# A CSP consists of:

# * Variables
# * Domains
# * Constraints

# ---

# # CSP Components in Map Coloring

# ## Variables

# The variables are the map regions:

# ```text
# A, B, C, D
# ```

# ---

# ## Domain

# The domain is the set of available colors:

# ```text
# Red, Green, Blue
# ```

# ---

# ## Constraints

# The primary constraint is:

# ```text
# No two neighboring states can have the same color.
# ```

# Example:

# ```text
# If A is Red,
# then B and C cannot be Red.
# ```

# ---

# # Graph Representation of the Map

# The map is represented as a graph:

# ```text
# A → B, C
# B → A, C, D
# C → A, B, D
# D → B, C
# ```

# Each node represents a state and edges represent neighboring relationships.

# ---

# # Backtracking Algorithm

# The program uses the Backtracking Search Algorithm.

# The algorithm works as follows:

# 1. Select a state.
# 2. Assign a valid color.
# 3. Check constraints.
# 4. Move to the next state.
# 5. If conflict occurs:

#    * remove assigned color
#    * backtrack
# 6. Continue until all states are colored.

# ---

# # Working Principle

# The algorithm recursively explores all possible color assignments while maintaining constraints.

# For every state:

# * Try each available color.
# * Verify neighboring states.
# * Assign color if valid.
# * Continue recursively.

# If no valid color exists:

# * undo assignment
# * try another possibility

# ---

# # Constraint Checking

# The function `is_valid()` verifies:

# * Whether neighboring states already contain the same color.
# * If conflict exists, assignment is rejected.

# ---

# # Time Complexity

# Worst-case complexity:

# [
# O(m^n)
# ]

# where:

# * (m) = number of colors
# * (n) = number of states

# For this experiment:

# [
# O(3^4)
# ]

# since:

# * 3 colors
# * 4 states

# Space complexity:

# [
# O(n)
# ]

# due to recursive stack and assignment storage.

# ---

# # Advantages of CSP in Map Coloring

# * Efficient constraint handling
# * Systematic search process
# * Reduces invalid assignments
# * Demonstrates recursive problem solving

# ---

# # Applications of Map Coloring

# * Register allocation in compilers
# * Scheduling problems
# * Frequency assignment
# * Timetable generation
# * Resource allocation
# * Geographic information systems

# ---

# # Relevance in Artificial Intelligence

# Map Coloring is an important AI problem because it demonstrates:

# * Constraint propagation
# * Search optimization
# * Recursive reasoning
# * Problem decomposition
# * Intelligent decision making

# It forms the foundation for many real-world optimization problems.

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define map graph.
# 3. Define available colors.
# 4. Select first state.
# 5. Assign a color.
# 6. Check neighboring constraints.
# 7. If valid:

#    * proceed to next state
# 8. Else:

#    * try another color
# 9. If no color works:

#    * backtrack
# 10. Repeat until all states are colored.
# 11. Display colored map.
# 12. End program.

# ---

# # Pseudocode

# ```text
# START

# DEFINE graph
# DEFINE colors

# FUNCTION solve(states, index)

#     IF all states colored
#         RETURN True

#     SELECT current state

#     FOR each color

#         IF color assignment valid

#             ASSIGN color

#             IF recursive solve succeeds
#                 RETURN True

#             REMOVE assignment

#     RETURN False

# DISPLAY solution

# STOP
# ```

# ---

# # Diagram

# ## Graph Representation of Map

# ```text
#           A
#         /   \
#        B --- C
#         \   /
#           D
# ```

# ---

# # Flowchart of CSP Backtracking

# ```text
#              ┌─────────────┐
#              │    Start    │
#              └──────┬──────┘
#                     │
#                     ▼
#          ┌───────────────────┐
#          │ Select a State    │
#          └─────────┬─────────┘
#                    │
#                    ▼
#          ┌───────────────────┐
#          │ Assign a Color    │
#          └─────────┬─────────┘
#                    │
#                    ▼
#          ┌───────────────────┐
#          │ Constraint Valid? │
#          └──────┬─────┬──────┘
#                 │Yes  │No
#                 ▼     ▼
#          Next State  Try Another
#                 │       Color
#                 ▼
#         All States Colored?
#                 │
#          ┌──────┴──────┐
#          │     Yes     │
#          ▼             ▼
#    Display Solution  Backtrack
# ```

# ---

# # Expected Output

# ## Console/GUI Output

# ```text
# Map Coloring Solved
# ```

# ---

# # Example Color Assignment

# ```text
# A → Red
# B → Green
# C → Blue
# D → Red
# ```

# ---

# # GUI Representation

# The graphical interface displays:

# * States as boxes
# * Assigned colors
# * Solve button
# * Colored regions after solving

# Example:

# ```text
# +---------+
# |    A    |
# |   Red   |
# +---------+

# +---------+
# |    B    |
# |  Green  |
# +---------+
# ```

# ---

# # Final Result

# ```text
# All neighboring states are assigned different colors successfully.
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Map Coloring Problem using the Constraint Satisfaction Algorithm with Backtracking. The algorithm efficiently assigns colors to map regions while satisfying adjacency constraints. This experiment highlights the importance of CSP techniques in Artificial Intelligence and demonstrates how logical reasoning and recursive search can solve complex optimization problems efficiently.
