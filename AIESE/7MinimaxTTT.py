import tkinter as tk
from tkinter import messagebox

# ---------------- GAME SETUP ----------------
board = [""] * 9
human = "X"
ai = "O"

# ---------------- WIN CHECK ----------------
def check_winner(b, player):
    wins = [(0,1,2),(3,4,5),(6,7,8),
            (0,3,6),(1,4,7),(2,5,8),
            (0,4,8),(2,4,6)]
    return any(b[i]==b[j]==b[k]==player for i,j,k in wins)

def is_draw(b):
    return "" not in b

# ---------------- MINIMAX ----------------
def minimax(b, depth, is_max):
    if check_winner(b, ai):
        return 1
    if check_winner(b, human):
        return -1
    if is_draw(b):
        return 0

    if is_max:
        best = -100
        for i in range(9):
            if b[i] == "":
                b[i] = ai
                score = minimax(b, depth+1, False)
                b[i] = ""
                best = max(best, score)
        return best
    else:
        best = 100
        for i in range(9):
            if b[i] == "":
                b[i] = human
                score = minimax(b, depth+1, True)
                b[i] = ""
                best = min(best, score)
        return best

# ---------------- AI MOVE ----------------
def ai_move():
    best_score = -100
    move = -1

    for i in range(9):
        if board[i] == "":
            board[i] = ai
            score = minimax(board, 0, False)
            board[i] = ""

            if score > best_score:
                best_score = score
                move = i

    board[move] = ai
    buttons[move].config(text=ai)

# ---------------- CLICK ----------------
def click(i):
    if board[i] == "":
        board[i] = human
        buttons[i].config(text=human)

        if check_winner(board, human):
            messagebox.showinfo("Game", "You Win!")
            reset()
            return

        if is_draw(board):
            messagebox.showinfo("Game", "Draw!")
            reset()
            return

        ai_move()

        if check_winner(board, ai):
            messagebox.showinfo("Game", "AI Wins!")
            reset()
            return

        if is_draw(board):
            messagebox.showinfo("Game", "Draw!")
            reset()

# ---------------- RESET ----------------
def reset():
    global board
    board = [""] * 9
    for b in buttons:
        b.config(text="")

# ---------------- GUI ----------------
root = tk.Tk()
root.title("Tic Tac Toe - Minimax AI")

buttons = []

