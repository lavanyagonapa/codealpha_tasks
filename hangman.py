
import random

def hangman():
    words = ["apple","mango","banana","guava","orange"]

    word = random.choice(words)

    guessed_letters = []
    attempts = 6

    print("\nWelcome to Hangman Game!")
    print("Guess the word one letter at a time.")
    print("You have 6 incorrect attempts.\n")

    while attempts > 0:

        display_word = ""

        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "

        print("Word:", display_word)

        if all(letter in guessed_letters for letter in word):
            print("\nCongratulations! You guessed the word.")
            break

        guess = input("\nEnter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabet.")
            continue

        if guess in guessed_letters:
            print("You already guessed this letter!")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Correct guess!")
        else:
            attempts -= 1
            print("Wrong guess!")
            print("Remaining attempts:", attempts)

    else:
        print("\nGame Over!")
        print("The correct word was:", word)


hangman()
