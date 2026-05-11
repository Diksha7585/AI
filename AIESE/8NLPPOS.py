#Pip install NLTK 

import tkinter as tk
from tkinter import messagebox
import nltk

# Download required files
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

from nltk.tokenize import word_tokenize
from nltk.tag import pos_tag

# Convert tags into simple words
tag_names = {
    "NN":"Noun",
    "NNS":"Noun",
    "NNP":"Proper Noun",
    "VB":"Verb",
    "VBD":"Verb",
    "VBG":"Verb",
    "VBZ":"Verb",
    "JJ":"Adjective",
    "RB":"Adverb",
    "PRP":"Pronoun",
    "DT":"Determiner",
    "IN":"Preposition"
}

# POS Tagging Function
def tag_text():

    sentence = entry.get()

    if sentence == "":
        messagebox.showerror("Error","Enter sentence")
        return

    words = word_tokenize(sentence)

    tagged = pos_tag(words)

    output.delete("1.0",tk.END)

    for word,tag in tagged:

        simple = tag_names.get(tag,"Other")

        output.insert(
            tk.END,
            f"{word} ---> {simple}\n"
        )

# GUI
root = tk.Tk()
root.title("POS Tagging")

tk.Label(
    root,
    text="POS Tagging using NLP",
    font=("Arial",16,"bold")
).pack(pady=10)

entry = tk.Entry(root,width=50,font=("Arial",12))
entry.pack(pady=10)

tk.Button(
    root,
    text="Tag Sentence",
    bg="green",
    fg="white",
    font=("Arial",12,"bold"),
    command=tag_text
).pack(pady=10)

output = tk.Text(root,width=50,height=15,font=("Arial",12))
output.pack(pady=10)

root.mainloop()

# # Experiment: Part of Speech (POS) Tagging using Natural Language Processing (NLP)

# ## Aim

# To implement Part of Speech (POS) Tagging using Natural Language Processing techniques in Python with the help of the NLTK library and develop a graphical user interface using Tkinter.

# ---

# # Problem Statement

# The objective of this experiment is to identify and classify words in a sentence according to their grammatical roles such as noun, verb, adjective, pronoun, adverb, etc. The program uses Natural Language Processing techniques and the NLTK toolkit to perform automatic POS tagging on user-input sentences.

# ---

# # Theory

# ## Introduction to Natural Language Processing (NLP)

# Natural Language Processing (NLP) is a branch of Artificial Intelligence that enables computers to understand, process, and analyze human language.

# NLP combines:

# * Computational linguistics
# * Machine learning
# * Artificial intelligence
# * Text processing

# Applications of NLP include:

# * Chatbots
# * Machine translation
# * Speech recognition
# * Sentiment analysis
# * Text summarization
# * Grammar checking

# ---

# # Part of Speech (POS) Tagging

# POS Tagging is the process of assigning grammatical categories to words in a sentence.

# Each word is assigned a tag such as:

# * Noun
# * Verb
# * Adjective
# * Pronoun
# * Adverb
# * Determiner
# * Preposition

# ---

# # Example

# Sentence:

# ```text
# The boy is playing football.
# ```

# POS Tags:

# ```text
# The      → Determiner
# boy      → Noun
# is       → Verb
# playing  → Verb
# football → Noun
# ```

# ---

# # NLTK Library

# The program uses the **Natural Language Toolkit (NLTK)** library.

# NLTK provides:

# * Tokenization
# * POS Tagging
# * Parsing
# * Stemming
# * Lemmatization
# * Corpus processing

# ---

# # Tokenization

# Tokenization is the process of splitting a sentence into individual words or tokens.

# Example:

# ```text
# Input:
# "I love AI"

# Tokens:
# ["I", "love", "AI"]
# ```

# The function used:

# ```python
# word_tokenize(sentence)
# ```

# ---

# # POS Tagging Process

# The tagging process involves:

# 1. Reading input sentence
# 2. Tokenizing words
# 3. Assigning grammatical tags
# 4. Displaying categorized words

# The function used:

# ```python
# pos_tag(words)
# ```

# ---

# # Penn Treebank POS Tags

