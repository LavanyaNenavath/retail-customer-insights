# Retail customer insights — business report

Portfolio adaptation for Lavanya. Based on the supplied customer shopping behavior CSV from Amlan Mohanty's MIT-licensed repository.

## Executive summary

The 3,900 recorded purchases total **$233,081**. Mean purchase amount is **$59.76**, 27% of records are subscribers and 43% used discounts. Clothing contributes the largest revenue share (44.73%). The relationships below are descriptive comparisons, not evidence of causal effects.

## Data quality and preparation

Raw: 3,900 rows × 18 fields; no exact duplicates or repeated IDs. 37 missing review ratings (0.95%) were filled with the relevant category median and flagged; rating comparisons use the 3,863 observed values only. The duplicate promo flag was removed from the cleaned data. Age and prior-purchase bands were created with fixed thresholds, and named purchase-frequency periods were translated into approximate days.

## Analysis and business recommendations

| Business question | Observed evidence | Suggested next step |
|---|---|---|
| Where is category demand strongest? | Clothing $104,264, accessories $74,200, footwear $36,093, outerwear $18,524. | Investigate product-level inventory and promotion needs in clothing first. Obtain margin and stock data before making allocation decisions. |
| Does demand change by season? | Clothing/Spring leads category-season groups at $27,692; overall fall leads seasonal revenue at about $60,000. | Test seasonal merchandising plans, but collect actual dates across multiple years before forecasting. |
| Is purchase history related to subscription? | 0–5 prior purchases: 95/424 subscribers (22.41%); 6–20: 297/1,137 (26.12%); 21+: 661/2,339 (28.26%). | Test a subscription campaign for early-stage customers with randomized comparison groups. |
| How does rating differ by shipping? | Standard observed average 3.82/5 vs store pickup 3.71/5. Express recorded average purchase $60.48 vs standard $58.46. | Investigate order feedback and delivery performance, rather than claiming that delivery method causes ratings. |
| Which locations have high sales? | Montana $5,784 across 96 purchases, Illinois $5,617 across 92. | Consider local tests; normalize by store coverage and population before targeting spending. |
| What does discount use indicate? | All 1,053 subscribers use discounts; no female records in this dataset use a discount or subscribe. | Audit sample construction and confounding; run randomized experiments before attributing sales effects to discounts. |

## What's new in this version?

Season/category comparisons, discount comparisons within category, denominator-correct subscription rates, regional performance, observed-only shipping ratings, age-band category ranking, payment shares, dataset confounding check, ranking queries and category revenue share. Additionally: data-quality audit, repeatable scripts, tests, new chart design and Power BI rebuild instructions.

## Limits

There is one row per customer, but that is not a full transaction history. No exact date, cost, margin, quantity, channel, or churn labels are available. Avoid claims about return on investment, profit, actual retention, lifetime value, discount causality, or year-over-year sales. Review rating measures overall recorded experience, not dedicated shipping satisfaction. The source presentation contained numerical claims inconsistent with the actual data; this report replaces those claims with computed results.

## Reproduce

Run src/analysis.py, src/run_sql.py and src/dashboard.py from the project root. The generated CSVs and dashboard correspond to these same computations.
