WITH visible_orders AS (
    SELECT customer_id, order_date
    FROM orders
    WHERE order_date <= :as_of_date
),
first_orders AS (
    SELECT customer_id, MIN(order_date) AS first_order_date
    FROM visible_orders
    GROUP BY customer_id
),
eligible AS (
    SELECT customer_id, first_order_date,
           strftime('%Y-%m', first_order_date) AS cohort
    FROM first_orders
    WHERE date(first_order_date, '+30 days') <= :as_of_date
),
customer_outcomes AS (
    SELECT e.customer_id, e.cohort,
           CASE WHEN EXISTS (
               SELECT 1 FROM visible_orders v
               WHERE v.customer_id = e.customer_id
                 AND v.order_date > e.first_order_date
                 AND v.order_date <= date(e.first_order_date, '+30 days')
           ) THEN 1 ELSE 0 END AS repeated
    FROM eligible e
)
SELECT cohort,
       COUNT(*) AS eligible_customers,
       SUM(repeated) AS repeat_customers,
       ROUND(100.0 * SUM(repeated) / COUNT(*), 2) AS repeat_rate_pct
FROM customer_outcomes
GROUP BY cohort
ORDER BY cohort;
