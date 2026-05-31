import random

best_score = None
games_played = 0
games_won = 0


def choose_difficulty():
    print("\n=== Difficulty Levels ===")
    print("1. Easy   (1-50, 10 chances)")
    print("2. Medium (1-100, 7 chances)")
    print("3. Hard   (1-500, 5 chances)")

    while True:
        choice = input("\nChoose difficulty (1-3): ")

        if choice == "1":
            return 50, 10
        elif choice == "2":
            return 100, 7
        elif choice == "3":
            return 500, 5
        else:
            print("Invalid choice. Try again.")


def play_game():
    global best_score
    global games_won

    max_num, chances = choose_difficulty()

    secret = random.randint(1, max_num)
    attempts = 0
    low = 1
    high = max_num

    print("\n========================")
    print("   NUMBER GUESSING GAME")
    print("========================")
    print(f"Guess a number between {low} and {high}")
    print(f"Available chances: {chances}")

    while attempts < chances:

        try:
            guess = int(
                input(
                    f"\nGuess [{low}-{high}] "
                    f"(Remaining: {chances - attempts}): "
                )
            )

        except ValueError:
            print("Please enter a valid number.")
            continue

        if guess < low or guess > high:
            print("Enter a number within the displayed range.")
            continue

        attempts += 1

        difference = abs(secret - guess)

        if guess == secret:
            games_won += 1

            score = (chances - attempts + 1) * 10

            print("\nCorrect!")
            print(f"The number was {secret}")
            print(f"Attempts used : {attempts}")
            print(f"Score         : {score}")

            if best_score is None or attempts < best_score:
                best_score = attempts
                print("New High Score!")

            return attempts

        elif guess < secret:
            low = max(low, guess + 1)
            print("Too low.")

        else:
            high = min(high, guess - 1)
            print("Too high.")

        # Hot / Cold Hints
        if difference <= 5:
            print("Hint: Very Hot")
        elif difference <= 10:
            print("Hint: Hot")
        elif difference <= 20:
            print("Hint: Warm")
        else:
            print("Hint: Cold")

    print("\nNo chances left.")
    print(f"The secret number was {secret}")

    return None


def show_statistics():
    print("\n========== Statistics ==========")
    print(f"Games Played : {games_played}")
    print(f"Games Won    : {games_won}")

    if games_played > 0:
        win_rate = (games_won / games_played) * 100
        print(f"Win Rate     : {win_rate:.2f}%")

    if best_score is not None:
        print(f"Best Score   : {best_score} attempts")
    else:
        print("Best Score   : N/A")

    print("================================")


while True:
    games_played += 1

    play_game()

    show_statistics()

    again = input("\nPlay again? (y/n): ").strip().lower()

    if again != "y":
        print("\nThank you for playing.")
        break
