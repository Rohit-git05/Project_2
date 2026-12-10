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





Output



PS C:\Users\dhank\OneDrive\Desktop\project2> python -u "c:\Users\dhank\OneDrive\Desktop\project2\Guess_number.py"

================================
 NUMBER GUESSING & WORD COUNTER
================================
1. Number Guessing Game
2. Word Counter
3. Exit
Enter your choice (1-3): 1

===== NUMBER GUESSING GAME =====
Guess a number between 1 and 100
Enter your guess: 50
Too high! Try a lower number.
Attempts left: 6
Enter your guess: 10
Too low! Try a higher number.
Attempts left: 5
Enter your guess: 30
Too high! Try a lower number.
Attempts left: 4
Enter your guess: 20
Too high! Try a lower number.
Attempts left: 3
Enter your guess: 14
Too low! Try a higher number.
Attempts left: 2
Enter your guess: 18
Too high! Try a lower number.
Attempts left: 1
Enter your guess: 15
Too low! Try a higher number.
Attempts left: 0

Game Over!
The correct number was: 17
Your Score: 0

================================
 NUMBER GUESSING & WORD COUNTER
================================
1. Number Guessing Game
2. Word Counter
3. Exit
Enter your choice (1-3): 2

===== WORD COUNTER =====
Enter text file name (sample.txt): sample.txt

Total Words: 21
Unique Words: 13

Word Frequency:
python : 4
is : 3
programming : 3
learn : 2
a : 1
popular : 1
language : 1
easy : 1
to : 1
with : 1
interesting : 1
helps : 1
beginners : 1

Most Frequent Word: python
Frequency: 4

================================
 NUMBER GUESSING & WORD COUNTER
================================
1. Number Guessing Game
2. Word Counter
3. Exit
Enter your choice (1-3): 3
Thank you for using the program!
PS C:\Users\dhank\OneDrive\Desktop\project2> python -u "c:\Users\dhank\OneDrive\Desktop\project2\Guess_number.py"