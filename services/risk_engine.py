def calculate_risk(reasons):

    score = 0

    for reason in reasons:

        score += 10

    if score > 100:

        score = 100

    if score >= 60:

        level = "HIGH"

    elif score >= 30:

        level = "MEDIUM"

    else:

        level = "LOW"

    return score, level