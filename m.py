import random
while True:
    user_input = input("Press enter to roll dice or 'e' to quit: ")
    if user_input == "e":
        print("Thanks for playing, Goodbye!")
        break
    if user_input == "":
        print(f"The result is: {random.randint(1,6)}")
    else:
        print("Invalid input! Please press 'enter' key!\n")