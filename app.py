from flask import Flask, jsonify, redirect, render_template, request

app = Flask(__name__)

transactions = [
    {
        "id": 1,
        "amount": 2500.00,
        "type": "income",
        "category": "Salary",
        "description": "Monthly salary",
        "date": "2026-12-01",
    },
    {
        "id": 2,
        "amount": 45.50,
        "type": "expense",
        "category": "Food",
        "description": "Groceries",
        "date": "2026-12-05",
    },
]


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
        "that lets users track income and expenses, organize transactions into "
        "categories, and analyze where their money goes."
    )
    return render_template(
        "index.html", project_name=project_name, description=description
    )


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/transactions", methods=["GET"])
def list_transactions():
    return render_template("transactions.html", transactions=transactions)


@app.route("/transactions/add", methods=["GET"])
def add_transaction_form():
    return render_template("add_transaction.html", form={})


@app.route("/transactions/add", methods=["POST"])
def add_transaction():
    amount_raw = request.form.get("amount", "").strip()
    tx_type = request.form.get("type", "").strip()
    category_raw = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    date = request.form.get("date", "").strip()

    try:
        amount = validate_amount(amount_raw)
        category = validate_category_name(category_raw)
    except ValueError as err:
        return (
            render_template(
                "add_transaction.html", error=str(err), form=request.form
            ),
            400,
        )

    if tx_type not in ("income", "expense"):
        return (
            render_template(
                "add_transaction.html",
                error="Type must be income or expense.",
                form=request.form,
            ),
            400,
        )

    if not date:
        return (
            render_template(
                "add_transaction.html",
                error="Date is required.",
                form=request.form,
            ),
            400,
        )

    next_id = max((tx["id"] for tx in transactions), default=0) + 1
    transactions.append(
        {
            "id": next_id,
            "amount": amount,
            "type": tx_type,
            "category": category,
            "description": description,
            "date": date,
        }
    )
    return redirect("/transactions")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)