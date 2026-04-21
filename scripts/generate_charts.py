import sqlite3
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import os

os.makedirs("static/img", exist_ok=True)

conn = sqlite3.connect("database.db")

def revenue_chart():
    df = pd.read_sql_query("""
        SELECT strftime('%Y-%m', o.order_date) as month, SUM(o.quantity * o.unit_price) as revenue
        FROM orders o WHERE o.status = 'Completed'
        GROUP BY month ORDER BY month
    """, conn)

    fig, ax = plt.subplots(figsize=(8, 4))
    fig.patch.set_facecolor("#0f1117")
    ax.set_facecolor("#0f1117")

    ax.fill_between(df["month"], df["revenue"], alpha=0.18, color="#00d4aa")
    ax.plot(df["month"], df["revenue"], color="#00d4aa", linewidth=2.5, marker="o", markersize=7)

    ax.set_title("Revenue Over Time", color="#e8e8e8", fontsize=13, pad=14)
    ax.tick_params(colors="#888888")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"€{x:,.0f}"))
    for spine in ax.spines.values():
        spine.set_edgecolor("#2a2a3a")
    ax.grid(axis="y", color="#2a2a3a", linestyle="--", linewidth=0.8)

    plt.tight_layout()
    plt.savefig("static/img/revenue_chart.png", dpi=120, facecolor=fig.get_facecolor())
    plt.close()

def status_chart():
    df = pd.read_sql_query("""
        SELECT status, COUNT(*) as count FROM orders GROUP BY status
    """, conn)

    fig, ax = plt.subplots(figsize=(5, 4))
    fig.patch.set_facecolor("#0f1117")
    ax.set_facecolor("#0f1117")

    colors = ["#00d4aa" if s == "Completed" else "#f5a623" for s in df["status"]]
    bars = ax.bar(df["status"], df["count"], color=colors, width=0.45, edgecolor="#0f1117")

    for bar in bars:
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                str(int(bar.get_height())), ha="center", color="#e8e8e8", fontsize=11)

    ax.set_title("Order Status Count", color="#e8e8e8", fontsize=13, pad=14)
    ax.tick_params(colors="#888888")
    for spine in ax.spines.values():
        spine.set_edgecolor("#2a2a3a")
    ax.set_yticks([])

    plt.tight_layout()
    plt.savefig("static/img/status_chart.png", dpi=120, facecolor=fig.get_facecolor())
    plt.close()

revenue_chart()
status_chart()
conn.close()
print("Charts generated.")
