def get_recommendations(risk_level):

    if risk_level == "HIGH":

        return [

            "Do not enter credentials.",

            "Avoid clicking links.",

            "Close the website immediately.",

            "Verify through official channels."
        ]

    elif risk_level == "MEDIUM":

        return [

            "Exercise caution.",

            "Verify the sender.",

            "Inspect the URL carefully."
        ]

    return [

        "No major indicators detected.",

        "Continue to remain vigilant."
    ]
