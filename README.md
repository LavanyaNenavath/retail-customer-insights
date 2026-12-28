# Retail Customer Insights | Python, SQL & Power BI

**Portfolio adaptation for Lavanya** — B.Tech CSE (Cyber Security), IIIT Kottayam, Class of 2027.

A reproducible retail analytics project exploring recorded purchase amounts, category and seasonal performance, customer purchase history, discount patterns, and review ratings. Built as a learning-oriented extension of an existing MIT-licensed project, with newly generated analysis, queries, data quality checks, visualizations, and documentation.

![Retail customer insights dashboard](reports/dashboard.png)

## Findings

| Metric | Result |
|---|---:|
| Unique customer records | 3,900 |
| Recorded purchase revenue | $233,081 |
| Average purchase amount | $59.76 |
| Subscribers | 27.0% |
| Discounted purchases | 43.0% |
| Average observed rating (out of 5) | 3.75 |

- Clothing contributes $104,264 (44.73%) of observed revenue.
- Subscription rates are higher among customers reporting 21+ prior purchases (28.26%) than those reporting 0–5 (22.41%).
- Every subscriber in this dataset is also a discount user, so discount and subscription effects cannot be isolated with a simple comparison.
- Montana has the highest total recorded state revenue ($5,784); the sample does not establish market size or demand outside these records.

Read the [business report](reports/INSIGHTS.md) for interpretation and limitations.

## Technology and workflow

**CSV → Python (pandas) → clean CSV → SQL (SQLite / PostgreSQL) → visualizations (Matplotlib / Power BI rebuild)**

| Folder | Contents |
|---|---|
| [data/](data/) | Unmodified raw CSV, generated clean CSV and data dictionary |
| [notebooks/](notebooks/) | Step-by-step notebook with saved outputs |
| [src/](src/) | Cleaning, metrics, SQL runner and dashboard generator |
| [sql/](sql/) | Ten business questions and optional PostgreSQL setup |
| [reports/](reports/) | Dashboard image, KPI and quality JSON, query CSVs, business report |
| [powerbi/](powerbi/) | Custom theme and detailed instructions to build a new Power BI report |
| [tests/](tests/) | Data and SQL smoke tests |

The original Power BI dashboard is retained locally for learning and is not included in the current repository files.

## Run locally

You need Python 3.10+ installed. Open this folder in VS Code, open a terminal, and run:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install -r requirements.txt
python src/analysis.py
python src/run_sql.py
python src/dashboard.py
python -m unittest discover -s tests -v
```

On macOS/Linux use `source .venv/bin/activate` instead of the Windows activation command. If Windows blocks activation, run each Python command with ` .\.venv\Scripts\python.exe ` instead.

The commands regenerate the CSV summaries and dashboard in the project folder. SQLite is built into Python, so the default SQL workflow does not require PostgreSQL installation or any credentials.

To explore visually, open [the notebook](notebooks/retail_customer_insights.ipynb), select the virtual environment's Python kernel and run the cells in order.

### Optional PostgreSQL

Install PostgreSQL and create an empty database named `retail_insights` in pgAdmin or psql. With psql on your PATH, run the following from the repository root after generating the cleaned CSV:

```bash
psql -U postgres -d retail_insights -v ON_ERROR_STOP=1 -f sql/postgresql_setup.sql
psql -U postgres -d retail_insights -v ON_ERROR_STOP=1 -f sql/business_questions.sql
```

Enter your local password only when prompted. The schema creates a new table; it does not overwrite an existing table. PostgreSQL deployment has not been tested in this environment. All ten queries have been executed against SQLite.

### Power BI

The new Python dashboard is included and reproducible. To build a matching interactive Power BI report, follow [the Power BI guide](powerbi/BUILD_GUIDE.md) and use the included custom theme. The original PBIX is retained in reference/ strictly as an upstream example; it has not been redesigned or tested in Power BI Desktop.

### Excel practice (optional)

Open the generated `data/customer_clean.csv` in Excel and Insert → PivotTable. Put Category in Rows, Season in Columns and Sum of purchase_amount in Values to reproduce question 1; compare with `reports/sql/q01.csv`. Add a slicer for age_group. No new Excel workbook is supplied.

## Data limitations

The 3,900 records contain one unique customer ID each. The dataset has no exact purchase dates, product costs, margins, quantities or acquisition channels. It is not a complete order history, and cannot support profit, growth over time, churn, retention or customer lifetime value estimates. Ratings have 37 missing values; observed-rating metrics exclude imputed scores. Demographic and subscription/discount associations may reflect how the dataset was constructed. Recommendations are exploratory, not proof of causality.

## Source & license

This is a customized learning project based on [Amlan Mohanty's Customer Shopping Behavior Analysis](https://github.com/amlanmohanty1/customer-trends-data-analysis-SQL-Python-PowerBI). The original MIT license and copyright notice are preserved in [LICENSE](LICENSE). The original CSV and clearly labeled reference PBIX are retained; the revised analysis code, notebook, SQL, report, dashboard and setup/test workflow were generated for Lavanya's portfolio with AI assistance.

The raw dataset is included as supplied by the upstream project. Its separate provenance and redistribution terms were not independently verified; review the upstream dataset source and terms before making this repository public. Learn and verify the implementation before representing it as your own work in interviews.
