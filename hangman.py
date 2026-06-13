import random

# List of predefined words
words = ["python", "coding", "laptop", "gaming", "school"]

# Select a random word
word = random.choice(words)

# Variables
guessed_letters = []
wrong_guesses = 0
max_guesses = 6

print("🎮 Welcome to Hangman Game!")

while wrong_guesses < max_guesses:
    display_word = ""

    # Display guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check win condition
    if "_" not in display_word:
        print("🎉 Congratulations! You guessed the word:", word)
        break

    # Take user input
    guess = input("Enter a letter: ").lower()

    # Check if already guessed
    if guess in guessed_letters:
        print("⚠ You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("✅ Correct Guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")
        print("Attempts Left:", max_guesses - wrong_guesses)

# Game Over
if wrong_guesses == max_guesses:
    print("\n💀 Game Over!")
    print("The word was:", word)