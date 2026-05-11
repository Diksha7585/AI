from itertools import permutations

letters = ('S','E','N','D','M','O','R','Y')
digits = range(10)

def solve():
    for perm in permutations(digits, len(letters)):
        assign = dict(zip(letters, perm))

        # Leading digit check
        if assign['S'] == 0 or assign['M'] == 0:
            continue

        SEND = (assign['S']*1000 + assign['E']*100 +
                assign['N']*10 + assign['D'])

        MORE = (assign['M']*1000 + assign['O']*100 +
                assign['R']*10 + assign['E'])

        MONEY = (assign['M']*10000 + assign['O']*1000 +
                 assign['N']*100 + assign['E']*10 + assign['Y'])

        if SEND + MORE == MONEY:
            return assign, SEND, MORE, MONEY

    return None

# Run
result = solve()

if result:
    assign, SEND, MORE, MONEY = result
    print("Solution Found!")
    print(assign)
    print(f"{SEND} + {MORE} = {MONEY}")
else:
    print("No Solution")

# # Experiment: Cryptarithmetic Problem using Constraint Satisfaction Algorithm (CSP)

# ## Aim

# To implement a Constraint Satisfaction Problem (CSP) approach for solving the Cryptarithmetic puzzle **SEND + MORE = MONEY** using Python.

# ---

# # Problem Statement

# The objective of this experiment is to solve the Cryptarithmetic puzzle:

# ```text id="h4x9ab"
#  SEND
# +MORE
# ------
# MONEY
# ```

# using Constraint Satisfaction techniques. Each letter represents a unique digit from 0–9, and the program must determine the correct digit assignment such that the arithmetic equation is satisfied.

# ---

# # Theory

# ## Introduction to Constraint Satisfaction Problems (CSP)

# A Constraint Satisfaction Problem (CSP) is a problem-solving technique in Artificial Intelligence where:

# * Variables must be assigned values
# * Assignments must satisfy specific constraints

# A CSP consists of:

# * Variables
# * Domains
# * Constraints

# ---

# # Components of the Cryptarithmetic CSP

# ## Variables

# The letters:

# ```text id="s3d7wy"
# S, E, N, D, M, O, R, Y
# ```

# ---

# ## Domain

# Each variable can take values from:

# ```text id="u6t2vk"
# {0,1,2,3,4,5,6,7,8,9}
# ```

# ---

# ## Constraints

# ### Unique Digit Constraint

# Each letter must represent a different digit.

# Example:

# ```text id="g8m1px"
# S ≠ E ≠ N ≠ D ...
# ```

# ---

# ### Leading Digit Constraint

# The first letters cannot be zero:

# ```text id="v2r5na"
# S ≠ 0
# M ≠ 0
# ```

# ---

# ### Arithmetic Constraint

# The addition must satisfy:

# SEND + MORE = MONEY

# ---

# # Constraint Satisfaction Approach

# The program uses:

# * Permutation generation
# * Constraint checking
# * Backtracking search

# The algorithm:

# 1. Generates possible digit assignments
# 2. Checks constraints
# 3. Rejects invalid assignments
# 4. Stops when a valid solution is found

# ---

# # Permutation Search

# The program generates permutations of digits:

# [
# 10P8
# ]

# which represents assigning 8 unique digits from 10 digits.

# ---

# # Working of the Algorithm

# The algorithm performs the following operations:

# 1. Define all variables.
# 2. Generate permutations of digits.
# 3. Assign digits to letters.
# 4. Check leading digit constraints.
# 5. Construct numerical values:

#    * SEND
#    * MORE
#    * MONEY
# 6. Verify arithmetic correctness.
# 7. Return solution if constraints are satisfied.
# 8. Otherwise continue searching.

# ---

# # Time Complexity

# Worst-case complexity:

# [
# O(10P8)
# ]

# which is approximately:

# [
# 1814400
# ]

# possible assignments.

# Space complexity:

# [
# O(1)
# ]

# excluding permutation storage.

# ---

# # Advantages of CSP Approach

# * Systematic search strategy
# * Constraint pruning reduces invalid states
# * Efficient for logical reasoning problems
# * Widely used in AI problem solving

# ---

# # Relevance in Artificial Intelligence

# Cryptarithmetic problems demonstrate:

# * Constraint propagation
# * Search optimization
# * Logical reasoning
# * Symbolic AI
# * Backtracking techniques

# Applications include:

# * Scheduling systems
# * Puzzle solving
# * Resource allocation
# * Planning systems
# * Automated reasoning

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Define variables representing letters.
# 3. Generate all possible digit permutations.
# 4. Assign digits to letters.
# 5. Check uniqueness constraints.
# 6. Check leading digit constraints.
# 7. Convert words into numbers.
# 8. Verify:

# SEND + MORE = MONEY

# 9. If equation is true:

#    * Display solution
#    * Stop execution
# 10. Otherwise continue searching.
# 11. End program.

# ---

# # Pseudocode

# ```text id="q5p8lr"
# START

# DEFINE letters

# FOR each digit permutation

#     ASSIGN digits to letters

#     IF leading digit is zero
#         CONTINUE

#     CONSTRUCT SEND
#     CONSTRUCT MORE
#     CONSTRUCT MONEY

#     IF SEND + MORE == MONEY

#         DISPLAY solution

#         STOP

# DISPLAY no solution

# STOP
# ```

# ---

# # Diagram

# ## CSP Flow for Cryptarithmetic Problem

# ```text id="m9v6ta"
#                  ┌──────────────┐
#                  │    Start     │
#                  └──────┬───────┘
#                         │
#                         ▼
#            ┌────────────────────────┐
#            │ Generate Permutations  │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Assign Digits          │
#            └──────────┬─────────────┘
#                       │
#                       ▼
#            ┌────────────────────────┐
#            │ Check Constraints      │
#            └──────┬─────────┬───────┘
#                   │Valid    │Invalid
#                   ▼         ▼
#         ┌────────────────┐ Continue
#         │ Verify Equation│ Search
#         └──────┬─────────┘
#                │True
#                ▼
#         Display Solution
# ```

# ---

# # Expected Output

# ## Console Output

# ```text id="c7w2fd"
# Solution Found!

# {'S': 9, 'E': 5, 'N': 6, 'D': 7,
#  'M': 1, 'O': 0, 'R': 8, 'Y': 2}

# 9567 + 1085 = 10652
# ```

# ---

# # Explanation of Solution

# ```text id="f8d3vp"
# S = 9
# E = 5
# N = 6
# D = 7
# M = 1
# O = 0
# R = 8
# Y = 2
# ```

# Verification:

# 9567 + 1085 = 10652

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of a Constraint Satisfaction Algorithm for solving the Cryptarithmetic puzzle. The program systematically assigns digits to variables while satisfying uniqueness, arithmetic, and logical constraints. The CSP approach efficiently reduces invalid search states and produces the correct solution. This experiment highlights the importance of constraint-based reasoning and search techniques in Artificial Intelligence applications.
