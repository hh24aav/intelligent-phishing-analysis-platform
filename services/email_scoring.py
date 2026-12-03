def calculate_email_score(

    urgency_count,
    credential_count

):

    score = (
        urgency_count * 10
        +
        credential_count * 20
    )

    if score > 100:

        score = 100

    return score
