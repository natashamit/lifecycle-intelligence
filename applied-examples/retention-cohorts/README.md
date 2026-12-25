# 30-day repeat purchase cohorts

## Business question

What proportion of first-time customers place another order within 30 days, and how does that rate vary by acquisition month?

## Measurement design

- First purchase: earliest observed order date for a customer.
- Cohort: calendar month of that first purchase.
- Eligible customer: at least 30 full days of observation as of the analysis date.
- Repeat customer: at least one subsequent order dated 1 to 30 days after the first purchase.
- Rate: repeat customers divided by eligible customers in a cohort.

The supplied synthetic sample assumes complete customer history and one row per order. Same-day orders are excluded from the repeat definition. A production implementation should explicitly handle order cancellations, identity resolution, time zones and incomplete history.

## Run

From this directory, with Python 3:

```sh
python run.py
```

No third-party packages are required. The runner loads synthetic transactions into an in-memory SQLite database, executes the SQL query and prints the results. It also checks the returned results against the known sample.

## Interpretation

The January cohort has a 50% repeat purchase rate (1 of 2 eligible customers). February has a 100% rate (1 of 1), while March is too recent for an eligible 30-day cohort as of March 20, 2026.

These deliberately small synthetic cohorts demonstrate the methodology only. They cannot establish that a campaign caused a change in retention.
