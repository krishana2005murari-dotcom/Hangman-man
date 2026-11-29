import random

# Hangman Word Guessing Game

WORDS = [
    "python",
    "computer",
    "programming",
    "developer",
    "keyboard",
    "internet",
    "software",
    "technology",
    "student",
    "education"
]

HANGMAN_STAGES = [
    """
      +---+
      |   |
          |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
          |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
      |   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|   |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
          |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     /    |
          |
    =========
    """,
    """
      +---+
      |   |
      O   |
     /|\\  |
     / \\  |
          |
    =========
    """
]


def display_game(secret_word, guessed_letters, mistakes):

    print(HANGMAN_STAGES[mistakes])

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter.upper() + " "
        else:
            display_word += "_ "

    print("Word:", display_word)
    print("Guessed letters:", " ".join(sorted(guessed_letters)))
    print("Remaining attempts:", 6 - mistakes)


def play_hangman():

    secret_word = random.choice(WORDS)

    guessed_letters = set()
    mistakes = 0
    max_attempts = 6

    print("=" * 40)
    print("WELCOME TO HANGMAN WORD GUESSING GAME")
    print("=" * 40)

    print("Guess the hidden word letter by letter.")
    print("You have 6 incorrect attempts.")

    while mistakes < max_attempts:

        display_game(secret_word, guessed_letters, mistakes)

        guess = input("\nEnter a letter: ").strip().lower()

        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet letter.")
            continue

        # Check duplicate guesses
        if guess in guessed_letters:
            print("You already guessed this letter. Try another one.")
            continue

        guessed_letters.add(guess)

        # Check correct or incorrect guess
        if guess in secret_word:
            print("Correct guess!")

            # Check victory
            if all(letter in guessed_letters for letter in secret_word):
                print("\nCongratulations! You won!")
                print("The word was:", secret_word.upper())
                return

        else:
            mistakes += 1
            print("Wrong guess!")

    # Display final result
    display_game(secret_word, guessed_letters, mistakes)

    print("\nGAME OVER! You lost.")
    print("The correct word was:", secret_word.upper())


if __name__ == "__main__":
    play_hangman()
