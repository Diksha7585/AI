import tkinter as tk
from tkinter import messagebox

# ---------------- WORDS ---------------- #

WORDS = ["CAT", "DOG", "SUN", "CAR", "BUS"]

# 5x5 Crossword Grid
# '+' = blocked cell
# '-' = empty cell

grid_data = [
    ['+','-','-','-','+'],
    ['+','-','+','-','+'],
    ['-','-','-','-','-'],
    ['+','-','+','-','+'],
    ['+','-','-','-','+']
]

SIZE = 5
cells = []

# ---------------- CHECK VALID ---------------- #

def can_place_h(word,row,col,board):
    if col + len(word) > SIZE:
        return False

    for i in range(len(word)):
        if board[row][col+i] not in ('-',word[i]):
            return False

    return True

def can_place_v(word,row,col,board):
    if row + len(word) > SIZE:
        return False

    for i in range(len(word)):
        if board[row+i][col] not in ('-',word[i]):
            return False

    return True

# ---------------- PLACE WORD ---------------- #

def place_h(word,row,col,board):
    placed=[]

    for i in range(len(word)):
        if board[row][col+i]=='-':
            board[row][col+i]=word[i]
            placed.append((row,col+i))

    return placed

def place_v(word,row,col,board):
    placed=[]

    for i in range(len(word)):
        if board[row+i][col]=='-':
            board[row+i][col]=word[i]
            placed.append((row+i,col))

    return placed

# ---------------- REMOVE WORD ---------------- #

def remove_word(placed,board):
    for r,c in placed:
        board[r][c]='-'

# ---------------- CSP BACKTRACKING ---------------- #

def solve(board,words,index=0):

    if index==len(words):
        return True

    word=words[index]

    for r in range(SIZE):
        for c in range(SIZE):

            # Horizontal
            if can_place_h(word,r,c,board):
                placed=place_h(word,r,c,board)

                if solve(board,words,index+1):
                    return True

                remove_word(placed,board)

            # Vertical
            if can_place_v(word,r,c,board):
                placed=place_v(word,r,c,board)

                if solve(board,words,index+1):
                    return True

                remove_word(placed,board)

    return False

# ---------------- UPDATE GUI ---------------- #

def update_grid(board):

    for i in range(SIZE):
        for j in range(SIZE):

            val=board[i][j]

            if val=='+':
                cells[i][j].config(text="",bg="black")
            elif val=='-':
                cells[i][j].config(text="",bg="white")
            else:
                cells[i][j].config(text=val,bg="lightyellow")

# ---------------- SOLVE BUTTON ---------------- #

def run_solver():

    board=[row[:] for row in grid_data]

    if solve(board,WORDS):
        update_grid(board)
        messagebox.showinfo("Result","Crossword Solved")
    else:
        messagebox.showerror("Result","No Solution Found")

# ---------------- GUI ---------------- #

root=tk.Tk()
root.title("Crossword Puzzle - CSP")

title=tk.Label(
    root,
    text="Constraint Satisfaction : Crossword Puzzle",
    font=("Arial",16,"bold")
)

title.grid(row=0,column=0,columnspan=SIZE,pady=10)

# Create Grid
for i in range(SIZE):

    row=[]

    for j in range(SIZE):

        lbl=tk.Label(
            root,
            width=4,
            height=2,
            font=("Arial",20,"bold"),
            relief="solid",
            bg="white"
        )

        lbl.grid(row=i+1,column=j,padx=2,pady=2)

        row.append(lbl)

    cells.append(row)

# Solve Button
tk.Button(
    root,
    text="Solve Crossword",
    font=("Arial",12,"bold"),
    bg="green",
    fg="white",
    command=run_solver
).grid(row=SIZE+2,column=0,columnspan=SIZE,pady=10)

# Initial Grid
update_grid(grid_data)

root.mainloop()

# # Experiment: Crossword Puzzle using Constraint Satisfaction Algorithm (CSP)

# ## Aim

# To implement a Constraint Satisfaction Problem (CSP) approach for solving a Crossword Puzzle using Python and visualize the solution using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to solve a crossword puzzle using Constraint Satisfaction techniques. The program places a given set of words into a crossword grid while satisfying placement constraints such as valid intersections, grid boundaries, and blocked cells.

# ---

# # Theory

# ## Introduction to Crossword Puzzle Problem

# A Crossword Puzzle is a word placement problem in which words must be arranged inside a grid according to predefined rules.

# The puzzle contains:

# * Empty cells
# * Blocked cells
# * Word constraints

# The objective is to place all words correctly without violating constraints.

# ---

# # Constraint Satisfaction Problem (CSP)

# A Constraint Satisfaction Problem consists of:

# * Variables
# * Domains
# * Constraints

# ---

# # Components of the Crossword CSP

# ## Variables

# The variables are the words to be placed:

# ```text id="g7w2pn"
# CAT
# DOG
# SUN
# CAR
# BUS
# ```

# ---

# ## Domain

# The domain consists of:

# * Horizontal positions
# * Vertical positions
# * Grid coordinates

# ---

