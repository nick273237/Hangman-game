import sys
import random
words = ["apple", "banana", "cherry", "grape", "orange", "lemon", "melon", "peach", "plum", "kiwi",
    "mango", "pear", "apricot", "fig", "guava", "papaya", "berry", "coconut", "date", "lime",
    "car", "train", "plane", "truck", "bicycle", "motorcycle", "bus", "subway", "scooter", "boat",
    "computer", "keyboard", "mouse", "monitor", "printer", "laptop", "tablet", "screen", "internet", "software",
    "python", "java", "coding", "program", "developer", "algorithm", "function", "variable", "loop", "debug",
    "school", "teacher", "student", "lesson", "homework", "exam", "subject", "science", "history", "math",
    "house", "kitchen", "bedroom", "bathroom", "window", "door", "garden", "garage", "roof", "floor",
    "music", "guitar", "piano", "drums", "violin", "singer", "song", "melody", "rhythm", "concert",
    "game", "puzzle", "challenge", "level", "score", "player", "winner", "loser", "strategy", "skill"]


word = random.choice(words)
guessed_letters = []

def display_word():
    for letter in word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()

def malicious_attempts(p):
    result = 5 - p
    if result > 1:
        print("Please follow rules!")
        print(f"{result} attempts remaining!")
    elif result == 1:
        print("Please follow rules!")
        print(f"{result} attempt remaining!")
    else:
        print("You have been banned!")
        sys.exit()

def attempts(q):
    result = 9 - q
    if result > 1:
        print(f"{result} attempts remaining!")
    elif result == 1:
        print(f"{result} attempt remaining!")
    else:
        print(f"OOPS! You lost! The word was: {word}")
        sys.exit()


display_word()

i = 0
malice_counter = 0
while True:
    if all(letter in guessed_letters for letter in word):
        print(f"You won! The word was: {word}")
        sys.exit()
    guess = input("Guess a letter! (1 to quit): ").strip().lower()
    if guess == "1":
        print("It was nice playing with you!")
        print(f"The correct word was: {word}")
        sys.exit()
    if guess in guessed_letters:
        print("Already guessed that!")
        attempts(malice_counter)
        malice_counter += 1
        continue
    if len(guess) != 1:
        print("Please enter only one letter!")
        attempts(malice_counter)
        malice_counter += 1
        continue
    if guess != "1":
        guessed_letters.append(guess)
        if guess in word:
            print("Correct")
            display_word()
        else:
            print("Wrong")
            attempts(i)
            i += 1
            display_word()
            continue







