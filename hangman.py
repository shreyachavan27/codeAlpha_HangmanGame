import random

words = ["Apple", "Mango", "Banana", "Grapes", "Orange"]
secret_word = random.choice(words).lower()
incorrect = 0
guessed_letters = []

while incorrect < 6:
    player = input("Enter your guess: ").lower()

    if len(player) != 1 or not player.isalpha():
        print("Enter a single letter.")
        continue
    if player in guessed_letters:
        print("Already guessed.")
        continue

    guessed_letters.append(player)

    if player in secret_word:
        print("Correct!")
    else:
        incorrect += 1
        print("Wrong! Chances left:", 6 - incorrect)

    for letter in secret_word:
        if letter in guessed_letters:
            print(letter, end=" ")
        else:
            print("_", end=" ")
    print()

    if all(letter in guessed_letters for letter in secret_word):
        print("You win!")
        break
else:
    print("You lost! The word was", secret_word)