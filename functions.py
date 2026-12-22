def get_user_preferences():
    """
    Recives no parameters.
    Returns a list of the user's preferences.
    Does not modify the roommate database.
    """
    gender = input ("Enter preferred gender (Male,Female,Any):")
    min_age = int(input("Enter minimum age: "))
    max_age = int(input("Enter maximum age:"))
    city = input("Enter preferred city (Holon, Tel Aviv, Rishon LeZion):")
    budget = int(input("Enter monthly budget: "))
    cleanliness = int(input("Enter preferred cleanliness level (1-5): "))
    sleep = input("Enter preferred sleeping habits (Early/Late): ")
    smoking = input("Would you accept a smoking roommate? (Yes/No): ")
    pets = input("Would you accept a roommate with pets? (Yes/No): ")
    hosting = input("Enter preferred hosting frequency (Rarely/Often): ")
    noise = int(input("Enter preferred noise level (1-5): "))

    return [
        gender, min_age, max_age, city, budget,
        cleanliness, sleep, smoking, pets, hosting, noise
    ]
##########################################################################

def validate_input(user):
    """
    Receives a list of user prefrences.
    Returns True if the input is valid, False otherwise.
    Does not modify the data.
    """
    gender, min_age, max_age, city, budget, cleanliness, sleep, smoking, pets, hosting, noise = user

    if gender not in ["Male", "Female", "Any"]:
        return False
    if min_age < 18 or max_age < 18 or min_age > max_age:
        return False
    if city not in ["Holon", "Tel Aviv", "Rishon LeZion"]:
        return False
    if budget <= 0:
        return False
    if cleanliness < 1 or cleanliness > 5:
        return False
    if sleep not in ["Early", "Late"]:
        return False
    if smoking not in ["Yes", "No"]:
        return False
    if pets not in ["Yes", "No"]:
        return False
    if hosting not in ["Rarely", "Often"]:
        return False
    if noise < 1 or noise > 5:
        return False
    
    return True

##########################################################################

def run_tests ():
    """
    Receives no parameters.
    Runs tests for the system's functions.
    Returns nothing.
    Does not modify the roommate database.
    """
    # Test 1: Valid preferences
    assert validate_input(
        ["Female", 22, 28, "Holon", 3000, 5, "Early", "No", "Yes", "Rarely", 2]
    ) == True

    # Test 2: Invalid age range
    assert validate_input(
        ["Female", 30, 20, "Holon", 3000, 5, "Early", "No", "Yes", "Rarely", 2]
    ) == False

    # Test 3: Invalid gender
    assert validate_input(
        ["Invalid", 22, 28, "Holon", 3000, 5, "Early", "No", "Yes", "Rarely", 2]
    ) == False

    # Test 4: Invalid cleanliness level
    assert validate_input(
        ["Female", 22, 28, "Holon", 3000, 6, "Early", "No", "Yes", "Rarely", 2]
    ) == False

    # Test 5: Edge case - zero budget
    assert validate_input(
        ["Female", 22, 28, "Holon", 0, 5, "Early", "No", "Yes", "Rarely", 2]
    ) == False

    print("All tests passed!")