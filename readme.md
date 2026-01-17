# 🧠 Business Intelligence Pipeline (AI-Enhanced)

[![Python](https://img.shields.io/badge/python-3.11-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A modular, **production-ready business intelligence pipeline** that ingests structured data from multiple sources, performs automated analysis, generates AI-driven insights, visualizations, and produces **executive-ready PDF reports**. Designed with **source fallback**, **deterministic testing**, and **clean, composable architecture**.

---

## ✨ Key Features

* **Multi-source data ingestion**

  * PostgreSQL (primary)
  * Google Sheets
  * CSV (fallback)
* **Automatic fallback strategy** — switch sources without changing code
* **Data cleaning & validation**
* **Business KPI analysis**
* **AI-driven insights & recommendations** using Google Gemini
* **Visual dashboards & charts**
* **Per-run PDF report generation** with KPIs, department & region tables, charts, and AI insights
* **Structured JSON logging** for traceability
* **Deterministic test mode** for safe debugging & rapid iteration
* **CLI-driven execution** — no frontend required

---

## 🏗 Architecture Overview

```text
[ Data Sources ]
      │
      ▼
[ Loaders (DB / Sheets / CSV) ]
      │
      ▼
[ Cleaning & Validation ]
      │
      ▼
[ Business Analysis ]
      │
      ▼
[ AI Insights Engine ]
      │
      ▼
[ Charts + PDF Report ]
```

**Source-agnostic design:** switch between database, sheets, or CSV without rewriting logic.

---

## 📁 Project Structure

```text
business_pipeline/
│
├── pipeline.py                # Core pipeline logic
├── run_pipeline.py            # CLI entry point
│
├── loaders/                   # Data source loaders
├── processing/                # Cleaning & analysis
├── core/                      # Pydantic schemas
├── ai/                        # AI insight generation
├── visuals/                   # Chart generation
├── outputs/
│   └── reports/               # Generated PDF reports
├── logs/                      # Structured JSON logs
├── tests/                     # Frozen outputs for deterministic testing
├── data/                      # Sample CSV
├── changelog.md
├── README.md
├── .env
└── requirements.txt
```

---

## 🖥️ Running the Pipeline

### Default (Automatic Fallback)

```bash
python run_pipeline.py
```

### Force a Specific Source

```bash
python run_pipeline.py --source database
python run_pipeline.py --source sheet
python run_pipeline.py --source csv
```

### Enable Live AI (Disable Frozen Outputs)

```bash
python run_pipeline.py --live-ai
```

---

## 🔁 Data Source Fallback Strategy

1. **PostgreSQL**
2. **Google Sheets**
3. **CSV**

If a source fails, the pipeline automatically uses the next available one.

---

## 📄 Outputs

Each run produces:

* A **unique Run ID**
* Structured JSON logs (`logs/pipeline.json`)
* Charts (department, region, KPIs)
* **PDF business performance report** with:

  * Key KPIs
  * Department & region breakdowns
  * Visual charts
  * AI-generated insights & recommendations

Example:

```text
outputs/reports/run_<uuid>.pdf
```

---

## 🧪 Deterministic Testing

* **Frozen analysis outputs** for reproducible results
* **Mocked AI responses** for fast debugging
* Safe report generation without API calls

---

## 🛠 Tech Stack

* **Python** | Pandas | PostgreSQL | Google Sheets
* **ReportLab** (PDF generation) | **Matplotlib** (Charts)
* **Google Gemini API** (AI insights)
* **Structured JSON logging**

---

## 🎯 Design Philosophy

* **Production-first:** robust, extensible, and maintainable
* **Composable modules:** clear separation of concerns
* **AI-enhanced:** actionable insights, not a black-box crutch
* **Source-agnostic:** works across multiple data inputs

---

## 🚀 Future Extensions

* Web dashboard (Streamlit / React)
* Scheduled runs (Airflow / Cron)
* Multi-tenant SaaS mode
* Historical trend comparison & KPI tracking
* Alerting & anomaly detection



## 👨‍💻 Author

**Joseph Barton Pratt**  
📫 [bartonpratt@gmail.com](mailto:bartonpratt@gmail.com)  
🐙 [github.com/bartonpratt](https://github.com/bartonpratt)

