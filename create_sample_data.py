"""
Helper script to generate sample XLSX files for demo purposes.
Run this once to create sample_data/clients.xlsx and sample_data/transactions.xlsx.
"""

import os
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SAMPLE_DIR = os.path.join(BASE_DIR, "sample_data")
os.makedirs(SAMPLE_DIR, exist_ok=True)

# ── Clients ──────────────────────────────────────────────────────────────────
clients = pd.DataFrame({
    "Client ID":  ["C-1001", "C-1002", "C-1003", "C-1004", "C-1005"],
    "Name":       ["Café Aurora S.R.L.", "Tech Solutions S.A.", "Green Fields Coop.",
                   "Nordic Supplies Ltd.", "Sunrise Bakery"],
    "Email":      ["billing@cafeaurora.example.com", "admin@techsolutions.example.com",
                   "contact@greenfields.example.com", "orders@nordicsupplies.example.com",
                   "hello@sunrisebakery.example.com"],
    "Invoice No.": ["FA-0001", "FA-0002", "FA-0003", "FA-0004", "FA-0005"],
})

clients_path = os.path.join(SAMPLE_DIR, "clients.xlsx")
clients.to_excel(clients_path, index=False)
print(f"Created: {clients_path}")

# ── Transactions ─────────────────────────────────────────────────────────────
transactions = pd.DataFrame({
    "Client ID":    ["C-1001", "C-1001", "C-1002", "C-1002", "C-1003",
                     "C-1003", "C-1004", "C-1004", "C-1005", "C-1005"],
    "Date":         ["2026-01-05", "2026-01-12", "2026-01-03", "2026-01-18",
                     "2026-01-07", "2026-01-21", "2026-01-10", "2026-01-25",
                     "2026-01-14", "2026-01-28"],
    "Order Amount": [15000.00, 23000.50, 8500.00, 12200.75, 45000.00,
                     31000.00, 9800.25, 17500.00, 6300.00, 11000.50],
    "Service Fee":  [60.00, 92.00, 34.00, 48.80, 180.00,
                     124.00, 39.20, 70.00, 25.20, 44.00],
})

transactions_path = os.path.join(SAMPLE_DIR, "transactions.xlsx")
transactions.to_excel(transactions_path, index=False)
print(f"Created: {transactions_path}")

print("\nSample data generated successfully!")
