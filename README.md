# VoltexAG — Order-to-Cash (O2C) Simulation
### SAP SD Capstone Project | Python + SQLite + Flask + Jinja2

---

## Company Profile

| Field    | Detail                          |
|----------|---------------------------------|
| Company  | **VoltexAG Industrial Components** |
| Industry | Industrial Electronics          |
| Products | Industrial Sensor X200 (€450), Control Unit CU-77 (€980), Power Module PM-40 (€320) |
| Customers | Nexora Retail GmbH (Berlin), Alpine Trade Co. (Zurich), SunBridge Logistics (Dubai) |

---

## SAP O2C Process Mapping

| Step | SAP SD Transaction | This Project |
|------|-------------------|--------------|
| Customer Creation | XD01 | `customers` table |
| Sales Order       | VA01 | `orders` table |
| Delivery          | VL01N | `deliveries` table |
| Invoice           | VF01 | `invoices` table |
| Payment           | F-28 | `payments` table |

---

## Project Structure

```
O2C-SAP-Project/
├── app.py                  # Flask routes + KPI logic
├── database.db             # SQLite database (auto-created)
├── scripts/
│   ├── setup_db.py         # Create tables
│   ├── seed_data.py        # Insert sample data
│   └── generate_charts.py  # Matplotlib chart export
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   └── o2c_flow.html
├── static/img/             # Chart images
└── README.md
```

---

## How to Run

**1. Install dependencies**
```bash
pip install flask pandas matplotlib jinja2
```

**2. Set up database and seed data**
```bash
cd O2C-SAP-Project
python scripts/setup_db.py
python scripts/seed_data.py
python scripts/generate_charts.py
```

**3. Run the app**
```bash
python app.py
```

**4. Open browser**
```
http://127.0.0.1:5000
```

---

## KPIs Tracked

| KPI | Description |
|-----|-------------|
| Total Revenue | Sum of completed orders |
| Orders Completed | Count of fulfilled orders |
| Avg Payment Delay | Mean days from invoice to payment |

---

## Pages

- `/` — Main dashboard with KPIs, charts, top customers, recent orders
- `/o2c-flow` — Full end-to-end O2C trace per order
