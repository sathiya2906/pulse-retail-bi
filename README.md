# Pulse BI Analytics

A zero-dependency **Python + SQLite ETL pipeline** feeding a responsive **Nordic Slate** static BI dashboard over 1,200 reproducible synthetic SaaS invoices.

**Live Dashboard:** https://pulse-retail-bi.vercel.app

## Verified Pipeline Metrics (`seed=2026`)
- **Invoices Analyzed:** `1,200` (12 months × 100 invoices)
- **Cumulative MRR:** `$84,410`
- **Average Invoice ARPU:** `$70.34`
- **Overall Churn Rate:** `5.33%`

## ETL & Visualization Flowchart
```mermaid
flowchart TD
  A["Deterministic Synthetic Generator (seed=2026)"] --> B["In-Memory SQLite subscriptions Table"]
  B --> C["SQL KPI Aggregation (SUM MRR, COUNT, Churn %)"]
  B --> D["Monthly Trend GROUP BY month"]
  B --> E["Plan & Region Mix GROUP BY plan/region"]
  C --> F["Export public/data.json"]
  D --> F
  E --> F
  F --> G["Nordic Slate Static BI Dashboard (HTML/CSS/JS)"]
```

## Key Features
- **Zero External Chart Libraries:** Renders KPI cards, 12-month CSS MRR bars, plan mix, and regional tables using pure HTML/CSS/JS.
- **Deterministic Reproducibility:** Automated pytest suite asserts identical outputs across repeated ETL runs.
- **Static CDN Hosting:** Deploys directly from `public/` on Vercel Hobby with zero server overhead.

## Run & Test
```bash
python etl/generate_analytics.py
python -m pytest -v
```

## License
MIT License — Copyright (c) 2026 Sathiyapriya S.
