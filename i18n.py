"""
i18n.py — Internationalisation support
───────────────────────────────────────
All user‑facing strings in one place.  Switch language globally via
config.LANGUAGE ("en" or "es").
"""

STRINGS = {
    # ── Email body ────────────────────────────────────────────────────────
    "email_greeting": {
        "en": "Dear {name},",
        "es": "Estimado/a {name},",
    },
    "email_intro": {
        "en": (
            "Please find attached the detail of your transactions on "
            "<strong>{company}</strong> for <strong>{period}</strong>. "
            "Review all sheets in the attached file and, if you find any "
            "discrepancies, reply to this email."
        ),
        "es": (
            "Te enviamos el detalle de tus operaciones en "
            "<strong>{company}</strong> correspondiente a <strong>{period}</strong>. "
            "Por favor, revisá todas las solapas del archivo y, en caso de haber "
            "diferencias, respondé a este mismo correo."
        ),
    },
    "email_fee_note_title": {
        "en": "Important notes:",
        "es": "Aclaraciones a tener en cuenta:",
    },
    "email_fee_note_body": {
        "en": (
            "{legal}, as the technology provider, charges a {base_fee}% "
            "commission on transactions processed through {company}. "
            "We currently offer a promotion reducing the fee to {promo_fee}% "
            "depending on the payment method and loan type."
        ),
        "es": (
            "{legal}, en su carácter de gestor tecnológico, cobra una comisión del "
            "{base_fee}% sobre las transacciones realizadas en {company}. "
            "Actualmente, contamos con una promoción que reduce la comisión al "
            "{promo_fee}% dependiendo de la modalidad de pago y tipo de préstamo."
        ),
    },
    "email_product_note": {
        "en": (
            "If you accept payments via {plan_a} and/or {plan_b}, "
            "we will charge {promo_fee}% on those transactions. "
            "This fee is independent of any charges applied by {plan_a} "
            "and/or {plan_b}."
        ),
        "es": (
            "Si aceptás pagos con {plan_a} y/o {plan_b}, cobraremos el "
            "{promo_fee}% por las transacciones realizadas en la plataforma con "
            "dichos medios de pago. Este cargo es independiente al cobro que "
            "realiza el medio de pago {plan_a} y/o {plan_b}."
        ),
    },
    "email_tax_note": {
        "en": (
            "Additionally, as a withholding agent, we may collect applicable "
            "taxes as required by current regulations."
        ),
        "es": (
            "Adicionalmente, somos agente de percepción y, en caso de "
            "corresponder, percibiremos impuestos según la normativa vigente."
        ),
    },
    "email_promo_link": {
        "en": "Click here to see all current promotions.",
        "es": "Ingresá acá para conocer todas las promociones vigentes.",
    },
    "email_support": {
        "en": (
            "If you have any questions, use the 'Contact Us' section or call "
            "{phone}, Monday to Friday from 8:00 AM to 8:00 PM."
        ),
        "es": (
            "Si tenés alguna duda, ingresá tu consulta en la sección "
            "'Escribinos' o comunicate al {phone} de lunes a viernes de "
            "8:00 a 20:00 hs."
        ),
    },
    "email_closing": {
        "en": "Thank you for using {company}.",
        "es": "Gracias por confiar y utilizar {company}.",
    },

    # ── Email subject ─────────────────────────────────────────────────────
    "email_subject": {
        "en": "Monthly Billing - {company}",
        "es": "Facturación Mensual - {company}",
    },

    # ── Console / log messages — send_emails.py ──────────────────────────
    "skip_no_email": {
        "en": "[SKIP] {name}: no email address.",
        "es": "[OMITIDO] {name}: sin correo electrónico.",
    },
    "warn_excel_missing": {
        "en": "[WARN] Excel not found for client {client_id}",
        "es": "[AVISO] Excel no encontrado para el cliente {client_id}",
    },
    "warn_pdf_missing": {
        "en": "[WARN] PDF not found for invoice {invoice_no}",
        "es": "[AVISO] PDF no encontrado para la factura {invoice_no}",
    },
    "sent_ok": {
        "en": "[SENT]  {name} ({email})",
        "es": "[ENVIADO]  {name} ({email})",
    },
    "sent_fail": {
        "en": "[FAIL]  {name}: {error}",
        "es": "[ERROR] {name}: {error}",
    },
    "email_log_saved": {
        "en": "\nEmail log saved to: {path}",
        "es": "\nLog de envíos guardado en: {path}",
    },
    "dry_run_notice": {
        "en": "(DRY_RUN mode — no emails were actually sent)",
        "es": "(Modo DRY_RUN — no se enviaron correos reales)",
    },
    "draft_ok": {
        "en": "[DRAFT] {name} ({email})",
        "es": "[BORRADOR] {name} ({email})",
    },
    "draft_fail": {
        "en": "[DRAFT FAIL] {name}: {error}",
        "es": "[ERROR BORRADOR] {name}: {error}",
    },
    "mode_notice": {
        "en": "(EMAIL_MODE={mode} — {desc})",
        "es": "(EMAIL_MODE={mode} — {desc})",
    },
    "mode_desc_console": {
        "en": "preview only, no emails sent",
        "es": "solo vista previa, no se enviaron correos",
    },
    "mode_desc_draft": {
        "en": "drafts saved in Outlook",
        "es": "borradores guardados en Outlook",
    },
    "mode_desc_send": {
        "en": "emails sent via Outlook",
        "es": "emails enviados vía Outlook",
    },
    "dry_run_override": {
        "en": '(DRY_RUN=True overrode EMAIL_MODE="{mode}" → console)',
        "es": '(DRY_RUN=True forzó EMAIL_MODE="{mode}" → console)',
    },

    # ── Console / log messages — generate_annexes.py ─────────────────────
    "gen_done": {
        "en": "Done! Files exported to: {path}",
        "es": "¡Proceso completado! Archivos exportados en: {path}",
    },
    "gen_log": {
        "en": "Export log: {path}",
        "es": "Log de exportaciones: {path}",
    },

    # ── Log CSV headers — generate_annexes.py ────────────────────────────
    "export_log_header": {
        "en": "Client,File Type,Status,Detail,Timestamp",
        "es": "Cliente,Tipo de Archivo,Estado,Detalle,Fecha y Hora",
    },
    "export_status_ok": {
        "en": "OK",
        "es": "Generado Correctamente",
    },
    "export_status_error": {
        "en": "ERROR",
        "es": "Error al Guardar",
    },

    # ── Log CSV headers — send_emails.py ─────────────────────────────────
    "email_log_header": {
        "en": ["Name", "Email", "Client ID", "Invoice No.", "Excel", "PDF", "Status"],
        "es": ["Nombre", "Mail", "ID Cliente", "Num. Fact.", "Excel", "PDF", "Estado"],
    },
    "status_ok":           {"en": "OK",               "es": "OK"},
    "status_no_email":     {"en": "ERROR: No email",   "es": "ERROR: Sin correo"},
    "status_missing_excel":{"en": "Warning: Missing Excel", "es": "Advertencia: Falta Excel"},
    "status_missing_pdf":  {"en": "Warning: Missing PDF",   "es": "Advertencia: Falta PDF"},
    "attached":            {"en": "Attached",          "es": "Adjuntado"},
    "not_found":           {"en": "NOT found",         "es": "NO encontrado"},

    # ── Excel sheet names ─────────────────────────────────────────────────
    "sheet_summary": {"en": "Summary", "es": "Resumen"},
    "sheet_detail":  {"en": "Detail",  "es": "Detalle"},
}


def t(key: str, lang: str = "en", **kwargs) -> str | list:
    """
    Retrieve a translated string.

    Parameters
    ----------
    key  : lookup key in STRINGS
    lang : "en" or "es"
    **kwargs : values for .format() placeholders

    Returns
    -------
    The formatted string (or list, for CSV headers).
    """
    value = STRINGS[key][lang]
    if isinstance(value, list):
        return value  # CSV headers — no formatting needed
    return value.format(**kwargs) if kwargs else value
