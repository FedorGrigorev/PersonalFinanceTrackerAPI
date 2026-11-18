import logging
import os
from flask import Flask, jsonify, render_template, request

logging.basicConfig(
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
    format="%(levelname)s:%(name)s:%(message)s",
)
logger = logging.getLogger("app")

app = Flask(__name__)


def validate_amount(amount_val):
    try:
        val = float(amount_val)
    except (ValueError, TypeError):
        raise ValueError("Amount must be a valid number.")
    if val <= 0:
        raise ValueError("Amount must be greater than zero.")
    return round(val, 2)


def validate_category_name(name):
    if not name or not isinstance(name, str) or not name.strip():
        raise ValueError("Category name cannot be empty.")
    return name.strip()


@app.route("/", methods=["GET"])
def index():
    project_name = "Personal Finance Tracker API"
    description = (
        "A RESTful backend service built with Flask, PostgreSQL, and SQLAlchemy "
        "that lets users track income and expenses, organize transactions into categories, "
        "and analyze where their money goes."
    )
    logger.info(
        "Rendered index page for project=%r from client=%s",
        project_name,
        request.remote_addr,
    )
    return render_template(
        "index.html", project_name=project_name, description=description
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")), debug=True)