import re

import httpx


BASE_URL = "http://localhost:5000"

def get_first_category_id():
    resp = httpx.get(f"{BASE_URL}/transactions/add")
    assert resp.status_code == 200
    match = re.search(r'<option value="(\d+)"', resp.text)
    assert match is not None
    return match.group(1)


def test_transactions_list():
    resp = httpx.get(f"{BASE_URL}/transactions")
    assert resp.status_code == 200
    assert "Transactions" in resp.text
    assert "Monthly salary" in resp.text


def test_add_transaction_and_appears_in_list():
    category_id = get_first_category_id()
    resp = httpx.post(
        f"{BASE_URL}/transactions/add",
        data={
            "type": "expense",
            "amount": "19.99",
            "category_mode": "existing",
            "category_id": category_id,
            "description": "Integration test coffee",
            "date": "2026-12-20",
        },
    )
    assert resp.status_code == 302
    assert resp.headers["location"].endswith("/transactions")

    list_resp = httpx.get(f"{BASE_URL}/transactions")
    assert list_resp.status_code == 200
    assert "Integration test coffee" in list_resp.text
    assert "19.99" in list_resp.text


def test_add_transaction_invalid_amount():
    category_id = get_first_category_id()
    resp = httpx.post(
        f"{BASE_URL}/transactions/add",
        data={
            "type": "expense",
            "amount": "abc",
            "category_mode": "existing",
            "category_id": category_id,
            "description": "Bad amount",
            "date": "2026-12-20",
        },
    )
    assert resp.status_code == 400
    assert "Amount must be a valid number." in resp.text


def test_add_transaction_invalid_date():
    category_id = get_first_category_id()
    resp = httpx.post(
        f"{BASE_URL}/transactions/add",
        data={
            "type": "expense",
            "amount": "10.00",
            "category_mode": "existing",
            "category_id": category_id,
            "description": "Bad date",
            "date": "not-a-date",
        },
    )
    assert resp.status_code == 400
    assert "Date must be a valid date in YYYY-MM-DD format." in resp.text


def test_add_transaction_missing_category():
    resp = httpx.post(
        f"{BASE_URL}/transactions/add",
        data={
            "type": "expense",
            "amount": "10.00",
            "category_mode": "existing",
            "category_id": "999999",
            "description": "Missing category",
            "date": "2026-12-20",
        },
    )
    assert resp.status_code == 400
    assert "Selected category does not exist." in resp.text


def test_edit_nonexistent_transaction():
    resp = httpx.get(f"{BASE_URL}/transactions/999999/edit")
    assert resp.status_code == 404
    assert "Transaction not found" in resp.text
