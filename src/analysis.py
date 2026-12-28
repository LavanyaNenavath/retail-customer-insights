"""Prepare retail data, calculate business metrics, and export reproducible results."""
from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
FREQUENCY_DAYS = {
    "Weekly": 7, "Bi-Weekly": 14, "Fortnightly": 14, "Monthly": 30,
    "Quarterly": 90, "Every 3 Months": 90, "Annually": 365,
}

def clean_data(raw):
    """Use fixed age bands, flag imputed ratings, and verify redundant columns."""
    df = raw.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    df = df.rename(columns={"purchase_amount_(usd)": "purchase_amount"})
    if df["customer_id"].duplicated().any():
        raise ValueError("Customer IDs are not unique; investigate the grain.")
    if df["purchase_amount"].isna().any() or (df["purchase_amount"] < 0).any():
        raise ValueError("Invalid purchase amounts.")
    df["rating_imputed"] = df["review_rating"].isna().astype(int)
    df["review_rating"] = df["review_rating"].fillna(
        df.groupby("category")["review_rating"].transform("median")
    ).fillna(df["review_rating"].median())
    if not df["review_rating"].between(1, 5).all():
        raise ValueError("Invalid review rating.")
    df["age_group"] = pd.cut(
        df["age"], bins=[17, 29, 44, 59, 120],
        labels=["18–29", "30–44", "45–59", "60+"]
    ).astype(str)
    df["history_segment"] = pd.cut(
        df["previous_purchases"], bins=[-1, 5, 20, float("inf")],
        labels=["0–5 prior", "6–20 prior", "21+ prior"]
    ).astype(str)
    df["purchase_frequency_days"] = df["frequency_of_purchases"].map(FREQUENCY_DAYS)
    if df["purchase_frequency_days"].isna().any():
        raise ValueError("Unrecognized purchase frequency.")
    if df["discount_applied"].equals(df["promo_code_used"]):
        df = df.drop(columns="promo_code_used")
    df["discount_flag"] = df["discount_applied"].map({"Yes": 1, "No": 0})
    df["subscriber_flag"] = df["subscription_status"].map({"Yes": 1, "No": 0})
    if df.isna().any().any():
        raise ValueError("Unexpected missing values after cleaning.")
    return df

def summarize(df, groups):
    """Summarize purchase records; ratings exclude imputed values."""
    working = df.assign(observed_rating=df["review_rating"].where(df["rating_imputed"].eq(0)))
    result = working.groupby(groups, observed=True).agg(
        purchases=("customer_id", "size"),
        revenue_usd=("purchase_amount", "sum"),
        avg_purchase_usd=("purchase_amount", "mean"),
        discount_rate=("discount_flag", "mean"),
        subscriber_rate=("subscriber_flag", "mean"),
        avg_observed_rating=("observed_rating", "mean"),
        observed_ratings=("observed_rating", "count"),
    ).reset_index()
    for col in ["discount_rate", "subscriber_rate"]:
        result[col + "_pct"] = (100 * result.pop(col)).round(2)
    return result.round(2).sort_values("revenue_usd", ascending=False)

def metrics(df):
    return {
        "purchase_records": int(len(df)),
        "unique_customers": int(df["customer_id"].nunique()),
        "revenue_usd": int(df["purchase_amount"].sum()),
        "avg_purchase_usd": round(float(df["purchase_amount"].mean()), 2),
        "subscriber_rate_pct": round(float(df["subscriber_flag"].mean() * 100), 2),
        "discount_rate_pct": round(float(df["discount_flag"].mean() * 100), 2),
        "avg_observed_rating": round(float(df.loc[df.rating_imputed.eq(0), "review_rating"].mean()), 2),
        "ratings_imputed": int(df.rating_imputed.sum()),
    }

QUESTIONS = {
    "category_season": ["category", "season"],
    "discount_by_category": ["category", "discount_applied"],
    "subscription_by_history": ["history_segment", "subscription_status"],
    "location_performance": ["location"],
    "shipping_experience": ["shipping_type"],
    "age_category": ["age_group", "category"],
    "payment_preference": ["payment_method"],
    "category_performance": ["category"],
    "gender_comparison": ["gender"],
    "product_ratings": ["item_purchased"],
}

def main():
    raw = pd.read_csv(DATA / "customer_shopping_behavior.csv")
    df = clean_data(raw)
    REPORTS.mkdir(exist_ok=True)
    df.to_csv(DATA / "customer_clean.csv", index=False)
    for name, groups in QUESTIONS.items():
        summarize(df, groups).to_csv(REPORTS / f"{name}.csv", index=False)
    (REPORTS / "kpis.json").write_text(json.dumps(metrics(df), indent=2) + "\n")
    quality = {"raw_rows": len(raw), "raw_columns": len(raw.columns),
               "missing_values": raw.isna().sum().to_dict(),
               "exact_duplicate_rows": int(raw.duplicated().sum()),
               "duplicate_customer_ids": int(raw["Customer ID"].duplicated().sum()),
               "discount_equals_promo": bool(raw["Discount Applied"].equals(raw["Promo Code Used"]))}
    (REPORTS / "data_quality.json").write_text(json.dumps(quality, indent=2) + "\n")
    print(json.dumps(metrics(df), indent=2))

if __name__ == "__main__":
    main()
