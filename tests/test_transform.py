import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from extract import extract
from transform import transform


def test_clean_data_is_valid():
    clean, report = transform(extract())
    assert len(clean) >= 5000
    assert clean.isna().sum().sum() == 0
    assert (clean["passengers"] > 0).all()
    assert (clean["distance"] > 0).all()
    assert sum(report.values()) > 0
