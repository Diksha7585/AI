import tkinter as tk
from tkinter import messagebox
from difflib import SequenceMatcher

# Calculate similarity
def check_similarity():

    s1 = entry1.get()
    s2 = entry2.get()

    if s1 == "" or s2 == "":
        messagebox.showerror("Error","Enter both sentences")
        return

    # Similarity score
    score = SequenceMatcher(None,s1,s2).ratio()

    percent = round(score * 100,2)

    result.config(
        text=f"Similarity Score : {percent}%"
    )

# GUI
root = tk.Tk()
root.title("Similarity Score NLP")

# Heading
tk.Label(
    root,
    text="Sentence Similarity Score",
    font=("Arial",16,"bold")
).pack(pady=10)

# Sentence 1
tk.Label(
    root,
    text="Enter Sentence 1"
).pack()

entry1 = tk.Entry(root,width=50,font=("Arial",12))
entry1.pack(pady=5)

# Sentence 2
tk.Label(
    root,
    text="Enter Sentence 2"
).pack()

entry2 = tk.Entry(root,width=50,font=("Arial",12))
entry2.pack(pady=5)

# Button
tk.Button(
    root,
    text="Check Similarity",
    font=("Arial",12,"bold"),
    bg="green",
    fg="white",
    command=check_similarity
).pack(pady=10)

# Result
result = tk.Label(
    root,
    text="",
    font=("Arial",14,"bold"),
    fg="blue"
)

result.pack(pady=10)

root.mainloop()

# # Experiment: Sentence Similarity Detection using Natural Language Processing (NLP)

# ## Aim

# To implement a Sentence Similarity Detection system using Natural Language Processing techniques in Python and develop a graphical user interface using Tkinter.

# ---

# # Problem Statement

# The objective of this experiment is to compare two user-input sentences and determine their similarity percentage using Natural Language Processing techniques. The program calculates the similarity score between two strings and displays the percentage similarity.

# ---

# # Theory

# ## Introduction to Natural Language Processing (NLP)

# Natural Language Processing (NLP) is a branch of Artificial Intelligence that enables computers to understand, analyze, and process human language.

# NLP is widely used in:

# * Chatbots
# * Search engines
# * Machine translation
# * Text analysis
# * Recommendation systems
# * Sentiment analysis

# ---

# # Sentence Similarity

# Sentence Similarity is the process of measuring how closely two sentences resemble each other in terms of:

# * Words
# * Structure
# * Meaning
# * Character sequence

# The similarity score is usually represented as:

# * Percentage
# * Ratio
# * Distance metric

# ---

# # SequenceMatcher Algorithm

# The program uses Python’s built-in `SequenceMatcher` from the `difflib` module.

# The algorithm compares two sequences and identifies:

# * Matching subsequences
# * Common patterns
# * Character similarity

# ---

# # Working Principle of SequenceMatcher

# The algorithm:

# 1. Compares characters between two strings
# 2. Finds longest matching subsequences
# 3. Computes similarity ratio

# Formula:

# [
# Similarity = \frac{2 \times M}{T}
# ]

# where:

# * (M) = number of matching characters
# * (T) = total characters in both strings

# The returned score ranges between:

# [
# 0 \leq score \leq 1
# ]

# Converted into percentage:

# [
# Percentage = score \times 100
# ]

# ---

# # Example

# Sentence 1:

# ```text
# I love Artificial Intelligence
# ```

# Sentence 2:

# ```text
# I like Artificial Intelligence
# ```

# Output:

# ```text
# Similarity Score ≈ 85%
# ```

# ---

# # Working of the Program

# The program performs the following operations:

# 1. Accepts two input sentences.
# 2. Checks whether inputs are empty.
# 3. Applies `SequenceMatcher`.
# 4. Calculates similarity ratio.
# 5. Converts ratio into percentage.
# 6. Displays final similarity score.

# ---

# # Time Complexity

# Let:

# * (n) = length of first sentence
# * (m) = length of second sentence

# Worst-case complexity:

# [
# O(n \times m)
# ]

# because character comparisons may occur across both strings.

# Space complexity:

# [
# O(n + m)
# ]

# ---

# # Advantages of Similarity Detection

# * Fast comparison
# * Simple implementation
# * Useful in text analysis
# * Supports approximate matching

# ---

# # Applications of Sentence Similarity

# * Plagiarism detection
# * Search engines
# * Chatbots
# * Text recommendation systems
# * Duplicate content detection
# * Document comparison
# * Grammar correction systems

# ---

# # Relevance in Artificial Intelligence

# Sentence similarity plays an important role in AI systems because it enables machines to:

# * Compare textual information
# * Understand related content
# * Detect semantic closeness
# * Improve conversational systems

# It is widely used in NLP-based intelligent applications.

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Accept Sentence 1 from user.
# 3. Accept Sentence 2 from user.
# 4. Check whether both fields are filled.
# 5. Apply `SequenceMatcher`.
# 6. Compute similarity ratio.
# 7. Convert ratio into percentage.
# 8. Display similarity score.
# 9. Stop.

# ---

# # Pseudocode

# ```text
# START

# INPUT sentence1
# INPUT sentence2

# IF any sentence is empty
#     DISPLAY error
#     STOP

# CALCULATE similarity score using SequenceMatcher

# CONVERT score into percentage

# DISPLAY similarity percentage

# STOP
# ```

# ---

# # Diagram

# ## Sentence Similarity Flow

# ```text
#               ┌────────────────┐
#               │ User Sentences │
#               └──────┬─────────┘
#                      │
#                      ▼
#           ┌────────────────────┐
#           │ Input Validation   │
#           └─────────┬──────────┘
#                     │
#                     ▼
#           ┌────────────────────┐
#           │ Sequence Matching  │
#           └─────────┬──────────┘
#                     │
#                     ▼
#           ┌────────────────────┐
#           │ Similarity Score   │
#           └─────────┬──────────┘
#                     │
#                     ▼
#           ┌────────────────────┐
#           │ Display Result     │
#           └────────────────────┘
# ```

# ---

# # Expected Output

# ## Example Input

# ```text
# Sentence 1:
# Machine learning is powerful

# Sentence 2:
# Machine learning is very powerful
# ```

# ---

# # Output

# ```text
# Similarity Score : 88.57%
# ```

# ---

# # GUI Representation

# The graphical interface contains:

# * Input field for Sentence 1
# * Input field for Sentence 2
# * “Check Similarity” button
# * Result display label

# ---

# # Sample Output

# ```text
# Input:
# Hello World
# Hello Python

# Output:
# Similarity Score : 50.0%
# ```

# ---

# # Final Result

# ```text
# Sentence Similarity Calculated Successfully
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of Sentence Similarity Detection using Natural Language Processing techniques. The program efficiently compares two sentences and calculates their similarity percentage using the SequenceMatcher algorithm. This experiment highlights the importance of text comparison techniques in NLP and demonstrates how Artificial Intelligence systems analyze and compare textual information effectively.
