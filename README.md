# NYC Taksi ETL layihəsi

Git vasitəsilə idarə olunan Data Engineering layihəsi: CSV → Pandas/NumPy → PostgreSQL → SQL analitika → qrafiklər.

## Dataset
`data/raw/taxis.csv`: 6433 qeyd, 14 sütun (New York taksi gedişləri, 2019).
Mənbə: https://github.com/mwaskom/seaborn-data (NYC TLC məlumatları əsasında).

## Quraşdırma
```bash
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
psql -U postgres -c "CREATE DATABASE taxi_db;"
export DB_URL="postgresql+psycopg2://postgres:PAROL@localhost:5432/taxi_db"
# Windows PowerShell: $env:DB_URL="postgresql+psycopg2://postgres:PAROL@localhost:5432/taxi_db"
python src/main.py
```
Diqqət: `sql/schema.sql` hər işə salınmada `fact_trips` və `dim_zone` cədvəllərini silib yenidən yaradır.

Test: `pip install pytest && python -m pytest`

## Struktur
| Qovluq | Məzmun |
|---|---|
| `src/` | extract, transform, stats, load, visualize, main |
| `sql/` | cədvəl sxemi və 5 analitik sorğu |
| `outputs/` | SQL nəticələri və qrafiklər |
| `tests/` | məlumat keyfiyyəti testi |
| `docs/` | yekun hesabat |

## ETL nəticəsi
6433 sətir oxundu, 156 yanlış sətir silindi, 6277 sətir PostgreSQL-ə yükləndi.

## Git iş axını
Branch-lar: `feature/transform`, `feature/analytics`, `feature/visualization`, `feature/speed-limit`.
`src/config.py` faylında `MAX_SPEED_MPH` üzrə merge conflict yaranıb və 70 mph seçilərək həll edilib.
