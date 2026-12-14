# Project (Personal Finance Tracker API)

## About

See [docs.md](docs.md) for the full list of routes and the database ER diagram.

Personal Finance Tracker API is a RESTful backend service designed for individuals who want to take control of their finances by tracking income and expenses. The application allows single users to manage personal budgets, organize spending into customizable categories, and generate detailed financial summaries. It securely stores user credentials, transaction details (amount, type, date, description), and category configurations in a PostgreSQL database using precise decimal arithmetic.

### Features

- **User Authentication & Accounts**: Secure registration and login using hashed passwords, with strict row-level authorization to isolate each user's financial data.
- **Transaction Management**: Full CRUD operations (create, read, update, delete) for income and expense entries.
- **Category Management**: Create and manage custom categories (e.g., Rent, Salary, Food, Transport) to keep transactions organized.
- **Filtering & Search**: Filter transactions by date range, type (income/expense), category, and monetary amount.
- **Financial Summaries & Reporting**: Generate period-based reports calculating total income, total expenses, net balance, and spending breakdown per category.

## How to run

### Locally

1. Create and activate a Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Start the Flask server:
   ```bash
   python app.py
   ```

4. Open the API in your browser or HTTP client at:
   `http://localhost:5000/`

### With Docker

1. Build the Docker image:
   ```bash
   docker build -t finance-tracker-api .
   ```

2. Run the Docker container:
   ```bash
   docker run -d -p 5000:5000 --name finance-api finance-tracker-api
   ```

3. Open the API in your browser or HTTP client at:
   `http://localhost:5000/`

## Run for development

To run the container with live code changes via a volume bind mount (Linux/macOS):

1. Build the Docker image:
   ```bash
   docker build -t finance-tracker-api .
   ```

2. Run the container with a volume mount:
   ```bash
   docker run -d -p 5000:5000 -v "$(pwd)":/app --name finance-api finance-tracker-api
   ```

3. Access the application at `http://localhost:5000/`.

## Testing and Linting

Run code style checking:
```bash
ruff check .
```

Run unit and integration tests:
```bash
pytest
```

## Docker Hub image

*A link to your image on Docker Hub (add it later).*

## Render.com link

*https://project-2026-fedorgrigorev.onrender.com*

## Routes

### System & Web UI
- `GET /` — Render the project overview web page (HTML + Bootstrap)
- `GET /health` — Service health check endpoint

### Authentication (Planned)
- `POST /auth/register` — Register a new user account
- `POST /auth/login` — Authenticate user and start session / issue token

### Transactions (Planned)
- `POST /transactions` — Create a new income or expense transaction
- `GET /transactions` — List and filter transactions (by date, type, category, amount)
- `PATCH /transactions/{id}` — Update an existing transaction
- `DELETE /transactions/{id}` — Delete a transaction

### Categories & Reports (Planned)
- `GET /categories` — List user categories
- `POST /categories` — Create a new category
- `GET /reports/summary` — Get income, expense, net balance, and category totals for a period

## Success Criteria

- Complete authentication workflow ensuring users can only access their own transactions and categories.
- Accurate financial calculations using decimal types (NUMERIC) without floating-point precision loss.
- Fully functional transaction filtering and category-wise spending summaries over given date ranges.
- Containerized environment running reliably via Docker with automated GitHub Actions CI checking linting and running tests.