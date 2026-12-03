from services.url_analyser import analyse_url
from services.risk_engine import calculate_risk
from services.classifier import classify_risk


def analyse_url_request(url):

    reasons = analyse_url(url)

    score = calculate_risk(reasons)

    risk_level = classify_risk(score)

    return {

        "score": score,

        "risk_level": risk_level,

        "reasons": reasons
    }
