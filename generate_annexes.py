"""
generate_annexes.py
───────────────────
Reads client and transaction data from Excel files, then generates one
multi-sheet Excel workbook per client with:
  • Summary / Resumen sheet  – client-level overview
  • Detail / Detalle sheet   – itemized transactions with currency formatting

Supports English and Spanish via config.LANGUAGE.

Usage:
    python generate_annexes.py
"""

import os
import datetime

import pandas as pd

import config as cfg
from i18n import t

L = cfg.LANGUAGE  # shorthand


def main() -> None:
    # ── Load input data ──────────────────────────────────────────────────
    clients = pd.read_excel(cfg.CLIENTS_FILE)
    transactions = pd.read_excel(cfg.TRANSACTIONS_FILE)

    # Clean column names (strip whitespace)
    clients.columns = clients.columns.str.strip()
    transactions.columns = transactions.columns.str.strip()

    # Normalise dates to date-only (no time component)
    if "Date" in transactions.columns:
        transactions["Date"] = pd.to_datetime(
            transactions["Date"], errors="coerce"
        ).dt.date

    # ── Prepare output directory ─────────────────────────────────────────
    os.makedirs(cfg.OUTPUT_DIR, exist_ok=True)

    # ── Prepare export log ───────────────────────────────────────────────
    log_path = os.path.join(cfg.OUTPUT_DIR, "export_log.csv")
    with open(log_path, "w", encoding="utf-8") as log:
        log.write(t("export_log_header", L) + "\n")

    # ── Sheet names (translated) ─────────────────────────────────────────
    summary_name = t("sheet_summary", L)
    detail_name = t("sheet_detail", L)

    # ── Generate one workbook per client ─────────────────────────────────
    unique_clients = clients[cfg.COL_CLIENT_ID].dropna().unique()

    for client_id in unique_clients:
        df_summary = clients[clients[cfg.COL_CLIENT_ID] == client_id]
        df_detail = transactions[transactions[cfg.COL_CLIENT_ID] == client_id]

        filename = cfg.ANNEX_FILENAME.format(
            client_id=client_id, period=cfg.BILLING_PERIOD
        )
        filepath = os.path.join(cfg.OUTPUT_DIR, filename)

        try:
            with pd.ExcelWriter(filepath, engine="xlsxwriter") as writer:
                df_summary.to_excel(writer, sheet_name=summary_name, index=False)
                df_detail.to_excel(writer, sheet_name=detail_name, index=False)

                workbook = writer.book

                # Auto-fit column widths on both sheets
                for sheet, df in [
                    (summary_name, df_summary),
                    (detail_name, df_detail),
                ]:
                    worksheet = writer.sheets[sheet]
                    for i, col in enumerate(df.columns):
                        max_len = max(
                            df[col].astype(str).map(len).max(), len(col)
                        ) + 2
                        worksheet.set_column(i, i, max_len)

                # Apply currency format to money columns in Detail sheet
                currency_fmt = workbook.add_format(
                    {"num_format": '"$"#,##0.00', "align": "right"}
                )
                detail_ws = writer.sheets[detail_name]
                detail_cols = df_detail.columns

                for money_col in (cfg.COL_ORDER_AMOUNT, cfg.COL_SERVICE_FEE):
                    if money_col in detail_cols:
                        idx = df_detail.columns.get_loc(money_col)
                        detail_ws.set_column(idx, idx, 18, currency_fmt)

            status = t("export_status_ok", L)
            detail = filename
        except Exception as exc:
            status = t("export_status_error", L)
            detail = str(exc)

        # Append to log
        with open(log_path, "a", encoding="utf-8") as log:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log.write(f"{client_id},Excel,{status},{detail},{timestamp}\n")

    print(t("gen_done", L, path=cfg.OUTPUT_DIR))
    print(t("gen_log", L, path=log_path))


if __name__ == "__main__":
    main()
