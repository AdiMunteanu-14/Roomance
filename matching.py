def calculate_match(user, candidate):
    """
    Receives a user preferences list and a single candidate profile list.
    Calculates and returns a match score between 0 and 100 based on:
    cleanliness (40), sleep habits (30), hosting (20), and noise level (10).
    Does not modify the input lists.
    """
    score = 0

    # Cleanliness: 40 points if difference is at most 1
    if abs(user[5] - candidate[5]) <= 1:
        score += 40

    # Sleep habits: 30 points if exact match
    if user[6] == candidate[6]:
        score += 30

    # Hosting frequency: 20 points if exact match
    if user[9] == candidate[9]:
        score += 20

    # Noise level: 10 points if difference is at most 1
    if abs(user[10] - candidate[10]) <= 1:
        score += 10

    return score


def explain_match(user, candidate):
    """
    Receives user preferences and one valid, filtered candidate.
    Returns a list of four strings explaining compatibility.
    Does not modify either input list.
    """
    reasons = []

    if abs(user[5] - candidate[5]) <= 1:
        reasons.append("Similar cleanliness level")
    else:
        reasons.append("Different cleanliness level")

    if user[6] == candidate[6]:
        reasons.append("Similar sleeping habits")
    else:
        reasons.append("Different sleeping habits")

    if user[9] == candidate[9]:
        reasons.append("Similar hosting frequency")
    else:
        reasons.append("Different hosting frequency")

    if abs(user[10] - candidate[10]) <= 1:
        reasons.append("Similar noise level")
    else:
        reasons.append("Different noise level")

    return reasons