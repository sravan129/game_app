import random


def play_game():
    secret_number = random.randint(1, 20)
    guesses_left = 6

    print("\nI am thinking of a number from 1 to 20.")
    print("Can you guess it? You have 6 tries!\n")

    while guesses_left > 0:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please type a whole number. Try again!")
            continue

        if guess < 1 or guess > 20:
            print("Choose a number between 1 and 20.")
            continue

        guesses_left -= 1

        if guess == secret_number:
            print("\nYou got it! Great job!")
            return

        if guess < secret_number:
            print("Too low! Try a bigger number.")
        else:
            print("Too high! Try a smaller number.")

        print(f"Guesses left: {guesses_left}\n")

    print(f"Nice try! The number was {secret_number}.")


def main():
    print("=" * 34)
    print("      WELCOME TO GUESS QUEST")
    print("=" * 34)

    while True:
        play_game()
        answer = input("\nPlay again? (yes/no): ").strip().lower()

        if answer not in ("yes", "y"):
            print("Thanks for playing. See you next time!")
            break


if __name__ == "__main__":
    main()
