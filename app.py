from flask import Flask
from flask import render_template
from flask import request

from services.url_analyser import analyse_url
from services.risk_engine import calculate_risk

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
        <h2>Analysis Result</h2>

        <p><strong>Risk Score:</strong> {score}/100</p>

        <p>
            <strong>Risk Level:</strong>
            <span style="color:{colour}; font-weight:bold;">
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


if __name__ == "__main__":
    app.run(debug=True)