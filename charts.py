"""Matplotlib chart for the clinic (Group B)."""

from pathlib import Path

import matplotlib.pyplot as plt

DATA_DIR = Path(__file__).parent / "data"
CHART_FILE = DATA_DIR / "appointments_chart.png"


def appointments_chart(clinic, show=True):
    """Bar chart: number of active appointments per doctor."""
    data = clinic.active_appointments_per_doctor()
    if not data:
        raise ValueError("no doctors to plot - add a doctor first")

    names = [name for name, _ in data]
    counts = [count for _, count in data]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    bars = ax.bar(names, counts, color="#4C9BE8", edgecolor="#1F4E79")

    ax.set_title("Active appointments per doctor")
    ax.set_xlabel("Doctor")
    ax.set_ylabel("Number of active appointments")
    ax.set_ylim(0, max(counts) + 1 if max(counts) else 1)
    ax.grid(axis="y", linestyle="--", alpha=0.4)

    for bar, count in zip(bars, counts):
        ax.text(
            bar.get_x() + bar.get_width() / 2, count + 0.05,
            str(count), ha="center", va="bottom",
        )

    fig.tight_layout()
    DATA_DIR.mkdir(exist_ok=True)
    fig.savefig(CHART_FILE, dpi=120)

    if show:
        try:
            plt.show()
        except Exception:
            pass                     # headless terminal: the PNG is enough
    plt.close(fig)
    return CHART_FILE
