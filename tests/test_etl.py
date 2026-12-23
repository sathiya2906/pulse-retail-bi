from etl.generate_analytics import run


def test_pipeline_deterministic():
    r1 = run(seed=2026)
    r2 = run(seed=2026)
    assert r1 == r2
    assert r1["kpis"]["invoices"] == 1200
    assert len(r1["monthly"]) == 12
