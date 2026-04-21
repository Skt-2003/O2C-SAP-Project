import sqlite3

conn = sqlite3.connect("database.db")
cur = conn.cursor()

customers = [
    (1, "Nexora Retail GmbH", "nexora@retail.de", "Berlin"),
    (2, "Alpine Trade Co.", "info@alpinetrade.ch", "Zurich"),
    (3, "SunBridge Logistics", "ops@sunbridge.ae", "Dubai"),
]

orders = [
    (1, 1, "Industrial Sensor X200", 10, 450.00, "2024-01-05", "Completed"),
    (2, 2, "Control Unit CU-77",    5,  980.00, "2024-01-12", "Completed"),
    (3, 3, "Power Module PM-40",    8,  320.00, "2024-02-03", "Completed"),
    (4, 1, "Industrial Sensor X200",6,  450.00, "2024-02-18", "Completed"),
    (5, 2, "Power Module PM-40",    3,  320.00, "2024-03-07", "Completed"),
    (6, 3, "Control Unit CU-77",    4,  980.00, "2024-03-20", "Pending"),
]

deliveries = [
    (1, 1, "2024-01-08",  "Delivered"),
    (2, 2, "2024-01-16",  "Delivered"),
    (3, 3, "2024-02-07",  "Delivered"),
    (4, 4, "2024-02-22",  "Delivered"),
    (5, 5, "2024-03-11",  "Delivered"),
]

invoices = [
    (1, 1, "2024-01-09",  4500.00, "Paid"),
    (2, 2, "2024-01-17",  4900.00, "Paid"),
    (3, 3, "2024-02-08",  2560.00, "Paid"),
    (4, 4, "2024-02-23",  2700.00, "Paid"),
    (5, 5, "2024-03-12",   960.00, "Paid"),
]

payments = [
    (1, 1, "2024-01-19",  4500.00, 10),
    (2, 2, "2024-01-30",  4900.00, 13),
    (3, 3, "2024-02-18",  2560.00, 10),
    (4, 4, "2024-03-05",  2700.00, 11),
    (5, 5, "2024-03-22",   960.00, 10),
]

cur.executemany("INSERT OR REPLACE INTO customers VALUES (?,?,?,?)", customers)
cur.executemany("INSERT OR REPLACE INTO orders VALUES (?,?,?,?,?,?,?)", orders)
cur.executemany("INSERT OR REPLACE INTO deliveries VALUES (?,?,?,?)", deliveries)
cur.executemany("INSERT OR REPLACE INTO invoices VALUES (?,?,?,?,?)", invoices)
cur.executemany("INSERT OR REPLACE INTO payments VALUES (?,?,?,?,?)", payments)

conn.commit()
conn.close()
print("Sample data inserted.")
