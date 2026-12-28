import random

WORDS = ["python", "laptop", "garden", "window", "planet"]
MAX_WRONG_GUESSES = 6


def show_word(word, guessed_letters):
    """Show guessed letters and blanks for letters not guessed yet."""
    return " ".join(
        letter if letter in guessed_letters else "_"
        for letter in word
    )


def play_game():
    secret_word = random.choice(WORDS)
    guessed_letters = set()
    wrong_guesses = 0

    print("Welcome to Hangman!")
    print(f"Guess the word one letter at a time. You have {MAX_WRONG_GUESSES} wrong guesses.")

    while wrong_guesses < MAX_WRONG_GUESSES:
        print("\nWord:", show_word(secret_word, guessed_letters))

        if guessed_letters:
            print("Letters guessed:", ", ".join(sorted(guessed_letters)))
        else:
            print("Letters guessed: none")

        guess = input("Enter one letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter one alphabet letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter. Try another one.")
            continue

        guessed_letters.add(guess)

        if guess in secret_word:
            print("Good guess!")
        else:
            wrong_guesses += 1
            remaining = MAX_WRONG_GUESSES - wrong_guesses
            print(f"That letter is not in the word. Wrong guesses left: {remaining}")

        if all(letter in guessed_letters for letter in secret_word):
            print("\nYou win! The word was:", secret_word)
            return

    print("\nGame over! The word was:", secret_word)


if __name__ == "__main__":
    play_game()