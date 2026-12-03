def analyse_email(email_text):

    reasons = []

    score = 0

    suspicious_phrases = [
        "verify",
        "urgent",
        "click here",
        "password",
        "account suspended",
        "confirm",
        "login",
        "immediately",
        "security alert"
    ]

    for phrase in suspicious_phrases:

        if phrase in email_text.lower():

            reasons.append(
                f"Suspicious phrase detected: {phrase}"
            )

            score += 10

    return reasons, score
