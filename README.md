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