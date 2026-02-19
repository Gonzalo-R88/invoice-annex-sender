"""
Centralized configuration for the Invoice Annex Generator & Email Sender.
Update these values to match your environment and billing period.
"""

import os

# ─── Language ─────────────────────────────────────────────────────────────────
# "en" = English  |  "es" = Español
LANGUAGE = "es"

# ─── Paths ────────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Input data
CLIENTS_FILE = os.path.join(BASE_DIR, "sample_data", "clients.xlsx")
TRANSACTIONS_FILE = os.path.join(BASE_DIR, "sample_data", "transactions.xlsx")

# Output
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

# Invoice PDFs (searched when attaching to emails)
INVOICE_PDF_DIR = os.path.join(BASE_DIR, "invoices")

# ─── Billing Period ───────────────────────────────────────────────────────────
BILLING_MONTH = "January"
BILLING_YEAR = 2026
BILLING_PERIOD = f"{BILLING_MONTH} {BILLING_YEAR}"

# ─── Company Info (generic / demo) ───────────────────────────────────────────
COMPANY_NAME = "ACME Marketplace"
COMPANY_LEGAL = "ACME Services Inc."
SENDER_EMAIL = "billing@acme-marketplace.example.com"
SUPPORT_PHONE = "0800-123-ACME (2263)"
PROMOTIONS_URL = "https://acme-marketplace.example.com/promotions"

# ─── Email Settings ──────────────────────────────────────────────────
EMAIL_SUBJECT = f"Monthly Billing - {COMPANY_NAME}"

# Email dispatch mode:
#   "console" = print preview to terminal (no Outlook needed)
#   "draft"   = create drafts in Outlook  (mail.Save)
#   "send"    = dispatch via Outlook       (mail.Send)
EMAIL_MODE = "console"

# Safety lock: when True, EMAIL_MODE is forced to "console" regardless
# of its value.  Prevents accidental sends.
DRY_RUN = True

# ─── Column Mappings ─────────────────────────────────────────────────────────
# Columns expected in the clients spreadsheet
COL_CLIENT_ID = "Client ID"
COL_CLIENT_NAME = "Name"
COL_CLIENT_EMAIL = "Email"
COL_INVOICE_NO = "Invoice No."

# Columns expected in the transactions spreadsheet
COL_ORDER_AMOUNT = "Order Amount"
COL_SERVICE_FEE = "Service Fee"

# ─── File-name Templates ─────────────────────────────────────────────────────
ANNEX_FILENAME = "{client_id} - Billing {period}.xlsx"
INVOICE_PDF = "{invoice_no}.pdf"

# ─── Product Names (generic / demo) ──────────────────────────────────────────
PRODUCT_PLAN_A = "ProPlan"
PRODUCT_PLAN_B = "AgriPlan"

# ─── Service Fee Info ─────────────────────────────────────────────────────────
BASE_FEE_PERCENT = 0.8
PROMO_FEE_PERCENT = 0.5

