import tkinter as tk
from tkinter import messagebox,simpledialog
import heapq

# A* N-Puzzle Solver

N=3
GOAL=()
cells=[]
path=[]
step=0

# Create goal state
def create_goal(n):
    nums=list(range(1,n*n))+[0]
    return tuple(tuple(nums[i*n:(i+1)*n]) for i in range(n))

# Manhattan heuristic
def manhattan(state):
    d=0
    for i in range(N):
        for j in range(N):
            val=state[i][j]
            if val:
                gx,gy=(val-1)//N,(val-1)%N
                d+=abs(i-gx)+abs(j-gy)
    return d

# Check puzzle solvability
def is_solvable(state):
    arr=[x for row in state for x in row if x]
    inv=sum(arr[i]>arr[j] for i in range(len(arr))
            for j in range(i+1,len(arr)))

    if N%2:
        return inv%2==0

    for i in range(N):
        if 0 in state[i]:
            row=N-i
            break

    return inv%2==0 if row%2 else inv%2==1

# Find blank tile position
def find_blank(state):
    for i in range(N):
        for j in range(N):
            if state[i][j]==0:
                return i,j

# Generate neighboring states
def neighbors(state):
    x,y=find_blank(state)
    moves=[(-1,0),(1,0),(0,-1),(0,1)]
    result=[]

    for dx,dy in moves:
        nx,ny=x+dx,y+dy

        if 0<=nx<N and 0<=ny<N:
            temp=[list(r) for r in state]
            temp[x][y],temp[nx][ny]=temp[nx][ny],temp[x][y]
            result.append(tuple(tuple(r) for r in temp))

    return result

# A* Algorithm
def a_star(start):
    pq=[]
    cost={start:0}
    c=0

    heapq.heappush(pq,(manhattan(start),c,start,[]))

    while pq:
        _,_,curr,p=heapq.heappop(pq)

        if curr==GOAL:
            return p+[curr]

        for nxt in neighbors(curr):
            g=cost[curr]+1

            if nxt not in cost or g<cost[nxt]:
                cost[nxt]=g
                c+=1

                heapq.heappush(
                    pq,
                    (g+manhattan(nxt),c,nxt,p+[curr])
                )

# Update GUI grid
def update(state,prev=None):
    for i in range(N):
        for j in range(N):
            val=state[i][j]
            cells[i][j]["text"]="" if val==0 else str(val)
            cells[i][j]["bg"]="white"

    # Highlight moved tile
    if prev:
        for i in range(N):
            for j in range(N):
                if prev[i][j]!=state[i][j] and state[i][j]!=0:
                    cells[i][j]["bg"]="yellow"

# Animate solution
def animate():
    global step

    if step>=len(path):
        return

    prev=path[step-1] if step else None
    update(path[step],prev)

    step_label.config(text=f"Steps: {step}")
    step+=1

    root.after(700,animate)

# Solve puzzle
def solve():
    global path,step

    try:
        start=[]
        nums=[]

        for i in range(N):
            row=[]

            for j in range(N):
                val=cells[i][j]["text"] or "0"
                num=int(val)

                row.append(num)
                nums.append(num)

            start.append(tuple(row))

        start=tuple(start)

        # Validate numbers
        if sorted(nums)!=list(range(N*N)):
            messagebox.showerror("Error",f"Use 0-{N*N-1} exactly once")
            return

        if not is_solvable(start):
            messagebox.showerror("Result","Puzzle Unsolvable")
            return

        path=a_star(start)

        if not path:
            messagebox.showerror("Result","No Solution")
            return

        step=0
        animate()

    except Exception as e:
        messagebox.showerror("Error",str(e))

# Edit tile value
def edit(i,j):
    val=simpledialog.askinteger(
        "Input",
        f"Enter 0-{N*N-1}"
    )

    if val is not None:
        cells[i][j]["text"]="" if val==0 else str(val)

# Load sample puzzle
def sample():
    nums=list(range(1,N*N))+[0]
    state=[]
    k=0

    for i in range(N):
        row=[]

        for j in range(N):
            row.append(nums[k])
            k+=1

        state.append(row)

    # Small valid shuffle
    if N>=2:
        state[N-1][N-1],state[N-1][N-2]=\
        state[N-1][N-2],state[N-1][N-1]

    update(tuple(tuple(r) for r in state))

