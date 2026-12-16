"""Layihənin ümumi parametrləri."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_FILE = ROOT / "data" / "raw" / "taxis.csv"
CLEAN_FILE = ROOT / "data" / "processed" / "taxis_clean.csv"
FIG_DIR = ROOT / "outputs" / "figures"
RESULT_DIR = ROOT / "outputs" / "sql_results"

# Verilənlər bazasına qoşulma ünvanı mühit dəyişənindən oxunur
DB_URL = os.getenv("DB_URL", "postgresql+psycopg2://postgres:postgres@localhost:5432/taxi_db")

MAX_DURATION_MIN = 180
MAX_SPEED_MPH = 70  # komanda qərarı: konflikt 70 mph ilə həll edildi
