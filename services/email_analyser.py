def analyse_email(email_text):

    reasons = []

    suspicious_words = [
        "urgent",
        "verify",
        "password",
        "account suspended",
        "click here",
        "immediately",
        "confirm"
    ]

    for word in suspicious_words:

        if word in email_text.lower():

            reasons.append(
                f"Suspicious phrase detected: {word}"
            )

    return reasons
