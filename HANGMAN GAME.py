import random
words = ["python", "java", "computer", "science", "programming"]
word = random.choice(words)
guessed = ["_"] * len(word)
attempts = 6
used_letters = []
print("Welcome to Hangman Game!")
while attempts > 0 and "_" in guessed:
    print("\nWord:", " ".join(guessed))
    print("Attempts left:", attempts)
    print("Used letters:", used_letters)
    guess = input("Enter a letter: ").lower()
    if guess in used_letters:
        print("Already guessed!")
        continue
    used_letters.append(guess)
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
        print("Correct guess!")
    else:
        attempts -= 1
        print("Wrong guess!")
if "_" not in guessed:
    print("\nYou Win! Word was:", word)
else:
    print("\nYou Lost! Word was:", word
