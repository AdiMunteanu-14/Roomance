from matching import calculate_match, explain_match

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

###########################################################################

def filter_candidates(user, roommates):
    """
    Receives user preferences and a list of roommates.
    Returns candidates who meet the mandatory requirements.
    Does not modify the original roommate list.
    """

    suitable_candidates = []

    for candidate in roommates:
        if user[0] == "Any" or candidate[2] == user[0]:
            if user[1] <= candidate[1] <= user[2]:
                if candidate[3] == user[3]:
                    if abs(candidate[4] - user[4]) <= 500:
                        if not candidate[7] or user[7] == "Yes":
                            if not candidate[8] or user[8] == "Yes":
                                suitable_candidates.append(candidate)

    return suitable_candidates
                     
##########################################################################
def get_score(item):
    return item[0]

def rank_candidates(user, candidates):
    """
    Receives user preferences and a list of filtered candidates.
    Returns candidates ranked by score from highest to lowest.
    Does not modify the original candidate list.
    """
    ranked = []
    for candidate in candidates:
        score = calculate_match(user,candidate)
        ranked.append([score, candidate])

    ranked.sort(key=get_score, reverse=True)

    return ranked

###########################################################################

def get_top_matches(ranked):
    """
    Receives a ranked list of candidates.
    Returns up to three candidates with their scores.
    Does not modify the original list.
    """
    return ranked[:3]

############################################################################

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

    

    #Tests for filter_candidates
    user =["Female",22,28,"Holon",3000,5,"Early","No","Yes","Rarely",2]
    Dana = ["Dana",23, "Female","Holon",3000,5,"Early",False,True, "Rarely",2]
    Noa = ["Noa",25, "Female","Holon",3000,5,"Early",True,True,"Rarely",2]
    assert filter_candidates(user, [Dana]) == [Dana]
    assert filter_candidates(user, [Noa]) == []
    assert filter_candidates(user,[]) == []

    #Tests for rank_candidates
    Maya = ["Maya",24, "Female","Holon",3000,2,"Late",False,False, "Often",5] 

    assert rank_candidates (user, [Maya, Dana]) == [[100,Dana], [0,Maya]]

    assert rank_candidates(user, [Dana]) == [[100, Dana]]

    assert rank_candidates(user, []) == []

    #Tests for get_top_matches
    ranked = [[100, Dana], [90, Noa], [80, Maya], [60,Dana]]
    assert get_top_matches (ranked) == ranked[:3]
    assert get_top_matches([[100, Dana]]) == [[100, Dana]]
    assert get_top_matches([]) == []

    # Tests for calculate_match

    Lior = ["Lior", 24, "Female", "Holon", 3000, 4,
            "Early", False, False, "Often", 5]

    assert calculate_match(user, Dana) == 100
    assert calculate_match(user, Lior) == 70
    assert calculate_match(user, Maya) == 0

        # Tests for explain_match

    assert explain_match(user, Dana) == [
        "Similar cleanliness level",
        "Similar sleeping habits",
        "Similar hosting frequency",
        "Similar noise level"
    ]

    assert explain_match(user, Lior) == [
        "Similar cleanliness level",
        "Similar sleeping habits",
        "Different hosting frequency",
        "Different noise level"
    ]

    assert explain_match(user, Maya) == [
        "Different cleanliness level",
        "Different sleeping habits",
        "Different hosting frequency",
        "Different noise level"
    ]
print("All tests passed!")