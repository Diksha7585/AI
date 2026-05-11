import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tic Tac Toe ")
root.resizable(False, False)

board = [[' ' for _ in range(3)] for _ in range(3)]
buttons = [[None]*3 for _ in range(3)]

def check_winner(player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True

    if all(board[i][i] == player for i in range(3)):
        return True
    if all(board[i][2-i] == player for i in range(3)):
        return True

    return False

def is_full():
    return all(board[i][j] != ' ' for i in range(3) for j in range(3))

def try_move(symbol):
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = symbol
                if check_winner(symbol):
                    board[i][j] = 'O'
                    buttons[i][j].config(text='O', state='disabled')
                    return True
                board[i][j] = ' '
    return False

def computer_move():
    if try_move('O'):
        return

    if try_move('X'):
        return

    if board[1][1] == ' ':
        board[1][1] = 'O'
        buttons[1][1].config(text='O', state='disabled')
        return

    for r, c in [(0,0),(0,2),(2,0),(2,2)]:
        if board[r][c] == ' ':
            board[r][c] = 'O'
            buttons[r][c].config(text='O', state='disabled')
            return

    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                board[i][j] = 'O'
                buttons[i][j].config(text='O', state='disabled')
                return

def click(row, col):
    if board[row][col] != ' ':
        return

    board[row][col] = 'X'
    buttons[row][col].config(text='X', state='disabled')

    if check_winner('X'):
        messagebox.showinfo("Result", "You Win!")
        root.destroy()
        return

    if is_full():
        messagebox.showinfo("Result", "It's a Draw!")
        root.destroy()
        return

    computer_move()

    if check_winner('O'):
        messagebox.showinfo("Result", "Computer Wins!")
        root.destroy()
        return

for i in range(3):
    for j in range(3):
        buttons[i][j] = tk.Button(
            root,
            text=' ',
            font=('Arial', 24),
            width=5,
            height=2,
            command=lambda r=i, c=j: click(r, c)
        )
        buttons[i][j].grid(row=i, column=j)

root.mainloop()
# # Experiment: Tic Tac Toe Game using Artificial Intelligence in Python

# ## Aim

# To develop a Tic Tac Toe game using Python and the Tkinter library where a human player competes against a computer-controlled opponent implementing basic Artificial Intelligence strategies.

# ---

# # Problem Statement

# The objective of this experiment is to design and implement an intelligent Tic Tac Toe game in Python. The system allows a human player to play against the computer on a 3×3 grid. The computer uses rule-based Artificial Intelligence techniques to analyze the board, make strategic decisions, block the opponent’s winning moves, and attempt to win the game.

# ---

# # Theory

# ## Introduction to Tic Tac Toe

# Tic Tac Toe is a classic two-player strategy game played on a 3×3 grid. One player uses the symbol **X** and the other uses **O**. The goal is to place three identical symbols consecutively in a row, column, or diagonal before the opponent does.

# This experiment demonstrates how Artificial Intelligence concepts can be integrated into a game environment using decision-making logic.

# ---

# ## Artificial Intelligence in the Game

# The computer opponent uses a **rule-based AI strategy** instead of random move selection. The implemented AI follows these steps:

# 1. Check whether the computer can win in the next move.
# 2. If not, check whether the human player can win in the next move and block it.
# 3. If neither condition exists, select the center position if available.
# 4. Otherwise, select one of the corner positions.
# 5. If corners are unavailable, select the next available empty cell.

# This approach improves gameplay efficiency and simulates intelligent behavior.

# ---

# ## Working of the Algorithm

# The program maintains a 3×3 matrix representing the board state. Each cell contains:

# * `'X'` → Human player move
# * `'O'` → Computer move
# * `' '` → Empty space

# The program continuously checks for:

# * Winning conditions
# * Draw conditions
# * Best possible computer move

# The graphical interface is implemented using the Tkinter GUI toolkit.

# ---

# ## Time Complexity

# The board size is fixed at 3×3.

# ### Winner Checking

# The algorithm checks:

# * 3 rows
# * 3 columns
# * 2 diagonals

# Therefore:

# [
# T(n) = O(1)
# ]

# ### Computer Move Selection

# The computer scans at most 9 cells multiple times.

# Since the board size is constant:

# [
# T(n) = O(1)
# ]

# Thus, the game executes efficiently with negligible computational overhead.

# ---

# ## Relevance in Artificial Intelligence

# This experiment demonstrates important AI concepts such as:

# * Rule-based decision making
# * Game state evaluation
# * Heuristic strategies
# * Adversarial game logic
# * Human-computer interaction

# The experiment forms a foundation for advanced AI game algorithms such as:

# * Minimax Algorithm
# * Alpha-Beta Pruning
# * Reinforcement Learning

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program and initialize the GUI window.
# 2. Create a 3×3 game board.
# 3. Wait for the user to click a cell.
# 4. Place symbol `'X'` in the selected position.
# 5. Check if the player has won.
# 6. If the board is full, declare a draw.
# 7. Execute the computer move using AI logic:

#    * Try to win.
#    * Block the opponent.
#    * Choose center position.
#    * Choose corner position.
#    * Choose remaining empty position.
# 8. Update the board with symbol `'O'`.
# 9. Check if the computer has won.
# 10. Repeat until the game ends.
# 11. Display result message.
# 12. Terminate the application.

# ---

# # Pseudocode

# ```text
# START

# Create game window
# Initialize 3×3 board with empty spaces

# FUNCTION check_winner(player)
#     Check all rows
#     Check all columns
#     Check diagonals
#     IF three symbols match
#         RETURN True
#     ELSE
#         RETURN False

# FUNCTION is_full()
#     IF no empty cells exist
#         RETURN True
#     ELSE
#         RETURN False

# FUNCTION try_move(symbol)
#     FOR each empty cell
#         Place symbol temporarily
#         IF winning condition achieved
#             Make move permanent
#             RETURN True
#         Undo move
#     RETURN False

# FUNCTION computer_move()
#     IF computer can win
#         Make winning move
#     ELSE IF player can win
#         Block player
#     ELSE IF center empty
#         Take center
#     ELSE IF corner empty
#         Take corner
#     ELSE
#         Take first available cell

# FUNCTION click(row, col)
#     IF cell already occupied
#         RETURN

#     Place 'X'

#     IF player wins
#         Display "You Win"
#         END

#     IF board full
#         Display "Draw"
#         END

#     Execute computer_move()

#     IF computer wins
#         Display "Computer Wins"
#         END

# Display GUI window
# Run main event loop

# STOP
# ```

# ---

# # Diagram

# ## Flowchart of Game Logic

# ```text
#             ┌──────────────┐
#             │   Start Game │
#             └──────┬───────┘
#                    │
#                    ▼
#         ┌────────────────────┐
#         │ Initialize Board   │
#         └─────────┬──────────┘
#                   │
#                   ▼
#         ┌────────────────────┐
#         │ Player Clicks Cell │
#         └─────────┬──────────┘
#                   │
#                   ▼
#         ┌────────────────────┐
#         │ Place 'X' Symbol   │
#         └─────────┬──────────┘
#                   │
#                   ▼
#         ┌────────────────────┐
#         │ Check Player Win   │
#         └──────┬───────┬─────┘
#                │Yes    │No
#                ▼       ▼
#       ┌────────────┐   ┌────────────────┐
#       │ Player Won │   │ Computer Move  │
#       └────────────┘   └──────┬─────────┘
#                                │
#                                ▼
#                     ┌──────────────────┐
#                     │ AI Selects Move  │
#                     └────────┬─────────┘
#                              │
#                              ▼
#                     ┌──────────────────┐
#                     │ Check Computer   │
#                     │ Winning State    │
#                     └──────┬─────┬─────┘
#                            │Yes  │No
#                            ▼     ▼
#                   ┌────────────┐ ┌──────────┐
#                   │Computer Won│ │Continue  │
#                   └────────────┘ └──────────┘
# ```

# ---

# # Expected Output

# ## Sample Console/GUI Output

# ### Initial Game Window

# ```text
# -------------
# |   |   |   |
# -------------
# |   |   |   |
# -------------
# |   |   |   |
# -------------
# ```

# ### During Gameplay

# ```text
# -------------
# | X | O | X |
# -------------
# | O | X |   |
# -------------
# | O |   | X |
# -------------
# ```

# ### Result Messages

# ```text
# You Win!
# ```

# OR

# ```text
# Computer Wins!
# ```

# OR

# ```text
# It's a Draw!
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of an AI-based Tic Tac Toe game using Python and Tkinter. The system applies rule-based intelligent decision-making to create a competitive gameplay experience. The project provides practical understanding of Artificial Intelligence concepts such as heuristic evaluation, strategic move selection, and game-state analysis.
