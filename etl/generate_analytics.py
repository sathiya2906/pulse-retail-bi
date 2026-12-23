"""Reproducible SaaS subscription analytics pipeline (1,200 synthetic invoices)
loading into SQLite and exporting JSON metrics for the static BI dashboard.
"""
import json
import random
import sqlite3
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parents[1] / "public"


def run(seed: int = 2026) -> dict:
    rng = random.Random(seed)
    conn = sqlite3.connect(":memory:")
    conn.executescript(
        """
        CREATE TABLE subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            month TEXT NOT NULL,
            plan TEXT NOT NULL,
            region TEXT NOT NULL,
            mrr_usd INTEGER NOT NULL,
            churned INTEGER NOT NULL
        );
        """
    )
    months = [f"2026-{m:02d}" for m in range(1, 13)]
    plans = [("Starter", 29), ("Pro", 79), ("Team", 199)]
    regions = ["India", "US", "Europe", "APAC"]
    rows = []
    for m_idx, m in enumerate(months):
        for _ in range(100):
            plan, price = rng.choices(plans, weights=[50, 35, 15])[0]
            region = rng.choices(regions, weights=[38, 28, 20, 14])[0]
            churn_prob = 0.09 if plan == "Starter" else (0.05 if plan == "Pro" else 0.03)
            churned = 1 if rng.random() < max(0.01, churn_prob - m_idx * 0.001) else 0
            rows.append((m, plan, region, price, churned))
    conn.executemany("INSERT INTO subscriptions(month, plan, region, mrr_usd, churned) VALUES (?,?,?,?,?)", rows)

    total_mrr, total_cnt, total_churn = conn.execute(
        "SELECT SUM(mrr_usd), COUNT(*), SUM(churned) FROM subscriptions"
    ).fetchone()
    monthly = [
        {"month": r[0], "mrr": r[1], "churn_rate": round(r[2] * 100.0 / r[3], 2)}
        for r in conn.execute("SELECT month, SUM(mrr_usd), SUM(churned), COUNT(*) FROM subscriptions GROUP BY month ORDER BY month")
    ]
    by_plan = [
        {"plan": r[0], "mrr": r[1], "count": r[2], "churn_rate": round(r[3] * 100.0 / r[2], 2)}
        for r in conn.execute("SELECT plan, SUM(mrr_usd), COUNT(*), SUM(churned) FROM subscriptions GROUP BY plan ORDER BY SUM(mrr_usd) DESC")
    ]
    by_region = [
        {"region": r[0], "mrr": r[1], "count": r[2]}
        for r in conn.execute("SELECT region, SUM(mrr_usd), COUNT(*) FROM subscriptions GROUP BY region ORDER BY SUM(mrr_usd) DESC")
    ]
    report = {
        "kpis": {
            "total_mrr": total_mrr,
            "invoices": total_cnt,
            "avg_arpu": round(total_mrr / total_cnt, 2),
            "churn_pct": round(total_churn * 100.0 / total_cnt, 2),
        },
        "monthly": monthly,
        "by_plan": by_plan,
        "by_region": by_region,
    }
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "data.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    return report


if __name__ == "__main__":
    print(json.dumps(run()["kpis"], indent=2))
