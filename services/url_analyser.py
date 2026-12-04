def analyse_url(url):

    reasons = []

    if len(url) > 30:

        reasons.append(
            "Long URL detected"
        )

    if "-" in url:

        reasons.append(
            "Hyphen detected in URL"
        )

    suspicious_words = [

        "login",
        "verify",
        "secure",
        "account",
        "update",
        "password",
        "banking",
        "confirm"

    ]

    for word in suspicious_words:

        if word in url.lower():

            reasons.append(
                f"Suspicious keyword detected: {word}"
            )

    return reasons