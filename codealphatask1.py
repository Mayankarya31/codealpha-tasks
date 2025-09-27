import random

def hangman():
    # List of 5 predefined words
    words = ['apple', 'beach', 'chair', 'dance', 'eagle']
    word = random.choice(words)
    word_letters = set(word)  # Letters in the chosen word
    guessed_letters = set()   # Letters guessed by the player
    incorrect_guesses = 0
    max_incorrect = 6

    print("Welcome to Hangman! You have 6 incorrect guesses to find the word.")

    # Game loop
    while incorrect_guesses < max_incorrect and word_letters:
        # Display current state of the word
        print("\nWord: ", end="")
        for letter in word:
            if letter in guessed_letters:
                print(letter, end=" ")
            else:
                print("_", end=" ")
        print(f"\nIncorrect guesses left: {max_incorrect - incorrect_guesses}")
        print(f"Guessed letters: {' '.join(sorted(guessed_letters))}")

        # Get player input
        guess = input("Guess a letter: ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
            continue

        # Check if letter was already guessed
        if guess in guessed_letters:
            print("You already guessed that letter. Try again.")
            continue

        # Add guess to guessed letters
        guessed_letters.add(guess)

        # Check if guess is in the word
        if guess in word_letters:
            word_letters.remove(guess)
            print("Good guess!")
        else:
            incorrect_guesses += 1
            print(f"'{guess}' is not in the word.")

    # Game over conditions
    if not word_letters:
        print(f"\nCongratulations! You guessed the word '{word}'!")
    else:
        print(f"\nGame Over! The word was '{word}'.")

# Start the game
if __name__ == "_main_":
    hangman()