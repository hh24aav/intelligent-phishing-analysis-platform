from services.phishing_patterns import (
    URGENCY_PHRASES,
    CREDENTIAL_REQUESTS
)


def analyse_email(email_text):

    reasons = []

    score = 0

    content = email_text.lower()

    for phrase in URGENCY_PHRASES:

        if phrase in content:

            reasons.append(
                f"Urgency indicator: {phrase}"
            )

            score += 10

    for phrase in CREDENTIAL_REQUESTS:

        if phrase in content:

            reasons.append(
                f"Credential request: {phrase}"
            )

            score += 20

    return reasons, score
