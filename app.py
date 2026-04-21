from flask import Flask, render_template
import sqlite3
import subprocess
import os

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row
    return conn

def get_kpis(conn):
    total_revenue = conn.execute("""
        SELECT COALESCE(SUM(quantity * unit_price), 0) FROM orders WHERE status = 'Completed'
    """).fetchone()[0]

    orders_completed = conn.execute("""
        SELECT COUNT(*) FROM orders WHERE status = 'Completed'
    """).fetchone()[0]

    avg_delay = conn.execute("""
        SELECT COALESCE(ROUND(AVG(delay_days), 1), 0) FROM payments
    """).fetchone()[0]

    return {"total_revenue": total_revenue, "orders_completed": orders_completed, "avg_delay": avg_delay}

@app.route("/")
def dashboard():
    conn = get_db()
    kpis = get_kpis(conn)

    orders = conn.execute("""
        SELECT o.id, c.name as customer, o.product, o.quantity, o.unit_price,
               (o.quantity * o.unit_price) as total, o.order_date, o.status
        FROM orders o JOIN customers c ON o.customer_id = c.id
        ORDER BY o.order_date DESC
    """).fetchall()

    top_customers = conn.execute("""
        SELECT c.name, SUM(o.quantity * o.unit_price) as revenue, COUNT(o.id) as orders
        FROM orders o JOIN customers c ON o.customer_id = c.id
        WHERE o.status = 'Completed'
        GROUP BY c.name ORDER BY revenue DESC
    """).fetchall()

    conn.close()
    return render_template("dashboard.html", kpis=kpis, orders=orders, top_customers=top_customers)

@app.route("/o2c-flow")
def o2c_flow():
    conn = get_db()
    rows = conn.execute("""
        SELECT o.id as order_id, c.name as customer, o.product, o.order_date,
               d.delivery_date, i.invoice_date, i.amount, p.payment_date, p.delay_days
        FROM orders o
        JOIN customers c ON o.customer_id = c.id
        LEFT JOIN deliveries d ON d.order_id = o.id
        LEFT JOIN invoices i ON i.order_id = o.id
        LEFT JOIN payments p ON p.invoice_id = i.id
        ORDER BY o.id
    """).fetchall()
    conn.close()
    return render_template("o2c_flow.html", rows=rows)

if __name__ == "__main__":
    if not os.path.exists("database.db"):
        subprocess.run(["python", "scripts/setup_db.py"])
        subprocess.run(["python", "scripts/seed_data.py"])
    subprocess.run(["python", "scripts/generate_charts.py"])
    app.run(debug=True)
