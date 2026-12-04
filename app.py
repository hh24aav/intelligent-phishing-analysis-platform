from flask import Flask
from flask import render_template
from flask import request

from services.url_analyser import analyse_url
from services.risk_engine import calculate_risk
from services.email_analyser import analyse_email

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        url = request.form["url"]

        reasons = analyse_url(url)

        score, level = calculate_risk(reasons)

        colour = "green"

        if level == "MEDIUM":
            colour = "orange"

        elif level == "HIGH":
            colour = "red"

        result = f"""
        <h2>URL Analysis Result</h2>

        <p><strong>Risk Score:</strong> {score}/100</p>

        <p>
            <strong>Risk Level:</strong>
            <span style='color:{colour};font-weight:bold'>
                {level}
            </span>
        </p>

        <h3>Indicators Found</h3>

        <ul>
            {''.join([f'<li>{reason}</li>' for reason in reasons])}
        </ul>
        """

    return render_template(
        "index.html",
        result=result
    )


@app.route("/email", methods=["GET", "POST"])
def email():

    result = ""

    if request.method == "POST":

        email_text = request.form["email"]

        reasons, score = analyse_email(
            email_text
        )

        if score >= 60:
            level = "HIGH"

        elif score >= 30:
            level = "MEDIUM"

        else:
            level = "LOW"

        colour = "green"

        if level == "MEDIUM":
            colour = "orange"

        elif level == "HIGH":
            colour = "red"

        result = f"""
        <h2>Email Analysis Result</h2>

        <p><strong>Risk Score:</strong> {score}/100</p>

        <p>
            <strong>Risk Level:</strong>
            <span style='color:{colour};font-weight:bold'>
                {level}
            </span>
        </p>

        <h3>Indicators Found</h3>

        <ul>
            {''.join([f'<li>{reason}</li>' for reason in reasons])}
        </ul>
        """

    return render_template(
        "email_analysis.html",
        result=result
    )


@app.route("/history")
def history():

    return render_template(
        "history.html",
        history_rows=""
    )


@app.route("/website")
def website():

    return render_template(
        "website_analysis.html",
        result=""
    )


@app.route("/dashboard")
def dashboard():

    return render_template(
        "dashboard.html"
    )


if __name__ == "__main__":
    app.run(debug=True)