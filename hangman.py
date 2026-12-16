import random

# Words available in the game
words = ["python", "computer", "programming", "developer", "keyboard"]

# Hangman stages (one body part added per incorrect guess)
hangman_stages = [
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

# Select a random word
secret_word = random.choice(words)

guessed_letters = []
max_attempts = 6
incorrect_guesses = 0

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")

while incorrect_guesses < max_attempts:

    # Display the current hangman figure
    print(hangman_stages[incorrect_guesses])

    # Display the hidden word
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    print("Word:", " ".join(display_word))
    print("Incorrect guesses:", incorrect_guesses, "/", max_attempts)
    print("Guessed letters:", ", ".join(guessed_letters))

    # Take user input
    guess = input("\nGuess a letter: ").lower().strip()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single alphabet letter!")
        continue

    # Check for repeated guesses
    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check whether the guess is correct
    if guess not in secret_word:
        incorrect_guesses += 1
        print("Incorrect guess!")
    else:
        print("Correct guess!")

    # Check for a win
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "_"

    if "_" not in display_word:
        print("\n" + hangman_stages[incorrect_guesses])
        print("Word:", " ".join(display_word))
        print("\nCONGRATULATIONS! YOU WON!")
        break

# Check for a loss
if incorrect_guesses == max_attempts:
    print(hangman_stages[max_attempts])
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
