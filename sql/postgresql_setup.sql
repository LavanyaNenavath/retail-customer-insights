-- Run using psql from the project root, connected to a database you own.
-- Creates a new customer table; existing tables are not overwritten.
CREATE TABLE customer (
    customer_id INTEGER PRIMARY KEY,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    item_purchased TEXT NOT NULL,
    category TEXT NOT NULL,
    purchase_amount NUMERIC(12,2) NOT NULL CHECK (purchase_amount >= 0),
    location TEXT NOT NULL,
    size TEXT NOT NULL,
    color TEXT NOT NULL,
    season TEXT NOT NULL,
    review_rating NUMERIC NOT NULL CHECK (review_rating BETWEEN 1 AND 5),
    subscription_status TEXT NOT NULL,
    shipping_type TEXT NOT NULL,
    discount_applied TEXT NOT NULL,
    previous_purchases INTEGER NOT NULL,
    payment_method TEXT NOT NULL,
    frequency_of_purchases TEXT NOT NULL,
    rating_imputed INTEGER NOT NULL CHECK (rating_imputed IN (0,1)),
    age_group TEXT NOT NULL,
    history_segment TEXT NOT NULL,
    purchase_frequency_days INTEGER NOT NULL,
    discount_flag INTEGER NOT NULL CHECK (discount_flag IN (0,1)),
    subscriber_flag INTEGER NOT NULL CHECK (subscriber_flag IN (0,1))
);
\copy customer FROM 'data/customer_clean.csv' WITH (FORMAT csv, HEADER true, ENCODING 'UTF8');
