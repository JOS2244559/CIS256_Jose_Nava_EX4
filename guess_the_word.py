# Jose Nava
# CIS256 Fall 2025
# EX 4 (Guess)

# Importing random so Python can generate random word from predefined list

import random

# Predefined list of words

words = ["mesa", "python", "data", "analytics", "maricopa", "git"]

# Random word selection statement

word = random.choice(words)

# Print functions to welcome the player and to prompt the user to guess one letter at a time

print("Welcome to Jose's Guess the Word!")
print("Instructions: Guess the word, one letter at a time")
print("You get ten tries!")
print("Note: Use lowercase letters only")

# Variables for guesses and turns

guesses = ''
turns = 10

# While loop to meet requirements

while turns > 0:
    failed = 0
    for char in word:
        if char in guesses:
            print(char, end = " ")

        else:
            print("_")
            failed += 1

    if failed == 0:
        print("Nice!")
        print("The word is: ", word)
        break

    print()
    guess = input("guess a letter:")

    guesses += guess

    if guess not in word:

        turns -= 1
        print("NOPE")
        print ("You have", + turns, 'more guesses')

        if turns == 0:
            print("I am sorry, you lose.")
