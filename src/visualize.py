"""SQL nəticələri əsasında qrafiklər."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from config import FIG_DIR


def _save(fig, name):
    fig.tight_layout()
    fig.savefig(FIG_DIR / name, dpi=160)
    plt.close(fig)


def make_charts(df, results):
    FIG_DIR.mkdir(parents=True, exist_ok=True)

    b = results["borough_revenue"]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.bar(b["pickup_borough"], b["revenue"].astype(float))
    ax.set(title="Rayonlar üzrə gəlir", ylabel="USD")
    _save(fig, "borough_revenue.png")

    h = results["hourly_demand"]
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.plot(h["pickup_hour"], h["trips"], marker="o")
    ax.set(title="Saatlar üzrə sifariş sayı", xlabel="Saat", ylabel="Gediş sayı")
    _save(fig, "hourly_demand.png")

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.scatter(df["distance"], df["fare"], s=6, alpha=0.3)
    ax.set(title="Məsafə və tarif", xlabel="Məsafə (mil)", ylabel="Tarif (USD)")
    _save(fig, "distance_fare.png")

    p = results["payment_compare"]
    t = p[p["payment"] != "Unknown"].pivot(index="color", columns="payment", values="tip_pct").astype(float)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    t.plot(kind="bar", ax=ax, rot=0)
    ax.set(title="Ödəniş növünə görə qeydə alınan bəxşiş", xlabel="Taksi rəngi", ylabel="Tarifə nisbətən %")
    _save(fig, "tip_by_payment.png")
