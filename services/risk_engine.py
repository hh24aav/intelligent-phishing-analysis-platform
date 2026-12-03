def calculate_risk(reasons):

    score = 0

    for reason in reasons:

        score += 10

    if score > 100:

        score = 100

    return score
