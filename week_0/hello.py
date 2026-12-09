"""
CS50P - Week 0: Functions, Variables
Notes & Practice Code for GitHub Repository

Core Concepts:
- Function: An action or verb built into Python (like print() or input()) that performs a task.
- Argument: An input passed into a function inside parentheses that influences how it behaves.
- Assignment Operator (=): Assigns/copies a value from the right side into a variable on the left.
- Pseudocode: Writing out steps in plain language (often as comments) to plan a program before coding.
- Python official documentation : https://docs.python.org/
"""

# --- 1. Basic / Simple Examples (Commented Out) ---
# print("Hello, World")
# input("What's Your name? ")
# print("Hello welcome!")

# --- 2. Using Variables & User Input ---
# input() is a function that prompts the user and returns their typed text as a string.
# The '=' operator assigns that returned value into the 'name' variable.
#name = input("What's Your name? ")

# String concatenation (+): Joins strings together into a single argument.
# Note: You must include spaces manually (e.g., "Welcome! ").
#print("Welcome! " + name)

# Multiple arguments (,): Passes separate values to print(), which automatically adds a space between them.
#print("Hello,", name)

# print("Hello, \"Sujal\"") 
# \ - represents as an esc character 

# name2 = input("Enter your name2 ? ")
# name2 = name2.strip().title() 
# print(f"Hello, {name2}")

# name2 = name2.capitalize()
# print("capitalize method = ",name2)

# name3 = input("Enter your first and last name : ")
# first,last  = name3.split(" ")
# print("Hello",first)


# f - it tells the python that it's a special string
# strip() - Removes the white space from the string
# title() - is a method that can be used with strings (the str data type) to perform title-based capitalization 
# capitalize() - It capitalizes the first letter of every word 
# split() - Is a method in Python is a string function used to divide a string into multiple smaller substrings.