import datetime
from flask import Flask, jsonify, redirect, render_template, request

app = Flask(__name__)

categories = ["Salary", "Food", "Rent", "Transport"]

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


def find_transaction(tx_id):
    for tx in transactions:
        if tx["id"] == tx_id:
            return tx
    return None


def validate_transaction_form(form):
    amount_raw = form.get("amount", "").strip()
    tx_type = form.get("type", "").strip()
    category_mode = form.get("category_mode", "existing").strip()
    description = form.get("description", "").strip()
    date = form.get("date", "").strip()

    amount = validate_amount(amount_raw)

    if category_mode == "new":
        new_category_raw = form.get("new_category", "").strip()
        category = validate_category_name(new_category_raw)
        if any(cat.lower() == category.lower() for cat in categories):
            raise ValueError("Category already exists.")
        is_new_category = True
    elif category_mode == "existing":
        selected_category = form.get("category", "").strip()
        category = validate_category_name(selected_category)
        if category not in categories:
            raise ValueError("Selected category does not exist.")
        is_new_category = False
    else:
        raise ValueError("Invalid category selection mode.")

    if tx_type not in ("income", "expense"):
        raise ValueError("Type must be income or expense.")

    try:
        datetime.date.fromisoformat(date)
    except ValueError:
        raise ValueError("Date must be a valid date in YYYY-MM-DD format.")

    return (
        {
            "amount": amount,
            "type": tx_type,
            "category": category,
            "description": description,
            "date": date,
        },
        is_new_category,
    )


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
    return render_template(
        "add_transaction.html", form={}, categories=categories
    )


@app.route("/transactions/add", methods=["POST"])
def add_transaction():
    try:
        data, is_new_category = validate_transaction_form(request.form)
    except ValueError as err:
        return (
            render_template(
                "add_transaction.html",
                error=str(err),
                form=request.form,
                categories=categories,
            ),
            400,
        )

    if is_new_category:
        categories.append(data["category"])

    next_id = max((tx["id"] for tx in transactions), default=0) + 1
    transactions.append({"id": next_id, **data})
    return redirect("/transactions")


@app.route("/transactions/<int:tx_id>/edit", methods=["GET"])
def edit_transaction_form(tx_id):
    tx = find_transaction(tx_id)
    if tx is None:
        return "Transaction not found", 404
    return render_template(
        "edit_transaction.html", tx=tx, form=tx, categories=categories
    )


@app.route("/transactions/<int:tx_id>/edit", methods=["POST"])
def edit_transaction(tx_id):
    tx = find_transaction(tx_id)
    if tx is None:
        return "Transaction not found", 404

    try:
        data, is_new_category = validate_transaction_form(request.form)
    except ValueError as err:
        return (
            render_template(
                "edit_transaction.html",
                tx=tx,
                error=str(err),
                form=request.form,
                categories=categories,
            ),
            400,
        )

    if is_new_category:
        categories.append(data["category"])

    tx.update(data)
    return redirect("/transactions")


@app.route("/transactions/<int:tx_id>/delete", methods=["POST"])
def delete_transaction(tx_id):
    tx = find_transaction(tx_id)
    if tx is None:
        return "Transaction not found", 404

    transactions.remove(tx)
    return redirect("/transactions")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
