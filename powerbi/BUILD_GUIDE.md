# Rebuild in Power BI Desktop

The PBIX in reference/ is the original author's unmodified dashboard. This portfolio includes an independently generated Python dashboard and a theme plus exact measures so you can reproduce the new design in Power BI Desktop on Windows.

1. Open Power BI Desktop and choose **Get data → Text/CSV**. Select `data/customer_clean.csv`, then Load. Rename the table `customer`.
2. Check types: customer_id and flags = whole number; purchase_amount = decimal number; review_rating = decimal number; text columns = text.
3. Choose View → Themes → Browse for themes and select `Lavanya_Retail_Theme.json`.
4. Add these measures using Modeling → New measure (one at a time).

```DAX
Revenue USD = SUM(customer[purchase_amount])
Purchase Records = COUNTROWS(customer)
Unique Customers = DISTINCTCOUNT(customer[customer_id])
Average Purchase = DIVIDE([Revenue USD], [Purchase Records])
Subscription Rate = DIVIDE(SUM(customer[subscriber_flag]), [Purchase Records])
Discount Rate = DIVIDE(SUM(customer[discount_flag]), [Purchase Records])
Observed Rating = CALCULATE(AVERAGE(customer[review_rating]), customer[rating_imputed] = 0)
```

Format Revenue and Average Purchase as USD; rates as percentages; observed rating to two decimal places.

5. Add four card visuals: Revenue USD, Purchase Records, Average Purchase, Subscription Rate.
6. Add horizontal bar charts for category (Revenue USD) and history_segment (Subscription Rate), a column chart by season (Revenue USD), and a bar chart by shipping_type (Observed Rating).
7. Add slicers for category, season and age_group. Apply filters across the visuals.
8. With all filters cleared, validate against reports/kpis.json: $233,081 revenue, 3,900 purchases, $59.76 average purchase and 27% subscribers.
9. Save your rebuilt file as `powerbi/Retail_Customer_Insights.pbix`. Replace the preview in the README with your own screenshot when ready.

Note: seasons are categories, not dated trends; review ratings are not dedicated shipping satisfaction scores. No margin/cost information is available. This guide and theme were created for the revised project but have not been opened or tested in Power BI Desktop.
