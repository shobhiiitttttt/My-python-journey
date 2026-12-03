
import random

print("=" * 40)
print("       NUMBER GUESSING GAME")
print("=" * 40)

name = input("Enter your name: ").strip()

if name == "":
    name = "Player"

print("\nWelcome,", name + "!")

score = 0
play_again = "yes"

for round_number in range(1, 6):

    print("\nROUND", round_number)

    print("\nChoose your difficulty:")
    print("1. Easy   (1-20, 7 attempts)")
    print("2. Medium (1-50, 7 attempts)")
    print("3. Hard   (1-100, 5 attempts)")

    difficulty = input("Enter 1, 2, or 3: ").strip()

    if difficulty == "1":
        max_number = 20
        max_attempts = 7
        level = "Easy"

    elif difficulty == "2":
        max_number = 50
        max_attempts = 7
        level = "Medium"

    elif difficulty == "3":
        max_number = 100
        max_attempts = 5
        level = "Hard"

    else:
        print("Invalid difficulty. Skipping this round.")
        continue

    secret_number = random.randint(1, max_number)

    print("\nI have selected a number between 1 and", max_number)
    print("You have", max_attempts, "attempts to guess it.")

    won = False
    attempts_used = 0

    for attempt in range(1, max_attempts + 1):

        guess = input("\nEnter your guess: ").strip()

        if not guess.isdigit():
            print("Please enter a valid whole number.")
            continue

        guess = int(guess)

        if guess < 1 or guess > max_number:
            print("Your guess must be between 1 and", max_number)
            continue

        attempts_used += 1

        if guess == secret_number:
            print("\nCongratulations,", name + "!")
            print("You guessed the correct number!")
            won = True

            points = (max_attempts - attempts_used + 1) * 10
            score += points

            print("You earned", points, "points!")
            break

        elif guess < secret_number:
            print("Too low! Try a higher number.")

        else:
            print("Too high! Try a lower number.")

        if abs(guess - secret_number) <= 2:
            print("You are very close!")

    if not won:
        print("\nGame over! The correct number was", secret_number)

    print("Your current score:", score)

    play_again = input("\nDo you want to continue? (yes/no): ").strip().lower()

    if play_again != "yes":
        print("\nThanks for playing!")
        break

print("\n" + "=" * 40)
print("GAME SUMMARY")
print("=" * 40)
print("Player:", name)
print("Final score:", score)
print("Thanks for playing the Number Guessing Game!")
