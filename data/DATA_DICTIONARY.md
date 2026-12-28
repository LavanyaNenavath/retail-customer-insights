# Data dictionary

Raw input: customer_shopping_behavior.csv (3,900 rows, 18 columns). Cleaned output: customer_clean.csv (23 columns). No raw values are overwritten.

| Clean field | Description |
|---|---|
| customer_id | Unique source customer identifier |
| age, gender | Recorded demographics |
| item_purchased, category | Product description and group |
| purchase_amount | Recorded purchase amount in USD |
| location | US state |
| size, color | Product attributes |
| season | Seasonal category (no exact date) |
| review_rating | Rating on a five-point scale; missing values filled using category medians |
| subscription_status | Yes/No subscription |
| shipping_type | Recorded delivery method |
| discount_applied | Yes/No discount flag |
| previous_purchases | Number of reported prior purchases |
| payment_method | Payment type |
| frequency_of_purchases | Text label of reported buying frequency |
| rating_imputed | 1 if original rating missing, otherwise 0 |
| age_group | Fixed 18–29, 30–44, 45–59, 60+ bands |
| history_segment | 0–5, 6–20, 21+ previous purchases; not lifetime value or retention |
| purchase_frequency_days | Approximate frequency in days (weekly 7; fortnightly/bi-weekly 14; monthly 30; quarterly/every 3 months 90; annually 365) |
| discount_flag, subscriber_flag | Numeric 0/1 versions of source indicators |

Promo Code Used was omitted from the clean data because it matches Discount Applied on all 3,900 rows. The original CSV still contains both columns.
