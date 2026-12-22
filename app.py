import datetime
import logging
from decimal import Decimal

from flask import Flask, jsonify, redirect, render_template, request
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError, OperationalError
from sqlalchemy.orm import Session

from db import engine
from models import Category, Transaction, User

app = Flask(__name__)

DEFAULT_USER_EMAIL = "demo@mail.com"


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


def seed_data():
    try:
        with Session(engine) as session:
            existing_user = session.scalars(select(User)).first()
            if existing_user is not None:
                return

            user = User(
                email=DEFAULT_USER_EMAIL,
                password_hash="placeholder_hash",
                created_at=datetime.datetime.now(),
            )
            session.add(user)
            session.flush()

            salary = Category(user_id=user.id, name="Salary", type="income")
            food = Category(user_id=user.id, name="Food", type="expense")
            rent = Category(user_id=user.id, name="Rent", type="expense")
            transport = Category(user_id=user.id, name="Transport", type="expense")
            session.add_all([salary, food, rent, transport])
            session.flush()

            session.add_all(
                [
                    Transaction(
                        user_id=user.id,
                        category_id=salary.id,
                        amount=Decimal("2500.00"),
                        type="income",
                        description="Monthly salary",
                        date=datetime.date(2026, 12, 1),
                    ),
                    Transaction(
                        user_id=user.id,
                        category_id=food.id,
                        amount=Decimal("45.50"),
                        type="expense",
                        description="Groceries",
                        date=datetime.date(2026, 12, 5),
                    ),
                ]
            )
            session.commit()
    except OperationalError as err:
        logging.warning("Database unavailable during seed: %s", err)



def get_default_user(session):
    return session.scalars(select(User).order_by(User.id)).first()


def get_user_categories(session, user_id):
    return session.scalars(
        select(Category)
        .where(Category.user_id == user_id)
        .order_by(Category.name)
    ).all()


def parse_transaction_form(form):
    amount_raw = form.get("amount", "").strip()
    tx_type = form.get("type", "").strip()
    category_mode = form.get("category_mode", "existing").strip()
    description = form.get("description", "").strip()
    date_raw = form.get("date", "").strip()

    amount = Decimal(str(validate_amount(amount_raw)))

    if tx_type not in ("income", "expense"):
        raise ValueError("Type must be income or expense.")

    try:
        tx_date = datetime.date.fromisoformat(date_raw)
    except ValueError:
        raise ValueError("Date must be a valid date in YYYY-MM-DD format.")

    if category_mode == "new":
        new_category_name = validate_category_name(
            form.get("new_category", "")
        )
        category_id = None
    elif category_mode == "existing":
        raw_cat_id = form.get("category_id", "").strip()
        try:
            category_id = int(raw_cat_id)
        except ValueError:
            raise ValueError("Selected category does not exist.")
        new_category_name = None
    else:
        raise ValueError("Invalid category selection mode.")

    return {
        "amount": amount,
        "type": tx_type,
        "description": description or None,
        "date": tx_date,
        "category_mode": category_mode,
        "category_id": category_id,
        "new_category_name": new_category_name,
    }


def resolve_category(session, user_id, data, categories):
    if data["category_mode"] == "existing":
        category = session.get(Category, data["category_id"])
        if category is None or category.user_id != user_id:
            raise ValueError("Selected category does not exist.")
        return category

    if any(
        cat.name.lower() == data["new_category_name"].lower()
        for cat in categories
    ):
        raise ValueError("Category already exists.")

    category = Category(
        user_id=user_id,
        name=data["new_category_name"],
        type=data["type"],
    )
    session.add(category)
    session.flush()
    return category


seed_data()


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
    try:
        with Session(engine) as session:
            session.execute(select(1))
    except OperationalError:
        return jsonify({"status": "unavailable"}), 503
    return jsonify({"status": "ok"}), 200


@app.route("/transactions", methods=["GET"])
def list_transactions():
    with Session(engine) as session:
        transactions = session.scalars(
            select(Transaction).order_by(Transaction.id)
        ).all()
        return render_template("transactions.html", transactions=transactions)


@app.route("/transactions/add", methods=["GET"])
def add_transaction_form():
    with Session(engine) as session:
        user = get_default_user(session)
        categories = get_user_categories(session, user.id)
        return render_template(
            "add_transaction.html", form={}, categories=categories
        )


@app.route("/transactions/add", methods=["POST"])
def add_transaction():
    with Session(engine) as session:
        user = get_default_user(session)
        categories = get_user_categories(session, user.id)

        try:
            data = parse_transaction_form(request.form)
            category = resolve_category(session, user.id, data, categories)
            tx = Transaction(
                user_id=user.id,
                category_id=category.id,
                amount=data["amount"],
                type=data["type"],
                description=data["description"],
                date=data["date"],
            )
            session.add(tx)
            session.commit()
        except ValueError as err:
            session.rollback()
            return (
                render_template(
                    "add_transaction.html",
                    error=str(err),
                    form=request.form,
                    categories=categories,
                ),
                400,
            )
        except (IntegrityError, OperationalError):
            session.rollback()
            categories = get_user_categories(session, user.id)
            return (
                render_template(
                    "add_transaction.html",
                    error="Database error while saving transaction.",
                    form=request.form,
                    categories=categories,
                ),
                400,
            )

        return redirect("/transactions")


@app.route("/transactions/<int:tx_id>/edit", methods=["GET"])
def edit_transaction_form(tx_id):
    with Session(engine) as session:
        tx = session.get(Transaction, tx_id)
        if tx is None:
            return "Transaction not found", 404

        categories = get_user_categories(session, tx.user_id)
        form = {
            "amount": f"{tx.amount:.2f}",
            "type": tx.type,
            "category_mode": "existing",
            "category_id": str(tx.category_id),
            "description": tx.description or "",
            "date": tx.date.isoformat(),
        }
        return render_template(
            "edit_transaction.html", tx=tx, form=form, categories=categories
        )


@app.route("/transactions/<int:tx_id>/edit", methods=["POST"])
def edit_transaction(tx_id):
    with Session(engine) as session:
        tx = session.get(Transaction, tx_id)
        if tx is None:
            return "Transaction not found", 404

        categories = get_user_categories(session, tx.user_id)

        try:
            data = parse_transaction_form(request.form)
            category = resolve_category(session, tx.user_id, data, categories)
            tx.category_id = category.id
            tx.amount = data["amount"]
            tx.type = data["type"]
            tx.description = data["description"]
            tx.date = data["date"]
            session.commit()
        except ValueError as err:
            session.rollback()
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
        except (IntegrityError, OperationalError):
            session.rollback()
            categories = get_user_categories(session, tx.user_id)
            return (
                render_template(
                    "edit_transaction.html",
                    tx=tx,
                    error="Database error while updating transaction.",
                    form=request.form,
                    categories=categories,
                ),
                400,
            )

        return redirect("/transactions")


@app.route("/transactions/<int:tx_id>/delete", methods=["POST"])
def delete_transaction(tx_id):
    with Session(engine) as session:
        tx = session.get(Transaction, tx_id)
        if tx is None:
            return "Transaction not found", 404

        try:
            session.delete(tx)
            session.commit()
        except (IntegrityError, OperationalError):
            session.rollback()
            return "Database error while deleting transaction.", 400

        return redirect("/transactions")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
