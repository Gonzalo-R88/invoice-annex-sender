# Generador de Anexos de Facturación y Envío de Emails

Pipeline automatizado que genera anexos de facturación por cliente (libros Excel con múltiples hojas) a partir de datos de transacciones, y luego envía emails personalizados con esos anexos adjuntos vía Microsoft Outlook.

Desarrollado con **Python 3** y **pandas**. Diseñado para equipos de finanzas y administración que necesitan distribuir facturas detalladas a una amplia base de clientes.

---

## Características

| Funcionalidad | Descripción |
|---|---|
| **Generación de Anexos** | Crea un `.xlsx` por cliente con hojas *Resumen* y *Detalle*, columnas autoajustadas y formato de moneda. |
| **Envío de Emails** | Tres modos: `console` (vista previa), `draft` (guardar borrador en Outlook), `send` (enviar vía Outlook). |
| **Seguridad DRY_RUN** | Cuando es `True`, fuerza el modo `console` sin importar `EMAIL_MODE` — evita envíos accidentales. |
| **Logging** | Ambos scripts generan logs CSV (`export_log.csv`, `email_log.csv`) para auditoría. |
| **Configurable** | Todas las rutas, textos, datos de empresa y periodo de facturación en un solo `config.py`. |
| **Bilingüe** | Soporte completo en español e inglés. Cambiá `LANGUAGE` en `config.py`. |

---

## Inicio Rápido

```bash
# 1. Clonar el repositorio
git clone https://github.com/tu-usuario/invoice-annex-sender.git
cd invoice-annex-sender

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Generar datos de ejemplo (opcional — crea archivos XLSX de demostración)
python create_sample_data.py

# 4. Generar anexos
python generate_annexes.py

# 5. Enviar emails (modo dry-run por defecto)
python send_emails.py
```

---

## Estructura del Proyecto

```
invoice-annex-sender/
├── config.py               # Configuración centralizada
├── i18n.py                 # Traducciones español / inglés
├── generate_annexes.py     # Paso 1: generar anexos Excel
├── send_emails.py          # Paso 2: enviar emails
├── create_sample_data.py   # Utilidad: generar datos de demostración
├── requirements.txt        # Dependencias Python
├── sample_data/
│   ├── clients.xlsx        # Lista de clientes (auto-generado)
│   └── transactions.xlsx   # Registros de transacciones (auto-generado)
├── invoices/               # PDFs de facturas a adjuntar (provistos por el usuario)
└── output/                 # Anexos generados + logs (ignorado por git)
```

---

## Configuración

Editá **`config.py`** para personalizar:

| Variable | Propósito | Valor por defecto |
|---|---|---|
| `LANGUAGE` | Idioma de la interfaz | `"en"` (cambiar a `"es"` para español) |
| `CLIENTS_FILE` | Ruta al archivo de clientes | `sample_data/clients.xlsx` |
| `TRANSACTIONS_FILE` | Ruta al archivo de transacciones | `sample_data/transactions.xlsx` |
| `OUTPUT_DIR` | Carpeta de salida para anexos y logs | `output/` |
| `INVOICE_PDF_DIR` | Carpeta donde se buscan los PDFs de facturas | `invoices/` |
| `BILLING_PERIOD` | Período mostrado en nombres de archivo y emails | `January 2026` |
| `COMPANY_NAME` | Nombre de empresa en los emails | `ACME Marketplace` |
| `EMAIL_MODE` | `"console"` / `"draft"` / `"send"` | `"console"` |
| `DRY_RUN` | Seguridad — `True` fuerza modo `console` | `True` |

---

## Cómo Funciona

### 1. `generate_annexes.py`

1. Lee `clients.xlsx` y `transactions.xlsx`.
2. Agrupa las transacciones por **Client ID**.
3. Por cada cliente, crea un libro Excel con:
   - Hoja **Resumen** — información del cliente
   - Hoja **Detalle** — transacciones línea por línea con formato de moneda `$`
4. Genera un `export_log.csv` con el resultado por cliente.

### 2. `send_emails.py`

1. Lee `clients.xlsx` para obtener datos de destinatarios.
2. Resuelve el modo efectivo: si `DRY_RUN=True`, fuerza `console`; de lo contrario usa `EMAIL_MODE`.
3. Por cada fila, compone un email HTML usando las constantes de `config.py`.
4. Adjunta el anexo Excel (desde `output/`) y la factura PDF (desde `invoices/`), si existen.
5. Según el modo:
   - **console** — muestra una vista previa en la terminal.
   - **draft** — crea el email como borrador en Outlook (`mail.Save`).
   - **send** — envía el email vía Outlook (`mail.Send`).
6. Registra resultados en `email_log.csv`.

---

## Requisitos

- Python 3.9+
- `pandas`, `openpyxl`, `xlsxwriter`
- `pywin32` (solo necesario cuando `EMAIL_MODE` es `"draft"` o `"send"`)

---

## Licencia

MIT
