#Pip install pyspellchecker
#Pip install textblob

import tkinter as tk
from tkinter import messagebox
from spellchecker import SpellChecker

# Create spell checker object
spell = SpellChecker()

# Spell check function
def check_spelling():

    word = entry.get().lower()

    if word == "":
        messagebox.showerror("Error","Enter a word")
        return

    # Find correct word
    correction = spell.correction(word)

    # Display result
    result.config(
        text=f"Correct Word : {correction}"
    )

# GUI
root = tk.Tk()
root.title("Spell Checker")

# Heading
tk.Label(
    root,
    text="Spell Checker using NLP",
    font=("Arial",16,"bold")
).pack(pady=10)

# Input box
entry = tk.Entry(root,width=40,font=("Arial",12))
entry.pack(pady=10)

# Button
tk.Button(
    root,
    text="Check Spelling",
    font=("Arial",12,"bold"),
    bg="green",
    fg="white",
    command=check_spelling
).pack(pady=10)

# Result label
result = tk.Label(
    root,
    text="",
    font=("Arial",14,"bold"),
    fg="blue"
)

result.pack(pady=10)

root.mainloop()

# # Experiment: Implement NLP Problem Statement – Spell Checker using Python

# ## Aim

# To implement a Spell Checker using Natural Language Processing (NLP) techniques in Python that identifies and corrects misspelled words using a dictionary-based approach.

# ---

# # Problem Statement

# Develop a Python-based Spell Checker application using Natural Language Processing concepts. The system should accept a word from the user, detect whether the word is misspelled, and provide the most probable correct spelling using a predefined English dictionary.

# ---

# # Theory

# Spell Checking is one of the fundamental applications of Natural Language Processing (NLP). It is used in text editors, search engines, messaging applications, and intelligent writing assistants to improve text quality and reduce typing errors.

# The given program uses the Python `SpellChecker` library, which is based on probabilistic language models and dictionary matching techniques.

# ## Working Principle

# The spell checker operates in the following manner:

# * The user enters a word through the graphical interface.
# * The input word is converted to lowercase for uniform comparison.
# * The SpellChecker object compares the word against a large English vocabulary dataset.
# * If the word is incorrect, candidate words are generated.
# * The most probable correction is selected using frequency-based probability.
# * The corrected word is displayed on the screen.

# ## NLP Concepts Used

# ### Token Validation

# The entered word is validated against a predefined corpus of English words.

# ### Candidate Generation

# Possible valid words similar to the input are generated using edit distance techniques.

# ### Probability-Based Selection

# The word with the highest probability of occurrence in the corpus is selected as the correction.

# ---

# # Algorithm

# 1. Start the program.
# 2. Import required modules:

#    * tkinter
#    * messagebox
#    * SpellChecker
# 3. Create a SpellChecker object.
# 4. Create the GUI window using Tkinter.
# 5. Accept a word input from the user.
# 6. When the button is clicked:

#    * Read the entered word.
#    * Convert it to lowercase.
#    * Check whether the input is empty.
#    * If empty, display an error message.
# 7. Use the `correction()` method to find the most probable correct word.
# 8. Display the corrected word on the GUI.
# 9. Stop the program.

# ---

# # Pseudocode

# ```text
# BEGIN

# IMPORT tkinter
# IMPORT messagebox
# IMPORT SpellChecker

# CREATE spell checker object

# FUNCTION check_spelling()
#     READ input word

#     IF input word is empty THEN
#         DISPLAY error message
#         RETURN
#     ENDIF

#     CONVERT word to lowercase

#     correction ← spell.correction(word)

#     DISPLAY corrected word
# END FUNCTION

# CREATE GUI window
# ADD label, text entry box, button, and result label
# ASSIGN button to check_spelling function

# RUN application loop

# END
# ```

# ---

# # Program Explanation

# ## Tkinter Module

# Tkinter is used to create the graphical user interface consisting of labels, buttons, input fields, and output display.

# ## SpellChecker Library

# The `SpellChecker` library provides dictionary-based spell correction capabilities.

# ### Important Method Used

# `spell.correction(word)`

# This method returns the most probable correct spelling for the entered word.

# ---

# # Time Complexity

# Let:

# * n = number of candidate words generated
# * m = length of the word

# ## Average Time Complexity

# O(n × m)

# The algorithm compares candidate words and computes similarity/edit operations.

# ## Space Complexity

# O(n)

# Additional memory is required to store candidate words and dictionary data.

# ---

# # Diagram

# ## System Flow Diagram

# ```text
# +----------------+
# | User Enters    |
# | Incorrect Word |
# +--------+-------+
#          |
#          v
# +----------------+
# | Input Validation|
# +--------+-------+
#          |
#          v
# +----------------+
# | SpellChecker   |
# | Dictionary     |
# | Matching       |
# +--------+-------+
#          |
#          v
# +----------------+
# | Generate Best  |
# | Correction     |
# +--------+-------+
#          |
#          v
# +----------------+
# | Display Result |
# +----------------+
# ```

# ---

# # Detailed Pseudocode

# ```text
# BEGIN

# IMPORT tkinter module
# IMPORT messagebox module
# IMPORT SpellChecker library

# CREATE spell checker object

# FUNCTION check_spelling()

#     READ word from input box

#     CONVERT word to lowercase

#     IF word is empty THEN
#         DISPLAY "Enter a word"
#         EXIT FUNCTION
#     ENDIF

#     correction ← spell.correction(word)

#     DISPLAY "Correct Word : " + correction

# END FUNCTION

# CREATE main application window
# SET window title as "Spell Checker"

# CREATE heading label
# CREATE text entry field
# CREATE button labeled "Check Spelling"
# LINK button with check_spelling function

# CREATE result label

# START GUI event loop

# END
# ```

# ---

# # Expected Output

# ## Sample Input

# ```text
# speling
# ```

# ## Sample Output

# ```text
# Correct Word : spelling
# ```

# ---

# # Applications

# * Word processors
# * Search engines
# * Chat applications
# * Grammar checking systems
# * Intelligent text editors
# * Email systems

# ---

# # Advantages

# * Easy to use GUI interface
# * Fast correction mechanism
# * Improves typing accuracy
# * Useful in NLP applications
# * Reduces human spelling errors

# ---

# # Limitations

# * Works mainly for dictionary-based words
# * Context-based correction is limited
# * Cannot always detect grammatical errors
# * Requires external library installation

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of a Spell Checker using Natural Language Processing techniques in Python. The application efficiently detects spelling mistakes and suggests the most probable correction using the SpellChecker library. This experiment highlights the practical use of NLP in intelligent text processing systems.
