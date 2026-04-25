# Hangman-game
A simple terminal-based word guessing game built with Python. The player tries to guess a hidden word one letter at a time before running out of attempts.

## How It Works
A random word is selected from a predefined list.
The player guesses one letter per turn.
Correct guesses reveal the letters in the word.
Wrong guesses reduce remaining attempts.
The game ends when:
The word is fully guessed (Win)
Attempts run out (Loss)
The player quits early 
## Features
Large built-in word list (fruits, transport, tech, etc...)
Tracks guessed letters
Limited attempts system
Anti-spam / rule enforcement system (extra penalty for repeated/invalid inputs)
## Game Rules
Only one letter per guess
Repeated guesses cost attempts
Invalid inputs also reduce attempts
You start with:
10 normal attempts
5 extra-rule attempts (anti-cheat system)
