import random

word_bank = [
    "python", "java", "kotlin", "javascript", "ruby", "swift", "go", "rust"
]

word = random.choice(word_bank)

guessedWord = ["_"] * len(word)

attempts = 10

while attempts > 0:
    print("\nCurrent word: " + ''.join(guessedWord))
    guess = input("Enter a letter: ").lower()
    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
        print("Correct guess!")
    else:
        attempts -= 1
        print(f"Wrong guess! Attempts left: {attempts}")
    if "_" not in guessedWord:
        print("\nCongratulations! You've guessed the word: " + word)
        break
    if attempts == 0 and "_" in guessedWord:
        print("\nGame Over! The word was: " + word)
