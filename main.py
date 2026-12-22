from data import roommates
from functions import get_user_preferences, validate_input

while True:
    try:
        user = get_user_preferences()

        if validate_input(user):
            break

        print("Invalid input. Please try again.")

    except ValueError:
        print("Please enter a valid number.")

print("Your preferences were saved successfully!")