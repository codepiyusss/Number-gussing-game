import random

def choose_difficulty():
    print("\nSelect Difficulty:")
    print("1. Easy   (1 - 50)")
    print("2. Medium (1 - 100)")
    print("3. Hard   (1 - 500)")

    while True:
        choice = input("\nEnter choice (1-3): ")

        if choice == "1":
            return 50
        elif choice == "2":
            return 100
        elif choice == "3":
            return 500
        else:
            print("Please enter a valid choice.")


def play_game():
    max_number = choose_difficulty()

    secret = random.randint(1, max_number)
    attempts = 0
    low, high = 1, max_number

    print("\nNumber Guessing Game")
    print(f"I've picked a number between 1 and {max_number}. Can you guess it?\n")

    while True:
        try:
            guess = int(input(f"Your guess [{low}-{high}]: "))
        except ValueError:
            print("Please enter a valid number.\n")
            continue

        if guess < 1 or guess > max_number:
            print(f"Please enter a number between 1 and {max_number}.\n")
            continue

        attempts += 1

        if guess == secret:
            print(f"\nCorrect! The number was {secret}.")
            print(f"You got it in {attempts} attempt{'s' if attempts > 1 else ''}!\n")
            break

        elif guess < secret:
            low = max(low, guess + 1)
            print("Too low! Try higher.\n")

        else:
            high = min(high, guess - 1)
            print("Too high! Try lower.\n")


while True:
    play_game()

    again = input("Play again? (y/n): ").strip().lower()

    if again != 'y':
        print("\nThanks for playing! Goodbye.\n")
        break
