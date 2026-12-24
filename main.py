from data import roommates
from functions import get_user_preferences, validate_input
from functions import filter_candidates, rank_candidates, get_top_matches
from matching import explain_match
def find_roommate():
    while True:
        try:
            user = get_user_preferences()

            if validate_input(user):
                break

            print("Invalid input. Please try again.")

        except ValueError:
            print("Please enter a valid number.")

    filtered = filter_candidates(user, roommates)
    ranked = rank_candidates(user, filtered)
    top_matches = get_top_matches(ranked)

    print("Your preferences were saved successfully!")

    if not top_matches:
        print("No suitable roommates were found.")

    else:
        print("Your top matches:")

        for match in top_matches:
            score = match[0]
            candidate = match[1]

            print(candidate[0], "-", score, "%")
            reasons = explain_match(user, candidate)

            for reason in reasons:
                print("-", reason)

            print()

while True:
    print("==========================")
    print("   Welcome to Roomance!")
    print("==========================")
    print("1. Find a roommate")
    print("2. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        find_roommate()

    elif choice == "2":
        print("Thank you for using Roomance!")
        break

    else:
        print("Invalid choice. Please try again.")