- `/ (GET)` - shows the home page with project overview and core features
- `/health (GET)` - returns JSON health status of the application
- `/transactions (GET)` - shows the html page with the list of all transactions
- `/transactions/add (GET)` - shows the html page with the form for adding a transaction
- `/transactions/add (POST)` - processes data from the form and creates a new transaction
- `/transactions/<id>/edit (GET)` - shows the html page with the form for editing an existing transaction
- `/transactions/<id>/edit (POST)` - validates and updates an existing transaction
- `/transactions/<id>/delete (POST)` - deletes an existing transaction and redirects to `/transactions`

Route 'Home' (`/`):

- Shows: project name, description, and core features
- Actions: navigate to transactions or add transaction pages
- Elements: navbar links and 'View Transactions' button

Route 'Health' (`/health`):

- Shows: JSON status object `{"status": "ok"}`
- Actions: none
- Elements: none

Route 'Transactions' (`/transactions`):

- Shows: list of all transactions (id, date, type, category, description, amount)
- Actions: open the add transaction form, open the edit form for a transaction, or delete a transaction
- Elements: navbar links, transactions table, 'Add Transaction' button, and 'Edit' / 'Delete' buttons per row

Route 'Add transaction' (`/transactions/add` GET):

- Shows: form for adding a transaction (type, amount, category, description, date)
- Actions: submit new transaction data
- Elements: type radio switcher, input fields for amount, category, description, date, and 'Save' button

Route 'Create transaction' (`/transactions/add` POST):

- Shows: redirects to `/transactions` on success, or re-renders form with error message (400) on invalid input
- Actions: validate fields and add new transaction
- Elements: error alert when validation fails

Route 'Edit transaction' (`/transactions/<id>/edit` GET):

- Shows: form pre-filled with the selected transaction's fields, or 404 if the transaction does not exist
- Actions: submit updated transaction data or cancel back to `/transactions`
- Elements: type radio switcher, pre-filled inputs for amount, category, description, date, 'Save' button, and 'Cancel' link

Route 'Update transaction' (`/transactions/<id>/edit` POST):

- Shows: redirects to `/transactions` on success, re-renders form with error message (400) on invalid input, or 404 if not found
- Actions: validate fields and update the existing transaction
- Elements: error alert when validation fails

Route 'Delete transaction' (`/transactions/<id>/delete` POST):

- Shows: redirects to `/transactions` after removing the transaction, or 404 if not found
- Actions: remove transaction from the list
- Elements: none
