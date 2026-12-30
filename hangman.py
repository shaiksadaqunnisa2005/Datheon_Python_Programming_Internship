
import random

# List of words
words = [
    "python",
    "computer",
    "programming",
    "developer",
    "science"
]

# ASCII Hangman stages
stages = [
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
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
       |   |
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
           |
           |
           |
           |
    =========
    """
]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = set()

# Maximum attempts
attempts = 6

print("=" * 35)
print("       WELCOME TO HANGMAN")
print("=" * 35)

# Main game loop
while attempts > 0:

    # Display the current word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    # Display hangman stage
    print(stages[attempts])
    print("Word:", display_word)
    print("Attempts remaining:", attempts)

    if guessed_letters:
        print("Guessed letters:", ", ".join(sorted(guessed_letters)))

    # Check winning condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        print("You guessed the word:", secret_word)
        break

    # Get user input
    guess = input("\nGuess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Invalid input! Enter only one alphabet.")
        continue

    # Check duplicate guess
    if guess in guessed_letters:
        print("You already guessed this letter!")
        continue

    # Store guessed letter
    guessed_letters.add(guess)

    # Check the guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")

else:
    print(stages[0])
    print("\nGame Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
