
import random
import re
from collections import Counter

# PART 1: NUMBER GUESSING GAME

def number_guessing_game():

    print("\n===== NUMBER GUESSING GAME =====")
    print("Guess a number between 1 and 100")

    secret_number = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    score = 100

    while attempts < max_attempts:

        try:
            guess = int(input("Enter your guess: "))

            if guess < 1 or guess > 100:
                print("Please enter a number between 1 and 100.")
                continue

            attempts += 1

            if guess == secret_number:
                points = max(10, score - (attempts - 1) * 10)

                print("\nCongratulations! Correct guess!")
                print("Attempts:", attempts)
                print("Your Score:", points)
                return

            elif guess < secret_number:
                print("Too low! Try a higher number.")

            else:
                print("Too high! Try a lower number.")

            print("Attempts left:", max_attempts - attempts)

        except ValueError:
            print("Invalid input! Enter a whole number.")

    print("\nGame Over!")
    print("The correct number was:", secret_number)
    print("Your Score: 0")

# PART 2: WORD COUNTER

def word_counter():

    print("\n===== WORD COUNTER =====")

    filename = input("Enter text file name (sample.txt): ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            text = file.read()

        words = re.findall(r"\b[\w']+\b", text.lower())

        total_words = len(words)
        word_frequency = Counter(words)

        print("\nTotal Words:", total_words)
        print("Unique Words:", len(word_frequency))

        print("\nWord Frequency:")

        for word, count in word_frequency.most_common():
            print(word, ":", count)

        if word_frequency:
            most_common = word_frequency.most_common(1)[0]
            print("\nMost Frequent Word:", most_common[0])
            print("Frequency:", most_common[1])
        else:
            print("No words found in the file.")

    except FileNotFoundError:
        print("File not found! Please check the file name.")

    except PermissionError:
        print("Permission denied! Cannot read this file.")

# MAIN MENU

def main():

    while True:

        print("\n================================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("================================")

        print("1. Number Guessing Game")
        print("2. Word Counter")
        print("3. Exit")

        choice = input("Enter your choice (1-3): ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            word_counter()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Select 1, 2 or 3.")

if __name__ == "__main__":
    main()