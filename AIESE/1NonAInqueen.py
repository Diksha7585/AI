import tkinter as tk
from tkinter import messagebox

def solve_n_queens():
    try:
        N = int(entry.get())
        if N < 4:
            messagebox.showerror("Error", "N must be 4 or greater")
            return
    except:
        messagebox.showerror("Error", "Enter a valid number")
        return

    board = [[0]*N for _ in range(N)]
    solutions.clear()

    def is_safe(row, col):
        for i in range(col):
            if board[row][i] == 1:
                return False

        i, j = row, col
        while i >= 0 and j >= 0:
            if board[i][j] == 1:
                return False
            i -= 1
            j -= 1

        i, j = row, col
        while i < N and j >= 0:
            if board[i][j] == 1:
                return False
            i += 1
            j -= 1

        return True

    def backtrack(col):
        if col == N:
            solutions.append([row[:] for row in board])
            return True

        for i in range(N):
            if is_safe(i, col):
                board[i][col] = 1
                if backtrack(col + 1):
                    return True
                board[i][col] = 0
        return False

    backtrack(0)
    draw_board(solutions[0], N)

def draw_board(solution, N):
    canvas.delete("all")
    size = 400
    cell = size // N

    for i in range(N):
        for j in range(N):
            color = "white" if (i + j) % 2 == 0 else "gray"
            canvas.create_rectangle(
                j*cell, i*cell,
                (j+1)*cell, (i+1)*cell,
                fill=color
            )
            if solution[i][j] == 1:
                canvas.create_text(
                    j*cell + cell//2,
                    i*cell + cell//2,
                    text="👑",
                    font=("Arial", cell//2),
                    fill="red"
                )

root = tk.Tk()
root.title("N Queens")

tk.Label(root, text="Enter N:").pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Solve", command=solve_n_queens).pack(pady=5)

canvas = tk.Canvas(root, width=400, height=400)
canvas.pack()

solutions = []

root.mainloop()

# # Experiment: Solving the N-Queens Problem using Non-AI Technique (Backtracking Algorithm)

# ## Aim

# To implement the N-Queens problem using a non-AI technique based on the Backtracking algorithm in Python with a graphical user interface using the Tkinter library.

# ---

# # Problem Statement

# The objective of this experiment is to place **N queens** on an **N × N chessboard** such that no two queens attack each other. A queen can attack another queen horizontally, vertically, and diagonally. The program uses the Backtracking algorithm to find a valid arrangement and visually displays the solution using a graphical chessboard.

# ---

# # Theory

# ## Introduction to the N-Queens Problem

# The N-Queens problem is a classical combinatorial problem in computer science and mathematics. The goal is to arrange N queens on a chessboard so that:

# * No two queens share the same row
# * No two queens share the same column
# * No two queens share the same diagonal

# The problem is widely used to demonstrate recursive problem-solving and constraint satisfaction techniques.

# ---

# # Non-AI Technique Used: Backtracking

# The implemented solution uses the **Backtracking algorithm**, which is a traditional non-AI problem-solving technique.

# Backtracking works by:

# 1. Placing a queen in a valid position.
# 2. Moving to the next column.
# 3. Checking whether the next queen can be safely placed.
# 4. If no valid position exists, the algorithm backtracks to the previous queen and changes its position.
# 5. The process continues until all queens are successfully placed.

# ---

# # Working of the Algorithm

# The board is represented as a two-dimensional matrix.

# * `1` → Queen placed
# * `0` → Empty position

# The algorithm places queens column by column.

# For each position:

# * The row on the left side is checked.
# * Upper-left diagonal is checked.
# * Lower-left diagonal is checked.

# If the position is safe, the queen is placed. Otherwise, another row is tested.

# ---

# # Time Complexity

# The worst-case time complexity of the Backtracking approach is:

# [
# O(N!)
# ]

# This occurs because the algorithm may need to explore multiple possible queen arrangements recursively.

# Space complexity:

# [
# O(N^2)
# ]

# due to the storage of the chessboard.

# ---

# # Relevance in Computer Science

# The N-Queens problem demonstrates important concepts such as:

# * Recursive programming
# * Constraint satisfaction
# * Depth-first search
# * Backtracking
# * State-space exploration

# It is commonly used in:

# * Compiler design
# * Puzzle solving
# * Scheduling problems
# * Resource allocation systems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept the value of `N` from the user.
# 3. Create an empty `N × N` chessboard.
# 4. Begin placing queens from the first column.
# 5. For each row in the current column:

#    * Check whether the position is safe.
# 6. If safe:

#    * Place the queen.
#    * Recursively move to the next column.
# 7. If all queens are placed successfully:

#    * Store the solution.
# 8. If no valid position exists:

#    * Remove the previously placed queen.
#    * Backtrack to try another position.
# 9. Display the final solution graphically.
# 10. End the program.

# ---

# # Pseudocode

# ```text
# START

# INPUT N

# IF N < 4
#     DISPLAY "Invalid Input"
#     STOP

# CREATE NxN board initialized with 0

# FUNCTION is_safe(row, col)

#     CHECK left side row
#     CHECK upper-left diagonal
#     CHECK lower-left diagonal

#     IF queen found
#         RETURN False

#     RETURN True

# FUNCTION backtrack(col)

#     IF col == N
#         RETURN True

#     FOR each row from 0 to N-1

#         IF is_safe(row, col)

#             PLACE queen

#             IF backtrack(col + 1)
#                 RETURN True

#             REMOVE queen

#     RETURN False

# CALL backtrack(0)

# DISPLAY board solution

# STOP
# ```

# ---

# # Diagram

# ## Flowchart of Backtracking Process

# ```text
#             ┌───────────────┐
#             │   Start       │
#             └──────┬────────┘
#                    │
#                    ▼
#          ┌──────────────────┐
#          │ Input Value of N │
#          └────────┬─────────┘
#                   │
#                   ▼
#        ┌──────────────────────┐
#        │ Create Empty Board   │
#        └─────────┬────────────┘
#                  │
#                  ▼
#       ┌────────────────────────┐
#       │ Place Queen in Column  │
#       └──────────┬─────────────┘
#                  │
#                  ▼
#       ┌────────────────────────┐
#       │ Check Safe Position    │
#       └───────┬────────┬───────┘
#               │Yes     │No
#               ▼        ▼
#    ┌────────────────┐  Try Next Row
#    │ Place Queen    │
#    └──────┬─────────┘
#           │
#           ▼
#  ┌─────────────────────┐
#  │ Move to Next Column │
#  └────────┬────────────┘
#           │
#           ▼
#  ┌─────────────────────┐
#  │ All Queens Placed ? │
#  └──────┬────────┬─────┘
#         │Yes     │No
#         ▼        ▼
#   Display       Backtrack
#   Solution
# ```

# ---

# # Expected Output

# ## Input

# ```text
# Enter N: 4
# ```

# ---

# ## Graphical Output

# ```text
# -------------
# | Q |   |   |   |
# -------------
# |   |   | Q |   |
# -------------
# |   |   |   | Q |
# -------------
# |   | Q |   |   |
# -------------
# ```

# Queens are visually displayed on the chessboard using the 👑 symbol.

# ---

# # Sample GUI Representation

# ```text
# ♕ placed at safe positions on checkerboard pattern
# ```

# ---

# # Conclusion

# The experiment successfully implements the N-Queens problem using the Backtracking algorithm, which is a classical non-AI technique. The program efficiently explores valid queen placements using recursive state-space search and constraint checking. The graphical interface enhances visualization and understanding of the solution process. This experiment provides practical exposure to recursion, backtracking, and combinatorial optimization problems.
