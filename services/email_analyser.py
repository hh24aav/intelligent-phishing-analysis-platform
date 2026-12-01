def analyse_email(email_text):

    reasons = []

    suspicious_words = [
        "verify",
        "urgent",
        "password",
        "click here",
        "account suspended"
    ]

    for word in suspicious_words:

        if word in email_text.lower():

            reasons.append(
                f"Suspicious phrase: {word}"
            )

    return reasons
