import tkinter as tk
from tkinter import messagebox

def generate_magic_square():
    try:
        N = int(entry.get())
        if N < 3 or N % 2 == 0:
            messagebox.showerror("Error", "Enter an odd number ≥ 3")
            return
    except:
        messagebox.showerror("Error", "Invalid input")
        return

    magic_square = [[0]*N for _ in range(N)]

    num = 1
    i, j = 0, N // 2

    while num <= N*N:
        magic_square[i][j] = num
        num += 1

        new_i = (i - 1) % N
        new_j = (j + 1) % N

        if magic_square[new_i][new_j]:
            i = (i + 1) % N
        else:
            i, j = new_i, new_j

    draw_square(magic_square, N)

def draw_square(square, N):
    canvas.delete("all")
    size = 400
    cell = size // N

    for i in range(N):
        for j in range(N):
            canvas.create_rectangle(
                j*cell, i*cell,
                (j+1)*cell, (i+1)*cell
            )
            canvas.create_text(
                j*cell + cell//2,
                i*cell + cell//2,
                text=str(square[i][j]),
                font=("Arial", max(12, cell//4))
            )

    magic_constant = N * (N*N + 1) // 2
    label_result.config(text=f"Magic Constant = {magic_constant}")

root = tk.Tk()
root.title("Magic Square")

tk.Label(root, text="Enter odd N (≥3):").pack()
entry = tk.Entry(root)
entry.pack()

tk.Button(root, text="Generate", command=generate_magic_square).pack(pady=5)

canvas = tk.Canvas(root, width=400, height=400)
canvas.pack()

label_result = tk.Label(root, text="")
label_result.pack(pady=5)

root.mainloop()


# # Experiment: Generation of Magic Square using Non-AI Technique

# ## Aim

# To implement a program for generating a Magic Square of odd order using a non-AI mathematical technique in Python with graphical visualization using the Tkinter library.

# ---

# # Problem Statement

# The objective of this experiment is to generate an odd-ordered Magic Square in which the sum of numbers in every row, column, and diagonal is equal. The program accepts an odd integer `N ≥ 3` from the user and constructs the corresponding Magic Square using the Siamese method.

# ---

# # Theory

# ## Introduction to Magic Square

# A Magic Square is a square matrix of order `N × N` filled with distinct integers from `1` to `N²` such that:

# * The sum of each row is equal.
# * The sum of each column is equal.
# * The sum of both diagonals is equal.

# This common sum is called the **Magic Constant**.

# ---

# ## Magic Constant Formula

# For a magic square of order `N`, the magic constant is:

# M = {N(N^2+1)}/{2}

# where:

# * `N` = order of the magic square
# * `M` = magic constant

# ---

# # Non-AI Technique Used

# The program uses the **Siamese Method** (also called De la Loubère’s Method), which is a traditional mathematical algorithm for generating odd-ordered magic squares.

# This is a deterministic and rule-based approach rather than an Artificial Intelligence technique.

# ---

# # Working of the Algorithm

# The algorithm works as follows:

# 1. Place number `1` in the middle column of the first row.
# 2. Move:

#    * one row upward
#    * one column rightward
# 3. If the move goes outside the matrix boundaries:

#    * wrap around using modular arithmetic.
# 4. If the target cell is already occupied:

#    * move one row downward instead.
# 5. Repeat until all numbers from `1` to `N²` are placed.

# ---

# # Time Complexity

# The algorithm fills each cell exactly once.

# Therefore:

# [
# T(n) = O(N^2)
# ]

# Space complexity:

# [
# O(N^2)
# ]

# because an `N × N` matrix is stored.

# ---

# # Relevance in Computer Science

# Magic Square generation is useful for understanding:

# * Matrix manipulation
# * Modular arithmetic
# * Recursive and iterative logic
# * Mathematical pattern generation
# * Algorithmic problem solving

# Applications include:

# * Cryptography
# * Puzzle design
# * Recreational mathematics
# * Educational simulations

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept odd integer `N` from the user.
# 3. Validate that `N ≥ 3` and odd.
# 4. Create an empty `N × N` matrix.
# 5. Place number `1` at:

#    * first row
#    * middle column
# 6. Repeat until all numbers are filled:

#    * Move diagonally upward-right.
#    * Wrap around boundaries if necessary.
#    * If the target cell is occupied:

#      * move one row downward.
# 7. Display the completed magic square.
# 8. Calculate and display the magic constant.
# 9. End the program.

# ---

# # Pseudocode

# ```text id="1d4f7z"
# START

# INPUT N

# IF N < 3 OR N is even
#     DISPLAY "Invalid Input"
#     STOP

# CREATE NxN matrix initialized with 0

# SET num = 1
# SET row = 0
# SET col = N / 2

# WHILE num <= N*N

#     PLACE num at matrix[row][col]

#     INCREMENT num

#     new_row = (row - 1) mod N
#     new_col = (col + 1) mod N

#     IF matrix[new_row][new_col] is occupied
#         row = (row + 1) mod N
#     ELSE
#         row = new_row
#         col = new_col

# DISPLAY magic square

# CALCULATE magic constant

# DISPLAY magic constant

# STOP
# ```

# ---

# # Diagram

# ## Flowchart of Magic Square Generation

# ```text id="1hzq52"
#             ┌──────────────┐
#             │    Start     │
#             └──────┬───────┘
#                    │
#                    ▼
#         ┌────────────────────┐
#         │ Input Odd Number N │
#         └─────────┬──────────┘
#                   │
#                   ▼
#       ┌─────────────────────────┐
#       │ Create Empty NxN Matrix │
#       └──────────┬──────────────┘
#                  │
#                  ▼
#       ┌─────────────────────────┐
#       │ Place 1 at Top Middle   │
#       └──────────┬──────────────┘
#                  │
#                  ▼
#       ┌─────────────────────────┐
#       │ Move Up and Right       │
#       └──────────┬──────────────┘
#                  │
#                  ▼
#       ┌─────────────────────────┐
#       │ Cell Occupied ?         │
#       └───────┬─────────┬───────┘
#               │Yes      │No
#               ▼         ▼
#     Move Down One     Place Number
#          Row
#               │
#               ▼
#       ┌─────────────────────────┐
#       │ All Numbers Filled ?    │
#       └───────┬─────────┬───────┘
#               │Yes      │No
#               ▼         ▼
#       Display Magic    Repeat
#          Square
# ```

# ---

# # Expected Output

# ## Input

# ```text id="r1j9q6"
# Enter odd N: 3
# ```

# ---

# ## Generated Magic Square

# ```text id="9p8e0v"
# -------------
# | 8 | 1 | 6 |
# -------------
# | 3 | 5 | 7 |
# -------------
# | 4 | 9 | 2 |
# -------------
# ```

# ---

# ## Magic Constant

# ```text id="xkwqly"
# Magic Constant = 15
# ```

# ---

# # Sample GUI Representation

# ```text id="fjlwm8"
# A graphical square grid displaying all numbers arranged
# such that every row, column, and diagonal has equal sum.
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the generation of a Magic Square using the Siamese method, which is a classical non-AI mathematical technique. The program efficiently constructs the square using matrix traversal and modular arithmetic. The graphical representation improves understanding of number placement patterns and matrix operations. The experiment provides practical knowledge of algorithmic logic, array manipulation, and mathematical computation.
