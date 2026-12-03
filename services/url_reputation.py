def check_url_reputation(url):

    reputation_score = 100

    reasons = []

    suspicious_domains = [

        ".xyz",
        ".click",
        ".top",
        ".work"
    ]

    for domain in suspicious_domains:

        if domain in url.lower():

            reputation_score -= 25

            reasons.append(
                f"Suspicious domain detected: {domain}"
            )

    return reputation_score, reasons