# ## Constraints

# ### Boundary Constraint

# Words must fit within grid boundaries.

# ---

# ### Cell Matching Constraint

# Intersecting letters must match correctly.

# Example:

# ```text id="r5x8ab"
# If two words cross,
# their common character must be identical.
# ```

# ---

# ### Blocked Cell Constraint

# Words cannot be placed on blocked cells (`+`).

# ---

# ### Unique Placement Constraint

# Words must be placed without conflicting with already placed words.

# ---

# # Grid Representation

# The crossword grid uses:

# ```text id="n4v9tm"
# + → Blocked cell
# - → Empty cell
# ```

# Example Grid:

# ```text id="j2q7fc"
# + - - - +
# + - + - +
# - - - - -
# + - + - +
# + - - - +
# ```

# ---

# # Backtracking Search

# The program uses **Backtracking Search**, a CSP solving technique.

# The algorithm:

# 1. Places a word
# 2. Checks constraints
# 3. Continues recursively
# 4. Backtracks if constraints fail

# This ensures systematic exploration of valid solutions.

# ---

# # Working of the Algorithm

# The algorithm performs the following operations:

# 1. Select a word.
# 2. Try horizontal placement.
# 3. Check validity constraints.
# 4. Place the word if valid.
# 5. Recursively solve remaining words.
# 6. If no solution exists:

#    * remove placed word
#    * backtrack
# 7. Repeat until all words are placed.

# ---

# # Horizontal Placement Check

# The program verifies:

# * word length
# * boundary conditions
# * character compatibility

# ---

# # Vertical Placement Check

# The program verifies:

# * vertical fit
# * overlapping character validity
# * blocked cell restrictions

# ---

# # Time Complexity

# Worst-case complexity:

# [
# O(b^d)
# ]

# where:

# * (b) = branching factor
# * (d) = depth of recursion

# Since backtracking explores multiple placements, complexity grows exponentially in the worst case.

# Space complexity:

# [
# O(d)
# ]

# due to recursive call stack storage.

# ---

# # Advantages of CSP Approach

# * Efficient logical constraint handling
# * Systematic search strategy
# * Automatic backtracking
# * Suitable for combinational problems

# ---

# # Relevance in Artificial Intelligence

# Crossword Puzzle solving demonstrates:

# * Constraint propagation
# * Recursive search
# * Backtracking techniques
# * Logical reasoning
# * Search optimization

# Applications include:

# * Puzzle solving systems
# * Scheduling
# * Resource allocation
# * Automated planning
# * Game AI

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define crossword grid.
# 3. Define list of words.
# 4. Select the first word.
# 5. Try horizontal placement.
# 6. Check placement validity.
# 7. Place word if valid.
# 8. Recursively place remaining words.
# 9. If placement fails:

#    * remove word
#    * backtrack
# 10. Repeat until all words are placed.
# 11. Display solved crossword.
# 12. End program.

# ---

# # Pseudocode

# ```text id="k9m3xa"
# START

# DEFINE crossword grid
# DEFINE word list

# FUNCTION solve(board, words, index)

#     IF all words placed
#         RETURN True

#     SELECT current word

#     FOR every cell in grid

#         IF horizontal placement valid

#             PLACE word

#             IF recursive solve succeeds
#                 RETURN True

#             REMOVE word

#         IF vertical placement valid

#             PLACE word

#             IF recursive solve succeeds
#                 RETURN True

#             REMOVE word

#     RETURN False

# DISPLAY solved crossword

# STOP
# ```

# ---

# # Diagram

# ## CSP Flow for Crossword Puzzle

# ```text id="w7n2lp"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#            ┌────────────────────────┐
#            │ Select Word            │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Try Placement          │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Constraints Satisfied? │
#            └──────┬─────────┬───────┘
#                   │Yes      │No
#                   ▼         ▼
#          Place Word      Try Another
#               │            Position
#               ▼
#        Recursive Solve
#               │
#               ▼
#          Backtrack if
#          Failure Occurs
# ```

# ---

# # Expected Output

# ## Initial Crossword Grid

# ```text id="v5t8da"
# + - - - +
# + - + - +
# - - - - -
# + - + - +
# + - - - +
# ```

# ---

# # Solved Crossword Example

# ```text id="f4r2mq"
# + C A T +
# + A + U +
# D O G S U
# + R + N +
# + B U S +
# ```

# (Note: Actual arrangement may vary depending on search order.)

# ---

# # GUI Representation

# ```text id="s8w6zn"
# Graphical interface displaying:
# - Crossword grid
# - Black blocked cells
# - Filled word placements
# - Solve Crossword button
# - Highlighted solution cells
# ```

# ---

# # Final Output

# ```text id="y3k9cp"
# Crossword Solved Successfully
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of a Constraint Satisfaction Algorithm for solving the Crossword Puzzle problem. The program efficiently places words into the crossword grid using recursive backtracking and constraint checking. The CSP approach ensures that all placements satisfy logical and positional constraints. This experiment highlights the importance of constraint-based reasoning and search optimization techniques in Artificial Intelligence applications.