# Create GUI grid
def create_grid():
    global cells,GOAL,step_label

    GOAL=create_goal(N)

    for w in root.winfo_children():
        w.destroy()

    cells=[]

    for i in range(N):
        row=[]

        for j in range(N):
            lbl=tk.Label(
                root,
                width=4,
                height=2,
                font=("Arial",22),
                relief="solid",
                bg="white"
            )

            lbl.grid(row=i,column=j,padx=2,pady=2)

            lbl.bind(
                "<Button-1>",
                lambda e,i=i,j=j: edit(i,j)
            )

            row.append(lbl)

        cells.append(row)

    step_label=tk.Label(
        root,
        text="Steps: 0",
        font=("Arial",14,"bold")
    )

    step_label.grid(row=N,columnspan=N,pady=10)

    tk.Button(
        root,
        text="Solve A*",
        bg="green",
        fg="white",
        font=("Arial",12,"bold"),
        command=solve
    ).grid(row=N+1,columnspan=N,pady=5)

    tk.Button(
        root,
        text="Load Sample",
        command=sample
    ).grid(row=N+2,columnspan=N,pady=5)

    sample()

# Main window
root=tk.Tk()
root.title("N-Puzzle Solver")

# Ask N value
N=simpledialog.askinteger(
    "N Puzzle",
    "Enter N\n3=8 Puzzle\n4=15 Puzzle",
    minvalue=2,
    maxvalue=6
)

if N is None:
    root.destroy()
    exit()

create_grid()
root.mainloop()


# # Experiment: Solving the N-Puzzle Problem using A* Algorithm

# ## Aim

# To implement the A* (A-Star) search algorithm for solving the N-Puzzle problem in Python and visualize the solution process using the Tkinter graphical user interface.

# ---

# # Problem Statement

# The objective of this experiment is to solve the N-Puzzle problem using the A* search algorithm. The program rearranges numbered tiles on an (N \times N) puzzle board by sliding tiles into the empty space to reach the desired goal configuration. The algorithm uses heuristic evaluation and path cost calculation to determine the optimal sequence of moves required to solve the puzzle efficiently.

# ---

# # Theory

# ## Introduction to the N-Puzzle Problem

# The N-Puzzle problem is a generalized version of the 8-Puzzle and 15-Puzzle problems.

# The puzzle consists of:

# * (N^2 - 1) numbered tiles
# * One blank space
# * An (N \times N) board

# Examples:

# * (3 \times 3) → 8-Puzzle
# * (4 \times 4) → 15-Puzzle

# The objective is to arrange the tiles in ascending order using minimum moves.

# ---

# # Goal State

# For a (3 \times 3) puzzle:

# ```text id="xv1r9a"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 5 | 6 |
# -------------
# | 7 | 8 |   |
# -------------
# ```

# For a (4 \times 4) puzzle:

# ```text id="z5h4mf"
# -----------------
# | 1 | 2 | 3 | 4 |
# -----------------
# | 5 | 6 | 7 | 8 |
# -----------------
# | 9 |10 |11 |12 |
# -----------------
# |13 |14 |15 |   |
# -----------------
# ```

# where `0` represents the blank tile.

# ---

# # A* Search Algorithm

# A* (A-Star) is an informed search algorithm that combines:

# * Actual path cost
# * Estimated heuristic cost

# The evaluation function is:

# f(n)=g(n)+h(n)

# where:

# * (g(n)) = cost from start node
# * (h(n)) = heuristic estimate to goal
# * (f(n)) = total estimated cost

# The algorithm selects the node with the smallest (f(n)) value.

# ---

# # Heuristic Function

# The program uses the **Manhattan Distance Heuristic**.

# The heuristic is calculated as:

# h(n)=\sum |x_i-x_g|+|y_i-y_g|

# where:

# * ((x_i,y_i)) = current tile position
# * ((x_g,y_g)) = goal tile position

# The heuristic estimates the minimum number of moves required to reach the goal state.

# ---

# # Solvability Condition

# Before solving, the algorithm checks whether the puzzle is solvable.

# For odd-sized boards:

# \text{Puzzle is solvable if inversions are even}

# For even-sized boards:

# * Solvability depends on:

#   * inversion count
#   * blank tile row position

# An inversion occurs when a larger numbered tile appears before a smaller numbered tile.

# ---

# # Working of the Algorithm

# The algorithm works as follows:

# 1. Create the goal state dynamically.
# 2. Accept puzzle input from the user.
# 3. Verify puzzle solvability.
# 4. Insert the initial state into the priority queue.
# 5. Calculate:

#    * (g(n))
#    * (h(n))
#    * (f(n))
# 6. Expand the node with minimum (f(n)).
# 7. Generate neighboring states by moving the blank tile.
# 8. Update costs for neighboring states.
# 9. Repeat until:

