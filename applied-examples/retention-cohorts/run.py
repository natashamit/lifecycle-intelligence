"""Demonstrate repeat purchase analysis with synthetic orders."""

import sqlite3
from pathlib import Path

AS_OF_DATE = "2026-03-20"
# One row per synthetic order. Customer C004 has insufficient follow-up.
ORDERS = [
    ("O001", "C001", "2026-01-01"),
    ("O002", "C001", "2026-01-31"),
    ("O003", "C002", "2026-01-10"),
    ("O004", "C002", "2026-02-11"),
    ("O005", "C003", "2026-02-01"),
    ("O006", "C003", "2026-02-15"),
    ("O007", "C004", "2026-03-10"),
    ("O008", "C004", "2026-03-15"),
    ("O009", "C002", "2026-01-10"),
    ("O010", "C005", "2026-03-25"),
]


def analyze():
    with sqlite3.connect(":memory:") as connection:
        connection.execute(
            "CREATE TABLE orders (order_id TEXT PRIMARY KEY, "
            "customer_id TEXT NOT NULL, order_date TEXT NOT NULL)"
        )
        connection.executemany("INSERT INTO orders VALUES (?, ?, ?)", ORDERS)
        query = Path(__file__).with_name("cohort_analysis.sql").read_text()
        return connection.execute(query, {"as_of_date": AS_OF_DATE}).fetchall()


if __name__ == "__main__":
    result = analyze()
    expected = [("2026-01", 2, 1, 50.0), ("2026-02", 1, 1, 100.0)]
    assert result == expected, f"Unexpected results: {result}"
    print("cohort | eligible | repeated | repeat_rate_pct")
    for row in result:
        print(" | ".join(map(str, row)))
