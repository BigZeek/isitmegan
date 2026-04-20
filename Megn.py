# IsItMegan?

import pathlib
import random

WORDLIST = pathlib.Path("wordlist.txt").read_text().splitlines()
word = random.choice(WORDLIST).upper()

print(f"Welcome to IsItMegan? You have 6 guesses to find the correct 5-letter word. Good luck!")

print(f"The word is: {word}")  # For testing purposes, you can comment this out in the final version


for guess_num in range(1,7):
    guess = input(f"Guess {guess_num}: ").upper()
    #zip together guess, correct word, and feedback
    if guess == word:
        print("You guessed the word!")
        break

    correct_letters = {
        letter for letter, correct in zip(guess, word) if letter == correct
    }
    misplaced_letters = set(guess) & set(word) - correct_letters
    wrong_letters = set(guess) - set(word)

    print(f"Correct letters in correct position: {', '.join(correct_letters) if correct_letters else 'None'}")
    print(f"Misplaced letters: {', '.join(misplaced_letters) if misplaced_letters else 'None'}")
    print(f"Wrong letters: {', '.join(wrong_letters) if wrong_letters else 'None'}")
    
else:
    print(f"The word was {word}. Better luck next time!")