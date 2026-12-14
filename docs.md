- `/ (GET)` - shows the home page with project overview and core features
- `/health (GET)` - returns JSON health status of the application
- `/transactions (GET)` - shows the html page with the list of all transactions
- `/transactions/add (GET)` - shows the html page with the form for adding a transaction
- `/transactions/add (POST)` - processes data from the form and creates a new transaction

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
- Actions: open the add transaction form
- Elements: navbar links, transactions table, and 'Add Transaction' button

Route 'Add transaction' (`/transactions/add` GET):

- Shows: form for adding a transaction (amount, type, category, description, date)
- Actions: submit new transaction data
- Elements: input fields for amount, type, category, description, date, and 'Save' button

Route 'Create transaction' (`/transactions/add` POST):

- Shows: redirects to `/transactions` on success, or re-renders form with error message (400) on invalid input
- Actions: validate fields and add new transaction
- Elements: error alert when validation fails