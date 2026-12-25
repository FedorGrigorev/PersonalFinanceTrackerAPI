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

The app uses SQLAlchemy 2.0 and reads `DATABASE_URL` from the environment (or a local `.env` file). On startup, it automatically creates the database tables (`users`, `categories`, `transactions`) and inserts initial sample data if the database is empty. If `DATABASE_URL` is not set, it falls back to SQLite (`sqlite:///app.db`).

### With Docker Compose

1. Copy `.env.example` to `.env` (and change `POSTGRES_PASSWORD` if desired):
   ```bash
   cp .env.example .env
   ```

2. Build and start PostgreSQL and the Flask app:
   ```bash
   docker compose up -d --build
   ```

3. Open the application in your browser at:
   `http://localhost:5000/`

4. Stop the containers:
   ```bash
   docker compose down
   ```
   *(Database data stay in the named volume `pgdata`. Use `docker compose down -v` only if you want to wipe the database.)*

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

3. Start a PostgreSQL container and create the database:
   ```bash
   docker run --name finance-pg -e POSTGRES_PASSWORD=secret -d -p 5433:5432 postgres:16
   sleep 3
   docker exec -it finance-pg psql -U postgres -c "CREATE DATABASE finance_db;"
   ```
   *(If `finance-pg` already exists and is stopped, run `docker start finance-pg` instead.)*

4. Ensure `.env` exists in the project root with (do not commit `.env`):
   ```text
   DATABASE_URL=postgresql+psycopg://postgres:secret@localhost:5433/finance_db
   ```
   *(Skip steps 3 and 4 to run with the default SQLite database `sqlite:///app.db`.)*

5. Start the Flask server:
   ```bash
   python app.py
   ```

6. Open the application in your browser or HTTP client at:
   `http://localhost:5000/`

### With Docker

Inside a container, `localhost` points to the container itself rather than your machine. To connect the Flask container to PostgreSQL without Compose, put both containers on a shared Docker network and use the PostgreSQL container name (`finance-pg`) with its internal port (`5432`).

1. Create a Docker network and start PostgreSQL on it:
   ```bash
   docker network create finance-net
   docker run --name finance-pg --network finance-net -e POSTGRES_PASSWORD=secret -d -p 5433:5432 postgres:16
   sleep 3
   docker exec -it finance-pg psql -U postgres -c "CREATE DATABASE finance_db;"
   ```

2. Build the Docker image:
   ```bash
   docker build -t finance-tracker-api .
   ```

3. Run the Flask container connected to PostgreSQL:
   ```bash
   docker run -d -p 5000:5000 --network finance-net -e DATABASE_URL=postgresql+psycopg://postgres:secret@finance-pg:5432/finance_db --name finance-api finance-tracker-api
   ```
   *(Quick SQLite option without PostgreSQL: `docker run -d -p 5000:5000 -e DATABASE_URL=sqlite:///app.db --name finance-api finance-tracker-api`.)*

4. Open the application in your browser or HTTP client at:
   `http://localhost:5000/`

## Run for development

To run the container with live code changes via a volume bind mount (Linux/macOS), make sure `finance-pg` is running and connected to `finance-net` as shown above:

1. Build the Docker image:
   ```bash
   docker build -t finance-tracker-api .
   ```

2. Run the container with a volume mount:
   ```bash
   docker run -d -p 5000:5000 --network finance-net -e DATABASE_URL=postgresql+psycopg://postgres:secret@finance-pg:5432/finance_db -v "$(pwd)":/app --name finance-api finance-tracker-api
   ```

3. Access the application at `http://localhost:5000/`.

To stop or restart the containers later:
```bash
docker stop finance-api finance-pg
docker start finance-pg finance-api
```

## Testing and Linting

Run code style checking:
```bash
ruff check .
```

Run unit tests (uses SQLite so it does not require PostgreSQL or a running server):
```bash
DATABASE_URL=sqlite:///app.db python -m pytest tests/test_unit.py -v
```

Run the full test suite (requires the app running at `http://localhost:5000/` with its database started):
```bash
python -m pytest tests -v
```

## Docker Hub image

*A link to your image on Docker Hub (add it later).*

## Render.com link

https://project-2026-fedorgrigorev.onrender.com

## Routes

### System & Web UI
- `GET /` — Render the project overview web page (HTML + Bootstrap)
- `GET /health` — Service health check endpoint (`200` if database is reachable, `503` if unavailable)
- `GET /transactions` — List all transactions
- `GET /transactions/add` — Display the form to add a new transaction
- `POST /transactions/add` — Validate and create a new transaction (supports selecting an existing category or creating a new one)
- `GET /transactions/<id>/edit` — Display the form to edit an existing transaction
- `POST /transactions/<id>/edit` — Validate and update an existing transaction
- `POST /transactions/<id>/delete` — Delete an existing transaction

### Authentication (Planned)
- `POST /auth/register` — Register a new user account
- `POST /auth/login` — Authenticate user and start session / issue token

### API Filtering & Categories/Reports (Planned)
- `GET /transactions` (API filtering) — Filter transactions by date, type, category, and amount
- `GET /categories` — List user categories
- `POST /categories` — Create a new category
- `GET /reports/summary` — Get income, expense, net balance, and category totals for a period

## Success Criteria

- Complete authentication workflow ensuring users can only access their own transactions and categories.
- Accurate financial calculations using decimal types (NUMERIC) without floating-point precision loss.
- Fully functional transaction filtering and category-wise spending summaries over given date ranges.
- Containerized environment running reliably via Docker with automated GitHub Actions CI checking linting and running tests.