# The NLTK POS tagger uses Penn Treebank tags.

# Examples:

# | Tag | Meaning     |
# | --- | ----------- |
# | NN  | Noun        |
# | NNP | Proper Noun |
# | VB  | Verb        |
# | JJ  | Adjective   |
# | RB  | Adverb      |
# | PRP | Pronoun     |
# | DT  | Determiner  |
# | IN  | Preposition |

# ---

# # Working Principle

# The program performs the following operations:

# 1. Accepts sentence input from user
# 2. Tokenizes the sentence
# 3. Applies POS tagging
# 4. Converts complex tags into simple readable names
# 5. Displays tagged output

# ---

# # Time Complexity

# Let:

# * (n) = number of words in sentence

# ## Tokenization Complexity

# [
# O(n)
# ]

# ## POS Tagging Complexity

# [
# O(n)
# ]

# Overall complexity:

# [
# O(n)
# ]

# ---

# # Advantages of POS Tagging

# * Helps in sentence understanding
# * Improves text analysis
# * Essential for NLP applications
# * Enables grammatical interpretation

# ---

# # Applications of POS Tagging

# * Machine Translation
# * Chatbots
# * Voice Assistants
# * Grammar Checking
# * Search Engines
# * Text Analytics
# * Information Extraction
# * Sentiment Analysis

# ---

# # Relevance in Artificial Intelligence

# POS Tagging is a fundamental NLP task in Artificial Intelligence because it enables machines to:

# * Understand sentence structure
# * Analyze language syntax
# * Interpret semantic meaning
# * Process human communication effectively

# ---

# # Algorithm

# ## Step-by-Step Procedure

# 1. Start the program.
# 2. Import required libraries.
# 3. Download NLTK datasets.
# 4. Accept sentence input from user.
# 5. Tokenize the sentence into words.
# 6. Apply POS tagging using NLTK.
# 7. Convert tags into readable format.
# 8. Display tagged output.
# 9. End program.

# ---

# # Pseudocode

# ```text
# START

# IMPORT NLP libraries

# DOWNLOAD required datasets

# INPUT sentence

# IF sentence is empty
#     DISPLAY error
#     STOP

# TOKENIZE sentence into words

# APPLY POS tagging

# FOR each tagged word

#     CONVERT tag into readable form

#     DISPLAY word and tag

# END FOR

# STOP
# ```

# ---

# # Diagram

# ## NLP POS Tagging Flow

# ```text
#                 ┌──────────────┐
#                 │ User Input   │
#                 └──────┬───────┘
#                        │
#                        ▼
#              ┌─────────────────┐
#              │ Tokenization    │
#              └──────┬──────────┘
#                     │
#                     ▼
#              ┌─────────────────┐
#              │ POS Tagging     │
#              └──────┬──────────┘
#                     │
#                     ▼
#           ┌──────────────────────┐
#           │ Tag Classification   │
#           └──────┬───────────────┘
#                  │
#                  ▼
#           ┌──────────────────────┐
#           │ Display Output       │
#           └──────────────────────┘
# ```

# ---

# # Expected Output

# ## Input Sentence

# ```text
# The boy is playing football
# ```

# ---

# # Tagged Output

# ```text
# The ---> Determiner
# boy ---> Noun
# is ---> Verb
# playing ---> Verb
# football ---> Noun
# ```

# ---

# # GUI Representation

# The graphical interface contains:

# * Sentence input field
# * “Tag Sentence” button
# * Output display box
# * POS-tagged word list

# ---

# # Sample Output

# ```text
# Input:
# She sings beautifully

# Output:
# She ---> Pronoun
# sings ---> Verb
# beautifully ---> Adverb
# ```

# ---

# # Final Result

# ```text
# POS Tagging Completed Successfully
# ```

# ---

# # Conclusion

# The experiment successfully demonstrates the implementation of Part of Speech Tagging using Natural Language Processing techniques. The program efficiently tokenizes user-input sentences and identifies the grammatical role of each word using the NLTK toolkit. This experiment highlights the importance of POS tagging in NLP and demonstrates how Artificial Intelligence systems process and understand human language.
