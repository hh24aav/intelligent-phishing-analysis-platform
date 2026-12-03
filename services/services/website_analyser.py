def analyse_website(url):

    reasons = []

    suspicious_words = [
        "login",
        "secure",
        "verify",
        "account",
        "update"
    ]

    for word in suspicious_words:

        if word in url.lower():

            reasons.append(
                f"Suspicious keyword detected: {word}"
            )

    if "-" in url:

        reasons.append(
            "Multiple hyphens detected"
        )

    if len(url) > 40:

        reasons.append(
            "Long URL detected"
        )

    return reasons