#    * goal state is reached, or
#    * no solution exists.

# ---

# # Neighbor Generation

# Possible moves:

# * Up
# * Down
# * Left
# * Right

# The blank tile swaps position with adjacent tiles to create new states.

# ---

# # Time Complexity

# Worst-case complexity:

# [
# O(b^d)
# ]

# where:

# * (b) = branching factor
# * (d) = depth of solution

# Priority queue operations require:

# [
# O(\log n)
# ]

# Space complexity:

# [
# O(b^d)
# ]

# because all explored states may need storage.

# ---

# # Advantages of A* Algorithm

# * Guarantees optimal solution
# * Efficient heuristic-based search
# * Faster than uninformed search algorithms
# * Suitable for large state-space problems

# ---

# # Relevance in Artificial Intelligence

# The N-Puzzle problem demonstrates important AI concepts such as:

# * Heuristic search
# * Optimal pathfinding
# * State-space exploration
# * Intelligent decision making
# * Search optimization

# Applications include:

# * Robotics
# * Route planning
# * Automated systems
# * Game AI
# * Navigation systems

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept the value of (N).
# 3. Generate the goal state dynamically.
# 4. Create the puzzle board.
# 5. Accept initial puzzle configuration.
# 6. Validate the input numbers.
# 7. Check puzzle solvability.
# 8. Insert the initial state into the priority queue.
# 9. Repeat until queue becomes empty:

#    * Remove node with minimum (f(n))
#    * Check goal state
#    * Generate neighboring states
#    * Calculate:

#      * (g(n))
#      * (h(n))
#      * (f(n))
#    * Insert neighbors into queue
# 10. Display animated solution.
# 11. End the program.

# ---

# # Pseudocode

# ```text id="2h5mwa"
# START

# INPUT N

# GENERATE goal state

# FUNCTION heuristic(state)

#     CALCULATE Manhattan distance

#     RETURN distance

# FUNCTION solvable(state)

#     CALCULATE inversions

#     CHECK solvability condition

# FUNCTION neighbors(state)

#     FIND blank tile

#     GENERATE valid moves

# FUNCTION A_star(start)

#     CREATE priority queue

#     INSERT start state

#     WHILE queue not empty

#         REMOVE node with minimum f(n)

#         IF goal reached
#             RETURN solution path

#         GENERATE neighboring states

#         FOR each neighbor

#             CALCULATE g(n)

#             CALCULATE h(n)

#             CALCULATE f(n)

#             INSERT into queue

# DISPLAY animated solution

# STOP
# ```

# ---

# # Diagram

# ## A* Search Flow for N-Puzzle

# ```text id="2my2y5"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#            ┌────────────────────────┐
#            │ Input N and Puzzle     │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Check Solvability      │
#            └──────┬─────────┬───────┘
#                   │Yes      │No
#                   ▼         ▼
#         ┌─────────────────┐ Display
#         │ Insert into PQ  │ Unsolvable
#         └────────┬────────┘
#                  │
#                  ▼
#         ┌─────────────────┐
#         │ Remove Best Node│
#         └────────┬────────┘
#                  │
#                  ▼
#         ┌─────────────────┐
#         │ Goal Reached ?  │
#         └──────┬────┬─────┘
#                │Yes │No
#                ▼    ▼
#         Display    Generate
#         Solution   Neighbors
#                        │
#                        ▼
#                 Calculate f(n)
#                        │
#                        ▼
#                  Insert into PQ
# ```

# ---

# # Expected Output

# ## Initial State (3×3 Example)

# ```text id="eb5n1v"
# -------------
# | 1 | 2 | 3 |
# -------------
# | 4 | 5 | 6 |
# -------------
# | 7 |   | 8 |
# -------------
# ```

# ---

# # Intermediate State

# ```text id="n0h4ce"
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

# ```text id="e9j7m0"
# Graphical interface displaying:
# - Dynamic N×N puzzle grid
# - Editable tiles
# - Solve A* button
# - Sample puzzle loader
# - Animated tile movement
# - Step counter
# - Highlighted moving tiles
# ```

# ---

# # Final Output

# ```text id="f2q4zn"
# Puzzle Solved Successfully
# Optimal Path Found
# Steps Displayed Graphically
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of the A* algorithm for solving the generalized N-Puzzle problem. The algorithm efficiently combines actual path cost and heuristic estimation to determine the optimal sequence of moves. The Manhattan Distance heuristic significantly improves search performance and guarantees optimal solutions. The graphical visualization enhances understanding of heuristic search, optimal pathfinding, and state-space exploration techniques used in Artificial Intelligence.
