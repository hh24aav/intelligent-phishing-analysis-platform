def create_threat_report(

    score,
    risk_level,
    reasons

):

    return {

        "risk_score": score,

        "risk_level": risk_level,

        "findings": reasons
    }
