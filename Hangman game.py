import random

words = ["apple", "tiger", "chair", "robot", "snake"]
word = random.choice(words)

guessed_letters = []
wrong_guesses = 0
max_attempts = 6

while wrong_guesses < max_attempts:
    display_word = ""

    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Guessed letters:", guessed_letters)
    print("Attempts left:", max_attempts - wrong_guesses)

    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

    if all(letter in guessed_letters for letter in word):
        print("\n🎉 You guessed the word:", word)
        break

if wrong_guesses == max_attempts:
    print("\n💀 You lost! The word was:", word)