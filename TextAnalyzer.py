# Question 1 — Text Statistics Analyzer

# Create a program that analyzes a text file called article.txt.

# Your program should:

# Read the contents of the file.
# Count the total number of characters.
# Count the total number of words.
# Count the number of lines.
# Find the longest word.
# Ask the user for a word and count how many times it appears.
# The search should be case-insensitive.
# Custom Module Requirement

# Create a module called:

# text_tools.py

# Place your text-processing functions inside this module.

# For example, you could have functions for:

# count_words()
# count_characters()
# find_longest_word()
# search_word()

# Import text_tools into main.py.

# Exception Handling

# Handle:

# Missing article.txt.
# Empty search input.
# Any other appropriate errors

import text_tools as tt
try:
    filename = "article.txt"
    file = open(filename, "r")
    text = file.read()
    file.close


    print("Text Analyzer")
    print("-------------")
    print("characters:", tt.count_characters(text))
    print("Words:", tt.count_words(text))
    print("Lines:", tt.count_lines(text))
    print("Longest word:", tt.find_longest_word(text))

    search = input("Enter a word to search for: ")

    if search == "":
        print("Error: you must enter a word. ")
    else:
        result = tt.search_word(text, search)
        print("The word", search, "appears", result, "times")


except FileNotFoundError:
    print("Could not find file")
