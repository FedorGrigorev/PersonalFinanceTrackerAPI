# Project (Personal Finance Tracker API)

## About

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

## Success Criteria

- Complete authentication workflow ensuring users can only access their own transactions and categories.
- Accurate financial calculations using decimal types (NUMERIC) without floating-point precision loss.
- Fully functional transaction filtering and category-wise spending summaries over given date ranges.
- Containerized environment running reliably via Docker with automated GitHub Actions CI checking linting and running tests.