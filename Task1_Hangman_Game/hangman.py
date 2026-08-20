"""
Hangman Game
------------
A simple text-based Hangman game where the player guesses a word
one letter at a time.

Concepts used: random, while loop, if-else, strings, lists.
"""

import random

WORDS = ["python", "hangman", "internship", "keyboard", "developer"]
MAX_WRONG_GUESSES = 6

HANGMAN_STAGES = [
    """
       ------
       |    |
       |
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |    |
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    ---------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    ---------
    """,
]


def choose_word():
    return random.choice(WORDS)


def display_state(word, guessed_letters, wrong_guesses):
    print(HANGMAN_STAGES[wrong_guesses])
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "
    print("Word: " + display.strip())
    print("Wrong guesses left:", MAX_WRONG_GUESSES - wrong_guesses)
    print("Guessed letters:", ", ".join(sorted(guessed_letters)) if guessed_letters else "None")


def play_game():
    word = choose_word()
    guessed_letters = set()
    wrong_guesses = 0

    print("=" * 40)
    print("Welcome to Hangman!")
    print("Try to guess the word one letter at a time.")
    print("=" * 40)

    while wrong_guesses < MAX_WRONG_GUESSES:
        display_state(word, guessed_letters, wrong_guesses)

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word: " + word)
            break

        guess = input("\nGuess a letter: ").lower().strip()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.add(guess)

        if guess in word:
            print("Good guess!")
        else:
            wrong_guesses += 1
            print("Wrong guess!")

    else:
        print(HANGMAN_STAGES[wrong_guesses])
        print("\nGame over! You ran out of guesses.")
        print("The word was: " + word)


def main():
    play_again = "y"
    while play_again == "y":
        play_game()
        play_again = input("\nPlay again? (y/n): ").lower().strip()
    print("Thanks for playing Hangman!")


if __name__ == "__main__":
    main()
