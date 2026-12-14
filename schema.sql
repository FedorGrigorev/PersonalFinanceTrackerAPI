CREATE TABLE users (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL
);

CREATE TABLE categories (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(id),
    name VARCHAR(100) NOT NULL,
    type VARCHAR(20) NOT NULL CHECK (type IN ('income', 'expense')),
    UNIQUE (user_id, name)
);

CREATE TABLE transactions (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    user_id INT NOT NULL REFERENCES users(id),
    category_id INT NOT NULL REFERENCES categories(id),
    amount NUMERIC(10, 2) NOT NULL CHECK (amount > 0),
    type VARCHAR(20) NOT NULL CHECK (type IN ('income', 'expense')),
    description TEXT,
    date DATE NOT NULL
);

INSERT INTO users (email, password_hash, created_at)
VALUES
    ('alice@mail.com', 'hash_alice_123', '2026-11-01 10:00:00'),
    ('bob@mail.com', 'hash_bob_456', '2026-11-02 12:30:00'),
    ('eva@mail.com', 'hash_eva_789', '2026-11-03 15:45:00');

INSERT INTO categories (user_id, name, type)
VALUES
    (1, 'Salary', 'income'),
    (1, 'Food', 'expense'),
    (2, 'Rent', 'expense');

INSERT INTO transactions (user_id, category_id, amount, type, description, date)
VALUES
    (1, 1, 2500.00, 'income', 'November salary', '2026-11-05'),
    (1, 2, 42.50, 'expense', 'Supermarket groceries', '2026-11-06'),
    (2, 3, 850.00, 'expense', 'Monthly apartment rent', '2026-11-07');

SELECT
    users.email,
    categories.name AS category,
    transactions.type,
    transactions.amount,
    transactions.date
FROM transactions
JOIN users ON transactions.user_id = users.id
JOIN categories ON transactions.category_id = categories.id
ORDER BY transactions.date;