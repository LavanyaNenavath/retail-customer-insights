# Explain the project in a placement interview

This is a learning portfolio adaptation of Amlan Mohanty's open-source project. Be transparent about the upstream project and AI-assisted improvements, and use the notebook to practice before an interview.

## Suggested learning sequence

1. Open the new notebook; understand every cell and rerun it on your computer.
2. Explain rows, columns, missing values, duplicates, median imputation and why rating flags matter.
3. Open sql/business_questions.sql. Run one statement at a time; practice SELECT, GROUP BY, CASE, aggregate functions, CTEs, and window functions.
4. Open the dashboard and rebuild it with Power BI Desktop using powerbi/BUILD_GUIDE.md.
5. Recreate one SQL analysis using an Excel pivot table.
6. Add one personally chosen question (for example, how basket values differ by payment method and category), test your answer, and record it as your own contribution.

## Interview questions

- What is the grain? One purchase record per distinct customer in the supplied dataset; not a full transaction history.
- Why use a category median for missing review ratings? It is a robust typical value within a category. Flagging imputed ratings allows observed-only comparisons later.
- How is average purchase calculated? Sum purchase amounts / count purchase records.
- How is subscriber rate calculated? Subscribers / total records within the specified group.
- What did DENSE_RANK do? Ranked product revenue within a category and kept ties at the same rank.
- Why exclude imputed ratings from observed-review KPIs? Imputation creates estimated rather than actual opinions.
- What business insight mattered? Subscription and discounts are confounded, so a comparison alone cannot identify causal impact.
- How would you validate the Power BI report? Clear all slicers and reconcile each KPI against reports/kpis.json.
- What would you do next? Collect dates, costs, transaction history and customer feedback; validate representative sampling and test interventions.
