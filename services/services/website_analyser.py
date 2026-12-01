def analyse_website(url):

    reasons = []

    if "login" in url.lower():

        reasons.append(
            "Login-related keyword detected"
        )

    if "secure" in url.lower():

        reasons.append(
            "Secure keyword detected"
        )

    if len(url) > 40:

        reasons.append(
            "Excessive URL length"
        )

    return reasons
