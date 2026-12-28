"""Built-in unittest checks for the supplied dataset and analysis."""
import sys
from pathlib import Path
import unittest
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from analysis import DATA, clean_data, metrics, summarize
from run_sql import run

class RetailTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = pd.read_csv(DATA / "customer_shopping_behavior.csv")
        cls.df = clean_data(cls.raw)

    def test_data_quality(self):
        self.assertEqual(self.raw.shape, (3900, 18))
        self.assertEqual(int(self.df.rating_imputed.sum()), 37)
        self.assertFalse(self.df.isna().any().any())
        self.assertTrue(self.df.customer_id.is_unique)
        self.assertNotIn("promo_code_used", self.df.columns)

    def test_metrics(self):
        self.assertEqual(metrics(self.df)["revenue_usd"], 233081)
        self.assertEqual(metrics(self.df)["subscriber_rate_pct"], 27.0)
        self.assertEqual(metrics(self.df)["discount_rate_pct"], 43.0)
        self.assertEqual(summarize(self.df, ["category"]).revenue_usd.sum(), 233081)

    def test_observed_ratings(self):
        self.assertEqual(summarize(self.df, ["category"]).observed_ratings.sum(), 3863)

    def test_sql(self):
        self.assertEqual(run(), 10)

if __name__ == "__main__":
    unittest.main()
