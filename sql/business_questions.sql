-- Retail Customer Insights | Run after importing data/customer_clean.csv as customer.
-- Compatible with PostgreSQL and SQLite. All percentages use purchase-record denominators.

-- 1. Which category/season combinations earn the most?
SELECT category, season, COUNT(*) AS purchases, SUM(purchase_amount) AS revenue_usd,
       ROUND(AVG(CAST(purchase_amount AS NUMERIC)), 2) AS avg_purchase_usd
FROM customer GROUP BY category, season ORDER BY revenue_usd DESC, category, season;

-- 2. How does spending differ with vs. without discounts within each category?
SELECT category, discount_applied, COUNT(*) AS purchases,
       ROUND(AVG(CAST(purchase_amount AS NUMERIC)), 2) AS avg_purchase_usd,
       SUM(purchase_amount) AS revenue_usd
FROM customer GROUP BY category, discount_applied ORDER BY category, discount_applied;

-- 3. What is the subscription rate within each prior-purchase segment?
SELECT history_segment, COUNT(*) AS customers,
       SUM(subscriber_flag) AS subscribers,
       ROUND(100.0 * SUM(subscriber_flag) / COUNT(*), 2) AS subscriber_rate_pct
FROM customer GROUP BY history_segment ORDER BY subscriber_rate_pct DESC;

-- 4. Which states lead by revenue, and what are their average purchase amounts?
SELECT location, COUNT(*) AS purchases, SUM(purchase_amount) AS revenue_usd,
       ROUND(AVG(CAST(purchase_amount AS NUMERIC)), 2) AS avg_purchase_usd
FROM customer GROUP BY location ORDER BY revenue_usd DESC, location LIMIT 10;

-- 5. How do shipping types compare on spending and observed customer ratings?
SELECT shipping_type, COUNT(*) AS purchases,
       ROUND(AVG(CAST(purchase_amount AS NUMERIC)), 2) AS avg_purchase_usd,
       COUNT(CASE WHEN rating_imputed = 0 THEN review_rating END) AS observed_ratings,
       ROUND(AVG(CASE WHEN rating_imputed = 0 THEN CAST(review_rating AS NUMERIC) END), 2) AS avg_observed_rating
FROM customer GROUP BY shipping_type ORDER BY avg_observed_rating DESC, shipping_type;

-- 6. Which product category earns the most within each fixed age band?
WITH totals AS (
    SELECT age_group, category, SUM(purchase_amount) AS revenue_usd
    FROM customer GROUP BY age_group, category
), ranked AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY age_group ORDER BY revenue_usd DESC) AS revenue_rank
    FROM totals
)
SELECT age_group, category, revenue_usd, revenue_rank FROM ranked
WHERE revenue_rank = 1 ORDER BY age_group, category;

-- 7. Which payment methods are most common?
SELECT payment_method, COUNT(*) AS purchases,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM customer), 2) AS purchase_share_pct
FROM customer GROUP BY payment_method ORDER BY purchases DESC, payment_method;

-- 8. Does the dataset confound subscription, discount, and gender?
SELECT gender, subscription_status, discount_applied, COUNT(*) AS purchases,
       ROUND(AVG(CAST(purchase_amount AS NUMERIC)), 2) AS avg_purchase_usd
FROM customer GROUP BY gender, subscription_status, discount_applied
ORDER BY gender, subscription_status, discount_applied;

-- 9. Top category products by revenue, including ties.
WITH totals AS (
    SELECT category, item_purchased, COUNT(*) AS purchases, SUM(purchase_amount) AS revenue_usd
    FROM customer GROUP BY category, item_purchased
), ranked AS (
    SELECT *, DENSE_RANK() OVER (PARTITION BY category ORDER BY revenue_usd DESC) AS revenue_rank
    FROM totals
)
SELECT category, item_purchased, purchases, revenue_usd, revenue_rank
FROM ranked WHERE revenue_rank <= 3 ORDER BY category, revenue_rank, item_purchased;

-- 10. Share of total recorded revenue by category (window function).
SELECT category, SUM(purchase_amount) AS revenue_usd,
       ROUND(100.0 * SUM(purchase_amount) / SUM(SUM(purchase_amount)) OVER (), 2) AS revenue_share_pct
FROM customer GROUP BY category ORDER BY revenue_usd DESC;
