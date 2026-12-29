from flask import Flask, render_template, request
from markupsafe import escape

from services.url_analyser import analyse_url
from services.risk_engine import calculate_risk
from services.email_analyser import analyse_email

from database.database_manager import (
    create_database,
    save_scan,
    get_scans
)


# Initialise Flask application
app = Flask(__name__)


# Initialise SQLite database
create_database()


# --------------------------------------------------
# Format analysis results
# --------------------------------------------------

def format_result(title, score, level, reasons):

    colours = {
        "LOW": "green",
        "MEDIUM": "orange",
        "HIGH": "red"
    }

    colour = colours.get(level, "black")

    if reasons:
        reasons_html = "".join(
            f"<li>{escape(reason)}</li>"
            for reason in reasons
        )
    else:
        reasons_html = "<li>No specific indicators detected.</li>"

    return f"""
    <h2>{escape(title)}</h2>

    <p>
        <strong>Risk Score:</strong>
        {score}/100
    </p>

    <p>
        <strong>Risk Level:</strong>
        <span style="color:{colour}; font-weight:bold">
            {escape(level)}
        </span>
    </p>

    <h3>Indicators Found</h3>

    <ul>
        {reasons_html}
    </ul>

    <p>
        <small>
            This is an indicative risk assessment.
            It does not guarantee that a URL or email
            is safe or malicious.
        </small>
    </p>
    """


# --------------------------------------------------
# Homepage - URL Analysis
# --------------------------------------------------

@app.route("/", methods=["GET", "POST"])
def home():

    result = ""

    if request.method == "POST":

        url = request.form.get("url", "").strip()

        if not url:
            result = "<p>Please enter a URL.</p>"

        else:

            reasons = analyse_url(url)

            score, level = calculate_risk(reasons)

            # Save analysis to SQLite
            save_scan(url, score, level)

            result = format_result(
                "URL Analysis Result",
                score,
                level,
                reasons
            )

    return render_template(
        "index.html",
        result=result
    )


# --------------------------------------------------
# Email Analysis
# --------------------------------------------------

@app.route("/email", methods=["GET", "POST"])
def email():

    result = ""

    if request.method == "POST":

        email_text = request.form.get("email", "").strip()

        if not email_text:
            result = "<p>Please enter email content.</p>"

        else:

            reasons, score = analyse_email(email_text)

            # Keep score between 0 and 100
            score = max(0, min(int(score), 100))

            if score >= 60:
                level = "HIGH"

            elif score >= 30:
                level = "MEDIUM"

            else:
                level = "LOW"

            result = format_result(
                "Email Analysis Result",
                score,
                level,
                reasons
            )

    return render_template(
        "email_analysis.html",
        result=result
    )


# --------------------------------------------------
# Scan History
# --------------------------------------------------

@app.route("/history")
def history():

    scans = get_scans()

    return render_template(
        "history.html",
        scans=scans
    )


# --------------------------------------------------
# Website Analysis
# --------------------------------------------------

@app.route("/website")
def website():

    return render_template(
        "website_analysis.html",
        result=""
    )


# --------------------------------------------------
# Security Dashboard
# --------------------------------------------------

@app.route("/dashboard")
def dashboard():

    scans = get_scans()

    statistics = {
        "total": len(scans),

        "high": sum(
            1 for scan in scans
            if scan[3] == "HIGH"
        ),

        "medium": sum(
            1 for scan in scans
            if scan[3] == "MEDIUM"
        ),

        "low": sum(
            1 for scan in scans
            if scan[3] == "LOW"
        )
    }

    return render_template(
        "dashboard.html",
        statistics=statistics
    )


# --------------------------------------------------
# Security Reports
# --------------------------------------------------

@app.route("/reports")
def reports():

    return render_template(
        "reports.html"
    )


# --------------------------------------------------
# Run Application
# --------------------------------------------------

if __name__ == "__main__":
    app.run(debug=True)