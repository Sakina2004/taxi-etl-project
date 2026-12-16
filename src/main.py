"""ETL prosesinin giriş nöqtəsi: python src/main.py"""
import logging

import pandas as pd

from config import CLEAN_FILE, RESULT_DIR, ROOT
from extract import extract
from load import load
from stats import describe
from transform import transform
from visualize import make_charts

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("etl")


def read_queries():
    text = (ROOT / "sql" / "analytics.sql").read_text(encoding="utf-8")
    blocks = text.split("-- name: ")[1:]
    return {b.split("\n", 1)[0].strip(): b.split("\n", 1)[1].strip().rstrip(";") for b in blocks}


def main():
    raw = extract()
    log.info("Extract: %d sətir", len(raw))

    clean, report = transform(raw)
    log.info("Transform: %d sətir qaldı; qaydalar: %s", len(clean), report)
    CLEAN_FILE.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(CLEAN_FILE, index=False)

    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    describe(clean).to_csv(RESULT_DIR / "statistics.csv")

    engine, count = load(clean)
    log.info("Load: PostgreSQL-də %d sətir", count)

    results = {}
    with engine.connect() as conn:
        for name, query in read_queries().items():
            results[name] = pd.read_sql(query, conn)
            results[name].to_csv(RESULT_DIR / f"{name}.csv", index=False)
            log.info("SQL: %s (%d sətir)", name, len(results[name]))

    make_charts(clean, results)
    log.info("ETL uğurla tamamlandı")


if __name__ == "__main__":
    main()