for i in range(9):
    btn = tk.Button(root, text="", font=("Arial", 24),
                    width=5, height=2,
                    command=lambda i=i: click(i))
    btn.grid(row=i//3, column=i%3)
    buttons.append(btn)

tk.Button(root, text="Reset", command=reset)\
    .grid(row=3, columnspan=3)

root.mainloop()

# # Experiment: Tic Tac Toe using Minimax Algorithm

# ## Aim

# To implement the Minimax Algorithm for solving the Tic Tac Toe game using Python and develop an intelligent AI opponent using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to develop an AI-based Tic Tac Toe game in which the computer uses the Minimax algorithm to determine the optimal move. The AI must play intelligently and either win or force a draw against the human player.

# ---

# # Theory

# ## Introduction to Tic Tac Toe

# Tic Tac Toe is a two-player turn-based strategy game played on a 3×3 grid.

# Rules:

# * One player uses `X`
# * Other player uses `O`
# * Players alternate turns
# * First player to align three symbols horizontally, vertically, or diagonally wins

# If all cells are filled without a winner, the game ends in a draw.

# ---

# # Artificial Intelligence in Tic Tac Toe

# The AI opponent uses the **Minimax Algorithm**, a decision-making algorithm widely used in:

# * Game Theory
# * Artificial Intelligence
# * Strategic decision systems

# The Minimax algorithm enables the computer to choose the best possible move assuming the opponent also plays optimally.

# ---

# # Minimax Algorithm

# The Minimax algorithm recursively explores all possible game states and selects the move with:

# * Maximum score for AI
# * Minimum score for Human player

# ---

# # Working Principle

# ## Maximizing Player

# The AI attempts to maximize the score.

# ```text
# AI Win  → +1
# Draw    →  0
# AI Loss → -1
# ```

# ---

# ## Minimizing Player

# The human player attempts to minimize the AI score.

# The algorithm alternates between:

# * Maximizer (AI)
# * Minimizer (Human)

# ---

# # Recursive Game Tree

# The algorithm generates a game tree:

# ```text
# Current Move
#     ├── Possible Move 1
#     ├── Possible Move 2
#     ├── Possible Move 3
# ```

# Each branch represents a future game state.

# The algorithm recursively evaluates all branches and selects the optimal move.

# ---

# # Evaluation Function

# The evaluation function checks:

# * AI victory
# * Human victory
# * Draw condition

# Scores assigned:

# * `+1` → AI wins
# * `-1` → Human wins
# * `0` → Draw

# ---

# # Time Complexity

# Worst-case complexity:

# [
# O(b^d)
# ]

# where:

# * (b) = branching factor
# * (d) = search depth

# For Tic Tac Toe:

# [
# O(9!)
# ]

# because all possible game states may be explored.

# Space complexity:

# [
# O(d)
# ]

# due to recursive call stack.

# ---

# # Advantages of Minimax

# * Guarantees optimal move
# * Never loses if implemented correctly
# * Suitable for turn-based games
# * Demonstrates intelligent decision making

# ---

# # Applications of Minimax

# * Chess engines
# * Checkers
# * Tic Tac Toe
# * Connect Four
# * Strategic planning systems
# * Decision support systems

# ---

# # Relevance in Artificial Intelligence

# Minimax demonstrates:

# * Adversarial search
# * Game tree exploration
# * Recursive reasoning
# * Optimal decision making
# * Strategic AI behavior

# It is a fundamental algorithm in Game AI development.

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the game.
# 2. Human selects a position.
# 3. Update the board.
# 4. Check winner condition.
# 5. If game not over:

#    * AI evaluates all possible moves.
# 6. Apply Minimax recursively.
# 7. Select move with highest score.
# 8. Update board with AI move.
# 9. Repeat until:

#    * AI wins
#    * Human wins
#    * Draw occurs
# 10. Reset board if game ends.
# 11. Stop.

# ---

# # Pseudocode

# ```text
# START

# INITIALIZE board

# FUNCTION minimax(board, isMax)

#     IF AI wins
#         RETURN +1

#     IF Human wins
#         RETURN -1

#     IF Draw
#         RETURN 0

#     IF isMax

#         best = -∞

#         FOR each empty cell

#             MAKE AI move

#             score = minimax(board, False)

#             UNDO move

#             best = MAX(best, score)

#         RETURN best

#     ELSE

#         best = +∞

#         FOR each empty cell

#             MAKE Human move

#             score = minimax(board, True)

#             UNDO move

#             best = MIN(best, score)

#         RETURN best

# FUNCTION ai_move()

#     SELECT move with highest minimax value

# DISPLAY board

# STOP
# ```

# ---

# # Diagram

# ## Minimax Game Tree

# ```text
#                      Current State
#                     /      |      \
#                   X        X        X
#                  /          \        \
#               O Move      O Move    O Move
#                /             \         \
#            AI Win          Draw      Human Win

#             +1               0          -1
# ```

# ---

# # GUI Design

# The graphical interface contains:

# * 3×3 Tic Tac Toe board
# * Human interaction buttons
# * AI-generated moves
# * Reset button
# * Winner notification dialog

# ---

# # Expected Output

# ## Initial Board

# ```text
# |   |   |   |
# |---|---|---|
# |   |   |   |
# |---|---|---|
# |   |   |   |
# ```

# ---

# # During Gameplay

# ```text
# Human Move: X
# AI Move: O
# ```

# Example:

# ```text
# | X | O | X |
# |---|---|---|
# | O | X |   |
# |---|---|---|
# |   |   | O |
# ```

# ---

# # Final Output Cases

# ## AI Wins

# ```text
# AI Wins!
# ```

# ---

# ## Human Wins

# ```text
# You Win!
# ```

# ---

# ## Draw

# ```text
# Draw!
# ```

# ---

# # Sample Output

# ```text
# Player Move → Cell 1
# AI Move → Cell 5
# Player Move → Cell 2
# AI Move → Cell 9

# Result: AI Wins
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the Minimax Algorithm for solving the Tic Tac Toe problem. The AI intelligently evaluates all possible game states and selects the optimal move using recursive adversarial search. The experiment highlights the practical application of Minimax in Artificial Intelligence and game theory while demonstrating strategic decision-making and optimal gameplay behavior.
