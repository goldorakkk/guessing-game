import random

secret = random.randint(1, 100)
running = True


print("welcome to the guessing game, you will have to guess a number between 1 and 100 that the computer chose")
print('you will get hints according to the last guess you took (higher or lower)')

#checks if the input is a number
def guess_validation():
    global guess
    guess = input("\nyour guess: ")
    try:
        guess = int(guess)
    except ValueError:
        print("please enter a number")
        guess = int(input("\nyour guess: "))

#game loop
while running:
    guess_validation()
    if guess < secret:
        print("\ntoo low!")

    elif guess > secret:
        print('\ntoo high!')

    else:
        print("correct! you won!")

        choice = input("\ndo you want to play again? (y/n):")

        if choice.lower() == "n" or choice.lower() == "no":
            print("thanks for playing!")
            break

        elif choice.lower() == "y" or choice.lower() == "yes":
            print("restarting the game...")
            secret = random.randint(1, 100)

        else:
            print('please choose yes or no')